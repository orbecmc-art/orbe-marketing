#!/usr/bin/env python3
"""Inventário dos arquivos de marca: mede cada logo, tira as cores e calcula os contrastes.

Uso:
  python3 inventario_marca.py pasta-de-logos/
  python3 inventario_marca.py pasta-de-logos/ --cores "#064434,#F5A524,#F3F5F2"
  python3 inventario_marca.py pasta-de-logos/ -o inventario.md --csv INVENTARIO.csv
  python3 inventario_marca.py pasta-de-logos/ --prancha cores-cliente.html --cliente "Cliente"

O que sai:
  1. Tabela de arquivos: formato, tamanho, transparência, natureza (vetor, raster, misto),
     classe (clara, escura, colorida) e em que fundo cada um funciona.
  2. Cores encontradas nos arquivos, em ordem de presença, e as sugeridas como principais.
     Logo sem transparência também entra: o fundo liso é separado da marca.
  3. Tabela de contraste (WCAG 2) entre as cores da marca, branco e preto, com o
     veredito de uso: texto, só título grande ou não usar.

Com --prancha, sai também uma página HTML para a equipe confirmar as cores: a logo sobre
fundo claro e escuro, cada cor com HEX e RGB e os pares testados com texto.

Somente leitura: não altera, não converte e não renomeia nenhum arquivo.
SVG é lido sem biblioteca. PNG, JPG e WebP precisam do Pillow (pip install Pillow);
sem ele, os arquivos de imagem são listados sem medição. PDF e AI salvo com
compatibilidade PDF precisam também do pdftocairo (pacote poppler).
"""
import argparse
import base64
import colorsys
import csv
import html
import io
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

try:
    from PIL import Image
except Exception:  # Pillow é opcional
    Image = None

RASTER = {".png", ".jpg", ".jpeg", ".webp"}
PAGINA = {".pdf", ".ai"}
HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
RGB_CSS = re.compile(r"rgb\(\s*(\d{1,3})[\s,]+(\d{1,3})[\s,]+(\d{1,3})\s*\)")


def norm_hex(h):
    h = h.strip().upper()
    if not h.startswith("#"):
        h = "#" + h
    if len(h) == 4:
        h = "#" + "".join(c * 2 for c in h[1:])
    return h


def rgb(h):
    h = norm_hex(h)
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def luminancia(h):
    """Luminância relativa, WCAG 2."""
    canais = []
    for v in rgb(h):
        v = v / 255
        canais.append(v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4)
    return 0.2126 * canais[0] + 0.7152 * canais[1] + 0.0722 * canais[2]


def contraste(a, b):
    la, lb = luminancia(a), luminancia(b)
    alto, baixo = max(la, lb), min(la, lb)
    return (alto + 0.05) / (baixo + 0.05)


def veredito(r):
    if r >= 7:
        return "texto, com folga"
    if r >= 4.5:
        return "texto"
    if r >= 3:
        return "só título grande ou ícone"
    return "não usar para texto"


