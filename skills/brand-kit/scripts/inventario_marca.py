#!/usr/bin/env python3
"""Inventário dos arquivos de marca: mede cada logo, tira as cores e calcula os contrastes.

Uso:
  python3 inventario_marca.py pasta-de-logos/
  python3 inventario_marca.py pasta-de-logos/ --cores "#064434,#F5A524,#F3F5F2"
  python3 inventario_marca.py pasta-de-logos/ -o inventario.md --csv INVENTARIO.csv

O que sai:
  1. Tabela de arquivos: formato, tamanho, transparência, natureza (vetor, raster, misto),
     classe (clara, escura, colorida) e em que fundo cada um funciona.
  2. Cores encontradas nos arquivos, em ordem de presença.
  3. Tabela de contraste (WCAG 2) entre as cores da marca, branco e preto, com o
     veredito de uso: texto, só título grande ou não usar.

Somente leitura: não altera, não converte e não renomeia nenhum arquivo.
SVG é lido sem biblioteca. PNG, JPG e WebP precisam do Pillow (pip install Pillow);
sem ele, os arquivos de imagem são listados sem medição.
"""
import argparse
import csv
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

try:
    from PIL import Image
except Exception:  # Pillow é opcional
    Image = None

RASTER = {".png", ".jpg", ".jpeg", ".webp"}
HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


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
    for h in HEX.findall(dados):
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


def ler_raster(caminho):
    info = {"formato": caminho.suffix[1:].upper(), "tamanho": "", "alfa": "", "natureza": "raster", "classe": "", "fundo": "", "cores": {}, "obs": ""}
    if Image is None:
        info["obs"] = "sem medição (instale o Pillow)"
        return info
    try:
        im = Image.open(caminho)
        info["tamanho"] = f"{im.width} x {im.height} px"
        rgba = im.convert("RGBA")
    except Exception as e:
        info["obs"] = f"não foi possível abrir: {e}"
        return info
    rgba.thumbnail((240, 240))
    pixels = pixels_de(rgba)
    opacos = [p for p in pixels if p[3] > 128]
    transparentes = len(pixels) - len(opacos)
    info["alfa"] = "sim" if transparentes > len(pixels) * 0.02 else "não"
    if info["alfa"] == "não":
        info["obs"] = "sem transparência: é logo com fundo ou foto"
    if not opacos:
        info["obs"] = "imagem vazia"
        return info
    conta = {}
    for r, g, b, _ in opacos:
        chave = "#%02X%02X%02X" % (round(r / 17) * 17, round(g / 17) * 17, round(b / 17) * 17)
        conta[chave] = conta.get(chave, 0) + 1
    total = len(opacos)
    relevantes = {c: n for c, n in conta.items() if n / total >= 0.03}
    info["cores"] = relevantes or dict(sorted(conta.items(), key=lambda x: -x[1])[:1])
    classificar(info, info["cores"])
    if im.width < 500 and info["alfa"] == "sim":
        info["obs"] = (info["obs"] + " " if info["obs"] else "") + "baixa resolução para uso grande"
    return info


def cor_exata(caminho, aproximada):
    """Troca a cor arredondada pela cor real mais frequente perto dela."""
    if Image is None:
        return aproximada
    try:
        im = Image.open(caminho).convert("RGBA")
        im.thumbnail((240, 240))
    except Exception:
        return aproximada
    alvo = rgb(aproximada)
    conta = {}
    for r, g, b, a in pixels_de(im):
        if a > 200 and abs(r - alvo[0]) <= 9 and abs(g - alvo[1]) <= 9 and abs(b - alvo[2]) <= 9:
            conta[(r, g, b)] = conta.get((r, g, b), 0) + 1
    if not conta:
        return aproximada
    r, g, b = max(conta.items(), key=lambda x: x[1])[0]
    return "#%02X%02X%02X" % (r, g, b)


def main():
    ap = argparse.ArgumentParser(description="Inventário dos arquivos de marca, cores e contrastes")
    ap.add_argument("caminhos", nargs="+", help="pastas ou arquivos de logo (SVG, PNG, JPG, WebP)")
    ap.add_argument("--cores", help="cores oficiais separadas por vírgula; sem isso, usa as encontradas nos arquivos")
    ap.add_argument("-o", "--saida", help="grava o relatório em Markdown neste arquivo")
    ap.add_argument("--csv", help="grava também a tabela de arquivos em CSV")
    a = ap.parse_args()

    arquivos = []
    for c in a.caminhos:
        p = pathlib.Path(c)
        if p.is_dir():
            arquivos += sorted(x for x in p.rglob("*") if x.is_file() and x.suffix.lower() in RASTER | {".svg"})
        elif p.is_file():
            arquivos.append(p)
        else:
            print(f"AVISO: não encontrado: {c}", file=sys.stderr)
    arquivos = [x for x in arquivos if not x.name.startswith("._") and "__MACOSX" not in x.parts]
    if not arquivos:
        print("ERRO: nenhum arquivo de imagem ou SVG encontrado.", file=sys.stderr)
        return 1

    linhas, presenca = [], {}
    for arq in arquivos:
        info = ler_svg(arq) if arq.suffix.lower() == ".svg" else ler_raster(arq)
        if arq.suffix.lower() != ".svg" and info["cores"]:
            info["cores"] = {cor_exata(arq, c): n for c, n in info["cores"].items()}
        if info.get("alfa") != "não":  # foto e logo com fundo não entram na paleta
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
        paleta = [c for c, _ in sorted(presenca.items(), key=lambda x: (-x[1], x[0]))][:6]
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