def distancia(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


def eh_neutra(h):
    """Branco, preto e cinza: raramente são a cor que identifica a marca."""
    canais = rgb(h)
    # creme e quase preto azulado têm a mesma diferença entre canais; só o escuro passa por neutro
    return max(canais) - min(canais) < (30 if max(canais) < 80 else 12)


def nome_da_cor(h):
    """Nome comum, para quem vai confirmar a cor sem ler código."""
    r, g, b = (v / 255 for v in rgb(h))
    matiz, luz, sat = colorsys.rgb_to_hls(r, g, b)
    if eh_neutra(h):
        return "branco" if luz > 0.94 else "preto" if luz < 0.1 else "cinza claro" if luz > 0.65 else "cinza escuro" if luz < 0.35 else "cinza"
    if luz > 0.86:
        base = "creme" if 0.05 < matiz < 0.2 else "tom claro"
        return base
    graus = matiz * 360
    if 12 <= graus < 48 and luz < 0.38:
        return "marrom"
    if 20 <= graus < 60 and sat < 0.45:
        return "bege" if luz > 0.6 else "caramelo"
    faixas = [(12, "vermelho"), (34, "laranja"), (48, "âmbar"), (66, "amarelo"), (95, "verde-limão"), (168, "verde"), (190, "verde-azulado"),
              (212, "azul-claro" if luz > 0.55 else "azul-petróleo"), (252, "azul"), (285, "roxo"), (325, "magenta"), (348, "rosa"), (361, "vermelho")]
    nome = next(n for limite, n in faixas if graus < limite)
    if nome in ("vermelho", "magenta", "rosa") and luz < 0.28:
        return "vinho"
    if nome in ("vermelho", "magenta") and luz > 0.7:
        return "rosa claro"
    if "-" in nome:
        return nome
    return nome + (" escuro" if luz < 0.28 else " claro" if luz > 0.7 else "")


def ler_svg(caminho):
    info = {"formato": "SVG", "tamanho": "", "alfa": "sim", "natureza": "vetor", "classe": "", "fundo": "", "cores": {}, "obs": ""}
    try:
        dados = caminho.read_text(encoding="utf-8", errors="replace")
        raiz = ET.fromstring(dados)
    except Exception as e:
        info["obs"] = f"não foi possível ler: {e}"
        return info
    vb = raiz.get("viewBox", "")
    partes = re.split(r"[\s,]+", vb.strip()) if vb else []
    if len(partes) == 4:
        info["tamanho"] = f"viewBox {partes[2]} x {partes[3]}"
    else:
        info["obs"] = "sem viewBox"
    tags = [e.tag.rsplit("}", 1)[-1].lower() for e in raiz.iter()]
    if "image" in tags:
        geo = any(t in ("path", "rect", "circle", "ellipse", "polygon", "polyline", "line", "text") for t in tags)
        info["natureza"] = "misto" if geo else "raster dentro de SVG"
    if "text" in tags:
        info["obs"] = (info["obs"] + " " if info["obs"] else "") + "tem texto vivo (depende de fonte instalada)"
    citadas = HEX.findall(re.sub(r"(?:url|href=[\"'])\(?#[^)\"']*", "", dados))
    citadas += ["#%02X%02X%02X" % tuple(min(int(v), 255) for v in t) for t in RGB_CSS.findall(dados)]
    for h in citadas:
        h = norm_hex(h)
        info["cores"][h] = info["cores"].get(h, 0) + 1
    classificar(info, info["cores"])
    return info


def classificar(info, cores):
    """Clara, escura ou colorida, pela cor que domina o arquivo. `cores` é {hex: peso}."""
    if not cores:
        return
    total = sum(cores.values())
    dominante, peso = max(cores.items(), key=lambda x: x[1])
    lum = luminancia(dominante)
    if peso / total < 0.6:
        info["classe"], info["fundo"] = "colorida", "claro ou escuro, conferir o contraste de cada cor"
    elif lum > 0.55:
        info["classe"], info["fundo"] = "clara", "escuro"
    elif lum < 0.18:
        info["classe"], info["fundo"] = "escura", "claro"
    else:
        info["classe"], info["fundo"] = "tom médio", "conferir nos dois fundos"


def pixels_de(im):
    return list(getattr(im, "get_flattened_data", im.getdata)())


def fundo_liso(rgba):
    """Cor do fundo quando a borda inteira tem uma cor só. None quando é foto ou fundo variado."""
    w, h = rgba.size
    px = rgba.load()
    borda = [px[x, y][:3] for x in range(w) for y in (0, h - 1)] + [px[x, y][:3] for y in range(h) for x in (0, w - 1)]
    conta = {}
    for p in borda:
        chave = tuple(v // 8 for v in p)
        conta.setdefault(chave, []).append(p)
    grupo = max(conta.values(), key=len)
    centro = max(set(grupo), key=grupo.count)
    iguais = sum(1 for p in borda if distancia(p, centro) < 30)
    return centro if iguais / len(borda) >= 0.9 else None


def cores_do_desenho(pixels, fundo):
    """Cores que formam o desenho, com a fração de cada uma. Junta tons vizinhos e descarta a serrilha."""
    if fundo:
        pixels = [p for p in pixels if distancia(p, fundo) > 40]
    if not pixels:
        return {}
    conta = {}
    for p in pixels:
        chave = tuple(v // 16 for v in p)
        grupo = conta.setdefault(chave, {})
        grupo[p] = grupo.get(p, 0) + 1
    # a cor real mais frequente de cada grupo, e não a média: média inventa um HEX que não está no arquivo
    tons = sorted(((sum(g.values()), max(g, key=g.get)) for g in conta.values()), reverse=True)
    juntas = []
    for n, cor in tons:
        perto = next((x for x in juntas if distancia(x[1], cor) < 44), None)
        if perto:
            perto[0] += n
        elif not (fundo and any(entre(cor, fundo, x[1]) for x in juntas)):
            juntas.append([n, cor])
    total = sum(n for n, _ in juntas)
    return {"#%02X%02X%02X" % cor: n / total for n, cor in juntas if n / total >= 0.03}


def entre(cor, a, b):
    """A cor é mistura de a e b? É o que a serrilha da borda da letra produz."""
    ab = distancia(a, b)
    if ab < 1:
        return False
    t = sum((c - x) * (y - x) for c, x, y in zip(cor, a, b)) / ab ** 2
    if not 0.05 < t < 0.95:
        return False
    return distancia(cor, tuple(x + t * (y - x) for x, y in zip(a, b))) < 22


def ler_raster(caminho, imagem=None):
    info = {"formato": caminho.suffix[1:].upper(), "tamanho": "", "alfa": "", "natureza": "raster", "classe": "", "fundo": "", "cores": {}, "obs": ""}
    if Image is None:
        info["obs"] = "sem medição (instale o Pillow)"
        return info
    try:
        im = imagem or Image.open(caminho)
        info["tamanho"] = f"{im.width} x {im.height} px"
        rgba = im.convert("RGBA")
    except Exception as e:
        info["obs"] = f"não foi possível abrir: {e}"
        return info
    rgba.thumbnail((400, 400))
    pixels = pixels_de(rgba)
    opacos = [p[:3] for p in pixels if p[3] > 200]
    info["alfa"] = "sim" if sum(1 for p in pixels if p[3] < 128) > len(pixels) * 0.02 else "não"
    if not opacos:
        info["obs"] = "imagem vazia"
        return info
    if info["alfa"] == "sim":
        info["cores"] = cores_do_desenho(opacos, None)
        classificar(info, info["cores"])
        if min(im.size) < 500:
            info["obs"] = "baixa resolução para uso grande"
        return info
    fundo = fundo_liso(rgba)
    if fundo is None:
        info["obs"] = "sem transparência e com fundo variado: é foto ou peça, fica fora da paleta"
        info["fora"] = True
        return info
    chapado = "#%02X%02X%02X" % fundo
    info["cores"] = cores_do_desenho(opacos, fundo)
    info["classe"], info["fundo"] = "logo com fundo", f"só sobre {chapado}"
    info["obs"] = f"sem transparência, fundo liso {chapado}: pedir o arquivo original"
    if not eh_neutra(chapado):
        info["cores"][chapado] = max(info["cores"].values(), default=0.5)  # fundo colorido é cor da marca
    return info


def ler_pagina(caminho):
    """PDF e AI: mede a primeira página, sem fundo."""
    vazio = {"formato": caminho.suffix[1:].upper(), "tamanho": "", "alfa": "", "natureza": "página", "classe": "", "fundo": "", "cores": {}, "obs": "", "fora": True}
    if Image is None or not shutil.which("pdftocairo"):
        vazio["obs"] = "sem medição (precisa do Pillow e do pdftocairo)"
        return vazio, None
    with tempfile.TemporaryDirectory() as pasta:
        destino = pathlib.Path(pasta) / "pagina"
        r = subprocess.run(["pdftocairo", "-png", "-transp", "-singlefile", "-scale-to", "1200", str(caminho), str(destino)], capture_output=True, text=True)
        if r.returncode:
            vazio["obs"] = "não foi possível abrir: salve de novo como PDF"
            return vazio, None
        im = Image.open(destino.with_suffix(".png"))
        im.load()
    info = ler_raster(caminho, im)
    info["natureza"], info["tamanho"] = "página de PDF, conferir se é vetor", "primeira página"
    info["obs"] = info["obs"].replace("baixa resolução para uso grande", "")
    return info, im


def sugerir(linhas):
    """Até quatro cores principais. Vetor vale mais que imagem, e cor vale mais que cinza."""
    peso = {}
    # SVG primeiro e arquivo sem transparência por último: o HEX que fica é o do arquivo mais fiel
    fidelidade = lambda x: (x[1]["formato"] != "SVG", x[1]["alfa"] != "sim")
    for arq, i in sorted(linhas, key=fidelidade):
        if i.get("fora"):
            continue
        total = sum(i["cores"].values()) or 1
        fator = 2 if i["formato"] in ("SVG", "PDF", "AI") else 1
        for c, n in i["cores"].items():
            dono = next((x for x in peso if distancia(rgb(x), rgb(c)) < 36), c)
            peso[dono] = peso.get(dono, 0) + fator * n / total
    ordem = sorted(peso, key=lambda c: -peso[c])
    com_cor = sorted((c for c in ordem if not eh_neutra(c)), key=lambda c: luminancia(c) > 0.75)  # creme e tom claro por último
    neutras = [c for c in ordem if eh_neutra(c) and luminancia(c) < 0.9]
    return (com_cor + neutras[:1])[:4] or ordem[:1]


def embutir(arq, im):
    if im is not None:
        saida = io.BytesIO()
        im.save(saida, "PNG")
        return "data:image/png;base64," + base64.b64encode(saida.getvalue()).decode()
    tipo = {".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp"}.get(arq.suffix.lower(), "image/jpeg")
    return f"data:{tipo};base64," + base64.b64encode(arq.read_bytes()).decode()


ESTILO = """*{box-sizing:border-box}body{margin:0;font:17px/1.55 system-ui,sans-serif;color:#1b1b1b;background:#fff}
main{max-width:1080px;margin:0 auto;padding:56px 32px 80px}h1{font-size:34px;line-height:1.15;margin:0}h2{font-size:21px;margin:56px 0 18px}
p{margin:12px 0 0;max-width:66ch}small{display:block;color:#5a5a5a;font-size:14px}
.logos,.cores,.pares{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.fundos{display:grid;grid-template-columns:1fr 1fr;border:1px solid #ddd}.fundos div{height:150px;display:grid;place-items:center;padding:18px}
.fundos img{max-width:100%;max-height:114px}.logos small{margin-top:8px;overflow-wrap:anywhere}
.cor{height:190px;padding:18px;display:flex;flex-direction:column;justify-content:flex-end}.cor b{font-size:21px}
.par{padding:22px;border:1px solid #ddd}.par b{display:block;font-size:26px;line-height:1.2}
@media(max-width:600px){main{padding:32px 20px 56px}}"""


def prancha(cliente, linhas, imagens, principais):
    e = html.escape
    tinta = lambda c: "#FFFFFF" if contraste(c, "#FFFFFF") >= contraste(c, "#111111") else "#111111"
    logos = ""
    for arq, i in linhas:
        if i.get("fora") or not i["cores"]:
            continue
        src = embutir(arq, imagens.get(arq))
        logos += (f'<figure style="margin:0"><div class="fundos"><div style="background:#fff"><img src="{src}" alt="Logo sobre fundo claro"></div>'
                  f'<div style="background:#161616"><img src="{src}" alt="Logo sobre fundo escuro"></div></div><small>{e(arq.name)}</small></figure>')
    cores = "".join(f'<div class="cor" style="background:{c};color:{tinta(c)};outline:1px solid #ddd"><b>{e(nome_da_cor(c))}</b>'
                    f'<span>{c}</span><span>RGB {" ".join(map(str, rgb(c)))}</span></div>' for c in principais)
    base = list(dict.fromkeys(principais + ["#FFFFFF"]))
    pares = sorted(((contraste(a, b), a, b) for a in base for b in base if a != b), reverse=True)
    blocos = "".join(f'<div class="par" style="background:{b};color:{a}"><b>{e(cliente)}</b><span>{a} sobre {b}: {f"{r:.1f}".replace(".", ",")}:1</span></div>'
                     for r, a, b in pares if r >= 4.5)
    return (f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>Cores para confirmar | {e(cliente)}</title><style>{ESTILO}</style></head><body><main><h1>Cores de {e(cliente)}, para confirmar</h1>'
            f'<p>Medidas nos arquivos recebidos. Só entram no brandkit depois da confirmação do responsável da conta.</p>'
            f'<h2>Cores principais sugeridas</h2><div class="cores">{cores}</div><h2>A logo em fundo claro e escuro</h2><div class="logos">{logos}</div>'
            f'<h2>Pares que dão leitura</h2><div class="pares">{blocos or "<p>Nenhum par passou de 4,5:1. Falta uma cor de texto.</p>"}</div></main></body></html>')


def main():
    ap = argparse.ArgumentParser(description="Inventário dos arquivos de marca, cores e contrastes")
    ap.add_argument("caminhos", nargs="+", help="pastas ou arquivos de logo (SVG, PDF, AI, PNG, JPG, WebP)")
    ap.add_argument("--cores", help="cores oficiais separadas por vírgula; sem isso, usa as encontradas nos arquivos")
    ap.add_argument("-o", "--saida", help="grava o relatório em Markdown neste arquivo")
    ap.add_argument("--csv", help="grava também a tabela de arquivos em CSV")
    ap.add_argument("--prancha", help="grava a página HTML de confirmação das cores")
    ap.add_argument("--cliente", default="Cliente", help="nome que aparece na prancha")
    a = ap.parse_args()

    arquivos = []
    for c in a.caminhos:
        p = pathlib.Path(c)
        if p.is_dir():
            arquivos += sorted(x for x in p.rglob("*") if x.is_file() and x.suffix.lower() in RASTER | PAGINA | {".svg"})
        elif p.is_file():
            arquivos.append(p)
        else:
            print(f"AVISO: não encontrado: {c}", file=sys.stderr)
    arquivos = [x for x in arquivos if not x.name.startswith("._") and "__MACOSX" not in x.parts]
    if not arquivos:
        print("ERRO: nenhum arquivo de imagem ou SVG encontrado.", file=sys.stderr)
        return 1

    linhas, presenca, imagens = [], {}, {}
    for arq in arquivos:
        if arq.suffix.lower() in PAGINA:
            info, imagens[arq] = ler_pagina(arq)
        else:
            info = ler_svg(arq) if arq.suffix.lower() == ".svg" else ler_raster(arq)
        if not info.get("fora"):  # foto e peça não entram na paleta
            for c in info["cores"]:
                presenca[c] = presenca.get(c, 0) + 1
        linhas.append((arq, info))

    out = ["# Inventário da marca", ""]
    out.append(f"{len(linhas)} arquivo(s) lido(s). Medição automática: confira olhando cada arquivo antes de registrar no brandkit.")
    out += ["", "## Arquivos", "", "| Arquivo | Formato | Tamanho | Transparência | Natureza | Classe | Funciona em fundo | Cores | Observação |", "|---|---|---|---|---|---|---|---|---|"]
    for arq, i in linhas:
        cores = " ".join(list(i["cores"])[:5])
        out.append(f"| `{arq.name}` | {i['formato']} | {i['tamanho']} | {i['alfa']} | {i['natureza']} | {i['classe']} | {i['fundo']} | {cores} | {i['obs']} |")

    out += ["", "## Cores encontradas", ""]
    if presenca:
        out += ["| Cor | RGB | Em quantos arquivos |", "|---|---|---|"]
        for c, n in sorted(presenca.items(), key=lambda x: (-x[1], x[0])):
            out.append(f"| {c} | {' '.join(str(v) for v in rgb(c))} | {n} |")
        out += ["", "Cor medida em arquivo de imagem pode variar um pouco da oficial. Onde houver manual ou SVG, vale o valor de lá."]
    else:
        out.append("Nenhuma cor medida.")

    if a.cores:
        paleta = [norm_hex(c) for c in a.cores.split(",") if c.strip()]
    else:
        paleta = sugerir(linhas)
    if paleta:
        origem = "informadas em --cores" if a.cores else "sugeridas pela medição, a confirmar em caixa com o responsável da conta"
        out += ["", "## Cores principais", "", f"Origem: {origem}.", ""]
        out += [f"- {nome_da_cor(c)}, {c}, RGB {' '.join(str(v) for v in rgb(c))}" for c in paleta]
    base = list(dict.fromkeys(paleta + ["#FFFFFF", "#000000"]))
    out += ["", "## Contraste entre as cores", "", "Razão de contraste WCAG 2. Texto de leitura pede 4,5:1. Título grande e ícone pedem 3:1.", "", "| Frente | Fundo | Contraste | Uso |", "|---|---|---|---|"]
    pares = []
    for i, x in enumerate(base):
        for y in base[i + 1:]:
            pares.append((contraste(x, y), x, y))
    for r, x, y in sorted(pares, reverse=True):
        out.append(f"| {x} | {y} | {r:.1f}:1".replace(".", ",") + f" | {veredito(r)} |")

    texto = "\n".join(out) + "\n"
    if a.saida:
        pathlib.Path(a.saida).write_text(texto, encoding="utf-8")
        print(f"Relatório gravado em {a.saida}")
    else:
        print(texto)

    if a.prancha:
        if not paleta:
            print("ERRO: nenhuma cor medida, a prancha não foi gerada.", file=sys.stderr)
            return 1
        pathlib.Path(a.prancha).write_text(prancha(a.cliente, linhas, imagens, paleta), encoding="utf-8")
        print(f"Prancha gravada em {a.prancha}")

    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["arquivo", "categoria", "formato", "tamanho_ou_viewbox", "transparencia", "natureza", "fonte", "status", "observacoes"])
            for arq, i in linhas:
                w.writerow([arq.name, "", i["formato"], i["tamanho"], i["alfa"], i["natureza"], "", "", i["obs"]])
        print(f"CSV gravado em {a.csv} (preencha categoria, fonte e status)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
