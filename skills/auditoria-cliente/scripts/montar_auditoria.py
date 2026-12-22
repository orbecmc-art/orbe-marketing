#!/usr/bin/env python3
"""Monta a auditoria do cliente em um HTML único, com a marca do cliente, a partir de um JSON.

Uso:
  python3 montar_auditoria.py auditoria.json                     # gera auditoria.html ao lado
  python3 montar_auditoria.py auditoria.json -o saida.html
  python3 montar_auditoria.py auditoria.json --conferir          # só confere a profundidade
  python3 montar_auditoria.py auditoria.json --rascunho          # monta mesmo com lacuna

Antes de montar, o script confere a profundidade: quantos concorrentes, quantas
publicações, se há acerto e erro com evidência, se a vitrine tem hoje, mercado e ideal.
Abaixo do piso ele não monta, a não ser com --rascunho, que marca a página como rascunho.

O HTML sai com fontes e imagens embutidas: um arquivo só, que abre sem internet.
O modelo do JSON está em ../assets/exemplo-auditoria.json. Caminho de imagem é relativo ao JSON.
Não precisa de biblioteca. Com o Pillow instalado, as imagens grandes são reduzidas.
"""
import argparse
import base64
import html
import io
import json
import mimetypes
import pathlib
import re
import statistics
import sys

try:
    from PIL import Image
except Exception:  # Pillow é opcional
    Image = None

AQUI = pathlib.Path(__file__).resolve().parent
FONTES = AQUI.parent.parent / "design-documentos" / "assets" / "fontes"

# ---------------------------------------------------------------- piso de profundidade
PONTOS_VITRINE = ["usuario", "nome", "foto", "bio", "link", "destaques", "fixados", "feed"]
TIPOS = ["Conexão", "Objeção", "Autoridade", "Crescimento"]
STATUS = {"positivo": "Positivo", "ajustar": "Ajustar", "refazer": "Refazer", "nao_visto": "Não verificado"}


def lista(d, *chaves):
    for c in chaves:
        d = (d or {}).get(c)
    return d or []


def conferir(d):
    """Devolve (faltas, avisos). Falta impede a montagem; aviso só aparece no terminal."""
    faltas, avisos = [], []
    escopo = d.get("escopo", "completa")
    if escopo not in ("completa", "vitrine", "mercado"):
        faltas.append(f"escopo '{escopo}' não existe: use completa, vitrine ou mercado")
    for campo in ("nome", "arroba", "segmento", "data"):
        if not (d.get("cliente") or {}).get(campo):
            faltas.append(f"cliente.{campo} vazio")
    if not (d.get("capa") or {}).get("tese"):
        faltas.append("capa.tese vazia: a capa abre com a conclusão da auditoria")
    if not (d.get("tema") or {}).get("marca"):
        faltas.append("tema.marca vazio: rode a skill brand-kit e confirme as cores antes de montar")
    if len(lista(d, "resumo", "fortes")) < 3 or len(lista(d, "resumo", "travas")) < 3:
        faltas.append("resumo pede ao menos 3 pontos fortes e 3 travas")

    if escopo in ("completa", "vitrine"):
        v = d.get("vitrine") or {}
        vistos = {i.get("id") for i in v.get("itens", [])}
        for p in PONTOS_VITRINE:
            if p not in vistos:
                faltas.append(f"vitrine: falta o ponto '{p}'")
        for i in v.get("itens", []):
            onde = f"vitrine.{i.get('id')}"
            if i.get("status") not in STATUS:
                faltas.append(f"{onde}: status deve ser um de {', '.join(STATUS)}")
            for c in ("hoje", "mercado", "ideal"):
                if not i.get(c):
                    faltas.append(f"{onde}: falta '{c}'")
            if i.get("status") == "nao_visto":
                avisos.append(f"{onde}: não verificado. Consiga o print antes de apresentar ao cliente")
        for lado in ("hoje", "perfil_ideal"):
            if not v.get(lado):
                faltas.append(f"vitrine.{lado} vazio: o perfil de hoje e o ideal aparecem lado a lado")
        ideal = v.get("perfil_ideal") or {}
        if not 3 <= len(ideal.get("bio", [])) <= 5:
            faltas.append("perfil_ideal.bio pede de 3 a 5 linhas")
        if sum(len(x) for x in ideal.get("bio", [])) + max(0, len(ideal.get("bio", [])) - 1) > 150:
            faltas.append("perfil_ideal.bio passa de 150 caracteres, o limite do Instagram")
        if len(ideal.get("nome", "")) > 64:
            faltas.append("perfil_ideal.nome passa de 64 caracteres")
        if len(ideal.get("destaques", [])) < 4:
            faltas.append("perfil_ideal.destaques pede ao menos 4 destaques com capa")
        if len(ideal.get("fixados", [])) != 3:
            faltas.append("perfil_ideal.fixados pede os 3 fixados")
        pubs = lista(d, "conteudo", "publicacoes")
        if len(pubs) < 12:
            faltas.append(f"conteudo: {len(pubs)} publicações medidas; o piso é 12 e o ideal é 30")
        sem = [p.get("titulo", "?") for p in pubs if p.get("tipo") not in TIPOS]
        if sem:
            faltas.append(f"conteudo: {len(sem)} publicação(ões) sem tipo do Framework Orbe ({', '.join(sem[:3])})")
        if any(p.get("pago", 0) > p.get("valor", 0) for p in pubs):
            faltas.append("conteudo: publicação com mais visualização de anúncio do que o total. Confira a ligação entre anúncio e publicação")
        if pubs and not any("pago" in p for p in pubs):
            avisos.append("conteudo: nenhuma publicação diz quanto veio de anúncio. Com acesso à conta, preencha 'pago'; sem acesso, declare em nao_verificado")

    if escopo in ("completa", "mercado"):
        m = d.get("mercado") or {}
        conc = m.get("concorrentes", [])
        if len(conc) < 5:
            faltas.append(f"mercado: {len(conc)} concorrentes; o piso é 5")
        if not any(c.get("grupo") == "referencia" for c in conc):
            faltas.append("mercado: falta ao menos uma referência de fora da praça")
        for c in conc:
            n = c.get("nome", "?")
            if len(c.get("acertos", [])) < 2:
                faltas.append(f"mercado.{n}: pede ao menos 2 coisas que dão certo")
            if len(c.get("erros", [])) < 1:
                faltas.append(f"mercado.{n}: pede ao menos 1 coisa que não dá certo")
            for x in c.get("acertos", []) + c.get("erros", []):
                if not isinstance(x, dict) or not x.get("evidencia"):
                    faltas.append(f"mercado.{n}: ponto sem evidência: {str(x.get('texto', x) if isinstance(x, dict) else x)[:50]}")
            if not c.get("trazer"):
                faltas.append(f"mercado.{n}: falta 'trazer', o que o cliente aproveita daqui")
        if len(lista(d, "mercado", "matriz", "criterios")) < 6:
            faltas.append("mercado.matriz pede ao menos 6 critérios comparados")
        if len(lista(d, "de_fora", "pecas")) < 5:
            faltas.append(f"de_fora: {len(lista(d, 'de_fora', 'pecas'))} peças; o piso é 5 peças que deram certo fora do perfil")
        for p in lista(d, "de_fora", "pecas"):
            for c in ("link", "resultado", "por_que_funciona", "versao_do_cliente"):
                if not p.get(c):
                    faltas.append(f"de_fora '{p.get('titulo', '?')}': falta {c}")
        if not lista(d, "anuncios", "itens"):
            avisos.append("anuncios vazio: confira a Biblioteca de Anúncios da Meta")
        if len(lista(d, "voz", "temas")) < 4:
            avisos.append("voz: menos de 4 temas; leia avaliações do cliente e dos concorrentes")

    if len(d.get("plano", [])) < 3:
        faltas.append("plano pede 30, 60 e 90 dias")
    if not lista(d, "metodo", "fontes"):
        faltas.append("metodo.fontes vazio: a auditoria mostra de onde veio cada dado")
    texto = json.dumps(d, ensure_ascii=False)
    if "—" in texto:
        avisos.append(f"{texto.count('—')} travessão(ões) no texto; a regra de escrita da casa veta")
    n = texto.count("[FALTA")
    if n:
        avisos.append(f"{n} marca(s) [FALTA] vão aparecer na página")
    return faltas, avisos


# ---------------------------------------------------------------- cor
def rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def luz(h):
    c = [(v / 255) / 12.92 if v / 255 <= 0.03928 else ((v / 255 + 0.055) / 1.055) ** 2.4 for v in rgb(h)]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    x, y = sorted((luz(a), luz(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def mistura(a, b, t):
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(rgb(a), rgb(b)))


def ajustar(cor, fundo, minimo):
    """Aproxima a cor do preto ou do branco até ter contraste com o fundo."""
    alvo = "#FFFFFF" if luz(fundo) < 0.3 else "#000000"
    t, c = 0.0, cor
    while contraste(c, fundo) < minimo and t < 1:
        t += 0.05
        c = mistura(cor, alvo, min(t, 1))
    return c


def montar_tema(t, avisos):
    papel, tinta = t.get("papel", "#FFFFFF"), t.get("tinta", "#1B1B1B")
    marca = t["marca"]
    escuro = t.get("escuro") or (marca if luz(marca) < 0.12 else mistura(marca, "#000000", 0.82))
    claro = t.get("sobre_escuro", "#FFFFFF")
    if contraste(tinta, papel) < 7:
        avisos.append(f"tema: texto {tinta} sobre {papel} tem {contraste(tinta, papel):.1f}:1; ajustei para leitura")
        tinta = ajustar(tinta, papel, 7)
    if contraste(claro, escuro) < 7:
        avisos.append(f"tema: texto {claro} sobre {escuro} tem {contraste(claro, escuro):.1f}:1; troquei por branco")
        claro = "#FFFFFF"
    destaque = t.get("destaque", marca)
    sobre_marca = t.get("sobre_marca") or ("#FFFFFF" if contraste("#FFFFFF", marca) >= contraste(tinta, marca) else tinta)

    def superficie(fundo, texto):
        acento = ajustar(destaque, fundo, 4.5)
        barra = ajustar(marca if contraste(marca, fundo) >= 3 else destaque, fundo, 3)
        return {
            "fundo": fundo, "texto": texto, "suave": ajustar(mistura(texto, fundo, 0.35), fundo, 4.5),
            "linha": mistura(texto, fundo, 0.84), "bloco": mistura(texto, fundo, 0.95),
            "acento": acento, "barra": barra, "neutro": ajustar(mistura(texto, fundo, 0.62), fundo, 2.0),
            "bom": ajustar("#2E7D4F", fundo, 4.5), "meio": ajustar("#A85F0A", fundo, 4.5), "ruim": ajustar("#B3261E", fundo, 4.5),
        }
    return {"clara": superficie(papel, tinta), "escura": superficie(escuro, claro), "marca": marca, "sobre_marca": sobre_marca}


# ---------------------------------------------------------------- texto, imagem e fonte
def e(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def url_ok(u):
    return bool(re.match(r"^https?://[^\s\"'<>]+$", str(u or "")))


def rico(s):
    """Texto com **negrito** e [link](https://...). O resto é escapado."""
    t = e(s)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[([^\]]+)\]\((https?://[^\s)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)


def link(u, rotulo):
    return f'<a href="{e(u)}" target="_blank" rel="noopener">{e(rotulo)}</a>' if url_ok(u) else ""


def curto(u):
    return re.sub(r"^https?://(www\.)?", "", str(u)).rstrip("/")[:52]


class Recursos:
    def __init__(self, base, avisos):
        self.base, self.avisos = base, avisos

    def imagem(self, caminho, largura=900):
        if not caminho:
            return ""
        if str(caminho).startswith("data:image/"):
            return caminho
        p = pathlib.Path(caminho)
        p = p if p.is_absolute() else self.base / p
        if not p.is_file():
            self.avisos.append(f"imagem não encontrada: {caminho}")
            return ""
        dados, tipo = p.read_bytes(), mimetypes.guess_type(p.name)[0] or "image/png"
        if Image and tipo in ("image/png", "image/jpeg", "image/webp"):
            try:
                im = Image.open(io.BytesIO(dados))
                if im.width > largura:
                    alfa = im.mode in ("RGBA", "LA", "P")
                    im = im.convert("RGBA" if alfa else "RGB")
                    im.thumbnail((largura, largura * 4))
                    b = io.BytesIO()
                    im.save(b, "PNG" if alfa else "JPEG", **({} if alfa else {"quality": 84}))
                    dados, tipo = b.getvalue(), "image/png" if alfa else "image/jpeg"
            except Exception as erro:
                self.avisos.append(f"imagem não reduzida ({caminho}): {erro}")
        return f"data:{tipo};base64,{base64.b64encode(dados).decode()}"

    def fontes(self, tema):
        css, nomes = [], {}
        proprias = tema.get("arquivos_fonte", [])
        for papel in ("fonte_titulo", "fonte_texto"):
            familia = tema.get(papel) or ("Instrument Sans")
            nomes[papel] = familia
            feitas = [f for f in proprias if f.get("familia") == familia]
            if feitas:
                arquivos = [(self.base / f["arquivo"], str(f.get("peso", 400)), f.get("estilo", "normal")) for f in feitas]
            else:
                chave = familia.replace(" ", "")
                arquivos = [(FONTES / f"{chave}-{s}.ttf", p, est) for s, p, est in
                            (("Regular", "400", "normal"), ("Bold", "700", "normal"), ("Italic", "400", "italic"), ("Variavel", "100 900", "normal"))]
            achou = False
            for arq, peso, estilo in arquivos:
                if not arq.is_file():
                    continue
                achou = True
                fmt = {"woff2": "woff2", "woff": "woff", "otf": "opentype"}.get(arq.suffix[1:].lower(), "truetype")
                b64 = base64.b64encode(arq.read_bytes()).decode()
                regra = f'@font-face{{font-family:"{familia}";src:url(data:font/{fmt};base64,{b64}) format("{fmt}");font-weight:{peso};font-style:{estilo};font-display:swap}}'
                if regra not in css:
                    css.append(regra)
            if not achou:
                self.avisos.append(f"fonte '{familia}' sem arquivo: a página vai usar a do sistema. Informe em tema.arquivos_fonte")
        return "\n".join(css), nomes


# ---------------------------------------------------------------- peças visuais
SIMBOLOS = {
    "sacola": "M6 8h12l1 12H5L6 8Zm3 0V6a3 3 0 0 1 6 0v2",
    "caixa": "M4 8l8-4 8 4v9l-8 4-8-4V8Zm0 0l8 4 8-4M12 12v9",
    "troca": "M5 9h12l-3-3M19 15H7l3 3",
    "oculos": "M3 11h18M4 11a4 4 0 1 0 7 2.5M20 11a4 4 0 1 1-7 2.5M10.5 13q1.5-1.5 3 0",
    "conversa": "M4 5h16v11H10l-4 4v-4H4V5Z",
    "pino": "M12 21s7-6.5 7-11a7 7 0 1 0-14 0c0 4.5 7 11 7 11Zm0-8.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Z",
    "relogio": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18Zm0 4v5l3.5 2",
    "pergunta": "M9 9a3 3 0 1 1 4.5 2.6c-1 .6-1.5 1.2-1.5 2.4M12 17.5v.1",
    "pessoa": "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm-7 8a7 7 0 0 1 14 0",
    "calendario": "M4 6h16v14H4V6Zm0 5h16M8 3v5M16 3v5",
    "documento": "M6 3h8l4 4v14H6V3Zm8 0v4h4M9 12h6M9 16h6",
    "preco": "M4 12V4h8l8 8-8 8-8-8Zm4-4v.1",
    "casa": "M4 11l8-7 8 7v9H4v-9Zm6 9v-6h4v6",
    "certo": "M5 13l4 4L19 7",
    "camera": "M4 8h4l2-3h4l2 3h4v11H4V8Zm8 8.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Z",
}


def selo(status):
    s = status if status in STATUS else "nao_visto"
    forma = {"positivo": '<circle cx="6" cy="6" r="5"/>', "ajustar": '<path d="M6 1l5.5 10H.5z"/>',
             "refazer": '<rect x="1" y="1" width="10" height="10"/>', "nao_visto": '<circle cx="6" cy="6" r="4" fill="none" stroke="currentColor" stroke-width="1.5"/>'}[s]
    return f'<span class="selo {s}"><svg viewBox="0 0 12 12" aria-hidden="true">{forma}</svg>{STATUS[s]}</span>'


def disco(capa, R, tema, classe):
    """Círculo da foto de perfil ou da capa de destaque."""
    capa = capa or {}
    fundo, cor = capa.get("fundo") or tema["marca"], capa.get("cor") or tema["sobre_marca"]
    img = R.imagem(capa.get("imagem"), 480)
    if img:
        ajuste = "contain" if capa.get("ajuste") == "conter" else "cover"
        miolo = f'<img src="{img}" alt="" style="object-fit:{ajuste};{"padding:16%" if ajuste == "contain" else ""}">'
    elif capa.get("simbolo") in SIMBOLOS:
        miolo = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{SIMBOLOS[capa["simbolo"]]}"/></svg>'
    elif capa.get("texto"):
        miolo = f'<b style="--n:{max(len(capa["texto"]), 2)}">{e(capa["texto"])}</b>'
    else:
        return f'<span class="disco vazio {classe}"><i>sem print</i></span>'
    return f'<span class="disco {classe}" style="background:{e(fundo)};color:{e(cor)}">{miolo}</span>'


def perfil(p, titulo, legenda, R, tema, ideal=False):
    n = p.get("numeros", {})
    nums = "".join(f"<div><b>{e(n.get(k, '?'))}</b><span>{r}</span></div>" for k, r in (("publicacoes", "publicações"), ("seguidores", "seguidores"), ("seguindo", "seguindo")))
    bio = "".join(f"<p>{e(x)}</p>" for x in p.get("bio", []))
    botoes = "".join(f"<span>{e(b)}</span>" for b in p.get("botoes", []))
    dest = "".join(f'<li>{disco(x.get("capa"), R, tema, "destaque")}<span>{e(x.get("nome"))}</span></li>' for x in p.get("destaques", []))
    fix = ""
    for f in p.get("fixados", []):
        img = R.imagem(f.get("imagem"), 420)
        fundo = f'<img src="{img}" alt="">' if img else ""
        fix += f'<li class="{"foto" if img else "liso"}">{fundo}<strong>{e(f.get("titulo"))}</strong><small>{e(f.get("papel", ""))}</small></li>'
    fix = f'<ul class="fixados">{fix}</ul>' if fix else '<p class="sem-fixados">Fixados não verificados nesta coleta</p>'
    return f"""<figure class="perfil {'ideal' if ideal else 'hoje'}">
<figcaption><b>{e(titulo)}</b><span>{e(legenda)}</span></figcaption>
<div class="tela">
<p class="arroba">{e(p.get("arroba"))}</p>
<div class="topo">{disco(p.get("foto"), R, tema, "foto")}<div class="nums">{nums}</div></div>
<div class="bio"><p class="nome">{e(p.get("nome"))}</p>{bio}<p class="linkbio">{e(p.get("link", ""))}</p></div>
<div class="botoes">{botoes}</div>
<ul class="destaques">{dest}</ul>
{fix}
</div></figure>"""


def fmt(v):
    """1234 vira 1.234; 32800 vira 32,8 mil."""
    if not isinstance(v, (int, float)):
        return str(v)
    if v >= 1_000_000:
        return f"{v / 1_000_000:.1f}".replace(".", ",").replace(",0", "") + " mi"
    if v >= 10_000:
        return f"{v / 1000:.1f}".replace(".", ",").replace(",0", "") + " mil"
    if isinstance(v, float) and v != int(v):
        return f"{v:.1f}".replace(".", ",")
    return f"{int(v):,}".replace(",", ".")


def barras(itens, unidade="", sufixo="", topo=None):
    """itens: {nome, valor, forte, nota, link, pago, texto}. Todas partem do zero, na mesma escala.
    pago é o trecho que veio de anúncio: aparece vazado, depois do trecho próprio. texto troca o número escrito ("R$ 3,24")."""
    topo = topo or max([i["valor"] + i.get("pago", 0) for i in itens] + [1])
    linhas = ""
    for i in itens:
        larg = max(i["valor"] / topo * 100, 0.6)
        nome = link(i.get("link"), i["nome"]) or e(i["nome"])
        pago = i.get("pago", 0)
        dica = f'{i["nome"]}: {fmt(i["valor"])}{sufixo} {unidade}'.strip() + (f' sem anúncio, mais {fmt(pago)} de anúncio' if pago else "") + (f'. {i["nota"]}' if i.get("nota") else "")
        extra = f'<i class="pago" style="width:{pago / topo * 100:.1f}%"></i>' if pago else ""
        linhas += (f'<div class="barra{" forte" if i.get("forte") else ""}" data-dica="{e(dica)}" tabindex="0"><span class="rot">{nome}</span>'
                   f'<span class="trilho"><i style="width:{larg:.1f}%"></i>{extra}<em>{e(i.get("texto") or fmt(i["valor"]) + sufixo)}{f" + {fmt(pago)}" if pago else ""}</em></span></div>')
    return f'<div class="barras">{linhas}</div>'


def legenda(forte, neutro, pago=False):
    return f'<p class="legenda"><span><i class="forte"></i>{e(forte)}</span><span><i></i>{e(neutro)}</span>{"<span><i class=pago></i>Veio de anúncio</span>" if pago else ""}</p>'


def mapa(m):
    L, A, M = 760, 460, 46
    ex, ey = m["eixo_x"], m["eixo_y"]
    pts = []
    for p in m.get("pontos", []):
        pts.append([M + p["x"] / 100 * (L - 2 * M), A - M - p["y"] / 100 * (A - 2 * M), p])
    usados, corpo = [], ""
    for x, y, p in sorted(pts, key=lambda k: k[1]):
        esquerda = x > L * 0.68
        larg = len(p["nome"]) * 8.4 + 14
        x0 = x - 12 - larg if esquerda else x + 12
        ly = y
        while any(abs(ly - b) < 19 and x0 < c1 and x0 + larg > c0 for b, c0, c1 in usados):
            ly += 19
        usados.append((ly, x0, x0 + larg))
        fio = f'<path class="guia" d="M{x:.0f} {y:.0f}L{(x - 9 if esquerda else x + 9):.0f} {ly:.0f}"/>' if abs(ly - y) > 4 else ""
        cl = "eu" if p.get("cliente") else ""
        corpo += (f'{fio}<circle class="{cl}" cx="{x:.0f}" cy="{y:.0f}" r="{10 if cl else 7}"/>'
                  f'<text class="{cl}" x="{(x - 14 if esquerda else x + 14):.0f}" y="{ly + 5:.0f}" text-anchor="{"end" if esquerda else "start"}">{e(p["nome"])}</text>')
    return f"""<div class="rolar"><svg class="mapa" viewBox="0 0 {L} {A}" role="img" aria-label="Mapa de posicionamento: {e(ex[0])} a {e(ex[1])}, {e(ey[0])} a {e(ey[1])}">
<path class="eixo" d="M{M} {A / 2}H{L - M}M{L / 2} {M - 14}V{A - M + 14}"/>
<text class="cab" x="{M}" y="{A / 2 - 9}">{e(ex[0])}</text><text class="cab" x="{L - M}" y="{A / 2 - 9}" text-anchor="end">{e(ex[1])}</text>
<text class="cab" x="{L / 2}" y="{M - 22}" text-anchor="middle">{e(ey[1])}</text><text class="cab" x="{L / 2}" y="{A - M + 32}" text-anchor="middle">{e(ey[0])}</text>
{corpo}</svg></div>"""


def matriz(m, cliente):
    marcas = {"sim": ('<circle cx="8" cy="8" r="6.5"/>', "tem"), "parcial": ('<circle cx="8" cy="8" r="5.75" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M8 1.5a6.5 6.5 0 0 1 0 13z"/>', "em parte"),
              "nao": ('<circle cx="8" cy="8" r="5.75" fill="none" stroke="currentColor" stroke-width="1.5"/>', "não tem"), "?": ('<path d="M3 8h10" fill="none" stroke="currentColor" stroke-width="1.5"/>', "não verificado")}
    cab = "".join(f'<th scope="col" class="{"eu" if l["nome"] == cliente or l.get("cliente") else ""}">{e(l["nome"])}</th>' for l in m["linhas"])
    corpo = ""
    for k, crit in enumerate(m["criterios"]):
        cel = ""
        for l in m["linhas"]:
            v = (l["valores"] + ["?"] * 20)[k]
            svg, txt = marcas.get(v, marcas["?"])
            cel += f'<td class="v-{ {"sim": "sim", "parcial": "parcial", "nao": "nao"}.get(v, "nv") }{" eu" if l["nome"] == cliente or l.get("cliente") else ""}"><svg viewBox="0 0 16 16" aria-hidden="true">{svg}</svg><span class="oculto">{txt}</span></td>'
        corpo += f'<tr><th scope="row">{e(crit)}</th>{cel}</tr>'
    chave = "".join(f'<span><svg viewBox="0 0 16 16" aria-hidden="true">{s}</svg>{t}</span>' for s, t in marcas.values())
    return f'<div class="rolar"><table class="matriz"><thead><tr><td></td>{cab}</tr></thead><tbody>{corpo}</tbody></table></div><p class="chave">{chave}</p>'


# ---------------------------------------------------------------- seções
def cabeca(aba, titulo, texto):
    return f'<header class="cab-sec"><p class="aba">{e(aba)}</p><h2>{rico(titulo)}</h2>' + (f'<p class="abre">{rico(texto)}</p>' if texto else "") + "</header>"


def leitura(t):
    return f'<p class="leitura">{rico(t)}</p>' if t else ""


def sec_resumo(d, R, T):
    r = d["resumo"]

    def bloco(itens, st):
        return "".join(f'<li>{selo(st)}<h3>{rico(i["titulo"])}</h3><p>{rico(i["texto"])}</p></li>' for i in itens)
    uma = f'<aside class="uma"><p>Se fizer uma coisa só neste mês</p><strong>{rico(r["uma_coisa"])}</strong></aside>' if r.get("uma_coisa") else ""
    return cabeca("Resumo", r.get("titulo", "O que já funciona e o que trava"), r.get("texto")) + \
        f'<div class="duas"><ul class="pontos">{bloco(r["fortes"], "positivo")}</ul><ul class="pontos">{bloco(r["travas"], "ajustar")}</ul></div>{uma}'


def sec_conta(d, R, T):
    c = d["conta"]
    nums = "".join(f'<div><strong>{e(n["valor"])}</strong><span>{e(n["rotulo"])}</span>' + (f'<small>{rico(n["nota"])}</small>' if n.get("nota") else "") + "</div>" for n in c.get("numeros", []))
    s = cabeca("A conta hoje", c.get("titulo", "Os números de partida"), c.get("texto")) + f'<div class="nums-g">{nums}</div>'
    k = c.get("comparativo")
    if k:
        itens = sorted(({"nome": i["nome"], "valor": i["valor"], "forte": i.get("cliente"), "nota": i.get("nota")} for i in k["itens"]), key=lambda i: -i["valor"])
        s += f'<div class="graf"><h3>{e(k["titulo"])}</h3>{barras(itens, k.get("unidade", ""))}{leitura(k.get("leitura"))}</div>'
    if c.get("linha_de_base"):
        s += '<h3 class="sub">Linha de base, para comparar em 30 e 90 dias</h3><div class="rolar"><table class="tab curta"><thead><tr><th>Métrica</th><th>Hoje</th><th>Fonte</th></tr></thead><tbody>' + \
            "".join(f'<tr><td>{rico(x["metrica"])}</td><td>{rico(x["hoje"])}</td><td>{rico(x.get("fonte", ""))}</td></tr>' for x in c["linha_de_base"]) + "</tbody></table></div>"
    return s


def sec_vitrine(d, R, T):
    v = d["vitrine"]
    conta = {s: sum(1 for i in v["itens"] if i["status"] == s) for s in STATUS}
    placar = "".join(f'<i class="{s}" style="flex:{n}"></i>' for s, n in conta.items() if n)
    rot = "".join(f'<li>{selo(s)}<b>{n}</b></li>' for s, n in conta.items() if n)
    s = cabeca("Vitrine", v.get("titulo", "O perfil que o visitante encontra"), v.get("texto"))
    s += f'<div class="lado">{perfil(v["hoje"], "Hoje", v["hoje"].get("legenda", "como o visitante vê"), R, T)}{perfil(v["perfil_ideal"], "Ideal", v["perfil_ideal"].get("legenda", "como propomos"), R, T, True)}</div>'
    s += f'<div class="placar"><div class="faixa">{placar}</div><ul>{rot}</ul></div>'
    for i in v["itens"]:
        teste = ""
        if i["id"] == "foto":
            tam = "".join(f'<span style="--d:{t}px">{disco(v[l].get("foto"), R, T, "prova")}</span>' for l in ("perfil_ideal",) for t in (96, 48, 28))
            teste = f'<div class="tamanhos"><p>A proposta em perfil, em story e em comentário</p>{tam}</div>'
        imp = f'<p class="porque"><b>Por que importa.</b> {rico(i["por_que"])}</p>' if i.get("por_que") else ""
        s += f"""<article class="item"><div class="item-t"><h3>{e(i["ponto"])}</h3>{selo(i["status"])}</div>
<div class="tres"><div><h4>Hoje</h4><p>{rico(i["hoje"])}</p></div><div><h4>O que o mercado faz</h4><p>{rico(i["mercado"])}</p></div><div class="alvo"><h4>Ideal</h4><p>{rico(i["ideal"])}</p></div></div>{teste}{imp}</article>"""
    return s


def sec_conteudo(d, R, T):
    c = d["conteudo"]
    # pago (opcional): visualizações que vieram de anúncio. Medianas e ordem usam só o alcance próprio.
    pubs = [{**p, "pago": p.get("pago", 0), "valor": max(p["valor"] - p.get("pago", 0), 0)} for p in c["publicacoes"]]
    teve_pago = sum(p["pago"] for p in pubs)
    s = cabeca("Conteúdo", c.get("titulo", "O que funcionou no perfil"), c.get("texto"))
    grupos = {}
    for p in pubs:
        grupos.setdefault(p.get("grupo") or p.get("formato") or "Publicações", []).append(p)
    # mediana, e não média simples: um vídeo que estoura não puxa o grupo inteiro
    meio = {g: statistics.median(x["valor"] for x in xs) for g, xs in grupos.items()}
    ordem = sorted(grupos, key=lambda g: -meio[g])
    met = c.get("metrica", "visualizações")
    geral = statistics.median(p["valor"] for p in pubs)
    if teve_pago:
        met += " sem anúncio"
        proprio = sum(p["valor"] for p in pubs)
        s += '<div class="graf"><h3>De onde vieram as visualizações da amostra</h3>' + barras([{"nome": "Alcance próprio", "valor": proprio, "forte": True, "nota": f"{proprio / (proprio + teve_pago):.0%} do total"}, {"nome": "Anúncio", "valor": teve_pago, "nota": f"{teve_pago / (proprio + teve_pago):.0%} do total"}], c.get("metrica", "visualizações")) + leitura(c.get("leitura_pago")) + "</div>"

    def pecas_n(n):
        return f"{n} peça" + ("s" if n != 1 else "")
    if len(ordem) > 1:
        s += f'<div class="graf"><h3>Mediana de {e(met)} por grupo</h3>' + barras([{"nome": f"{g} ({pecas_n(len(grupos[g]))})", "valor": round(meio[g]), "forte": g == ordem[0]} for g in ordem], met)
        s += f'<p class="nota">Mediana é o valor do meio: metade das peças do grupo ficou acima, metade abaixo. A da amostra inteira é {e(fmt(round(geral)))}.</p>{leitura(c.get("leitura_grupos"))}</div>'
    meses = {}
    for p in pubs:
        if re.match(r"^\d{4}-\d{2}", str(p.get("data", ""))):
            meses.setdefault(p["data"][:7], []).append(p["valor"])
    if len(meses) >= 3:
        nomes_mes = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
        s += f'<div class="graf"><h3>Mediana de {e(met)}, mês a mês</h3>' + barras([{"nome": f"{nomes_mes[int(k[5:7]) - 1]} de {k[:4]} ({pecas_n(len(meses[k]))})", "valor": round(statistics.median(meses[k])),
                 "forte": k == max(meses, key=lambda z: statistics.median(meses[z])), "nota": f"Melhor peça do mês: {fmt(max(meses[k]))}"} for k in sorted(meses)], met) + leitura(c.get("leitura_meses")) + "</div>"
    todas = sorted(pubs, key=lambda p: -p["valor"])
    corte = len(todas) if len(todas) <= 20 else 15
    titulo = f"As {len(todas)} publicações da amostra, da maior para a menor" if corte == len(todas) else f"As {corte} maiores das {len(todas)} publicações da amostra"
    s += f'<div class="graf"><h3>{titulo}</h3>'
    if len(ordem) > 1:
        s += legenda(ordem[0], " e ".join(ordem[1:3]) if len(ordem) <= 3 else "Demais grupos", bool(teve_pago))
    linhas = [{"nome": p["titulo"], "valor": p["valor"], "forte": (p.get("grupo") or p.get("formato") or "Publicações") == ordem[0], "nota": f'{p.get("tipo", "")}. {p.get("por_que", "")}'.strip(". "), "link": p.get("link"), "pago": p["pago"]} for p in todas]
    s += barras(linhas[:corte], met)
    if corte < len(todas):
        s += f'<details class="resto"><summary>Ver as outras {len(todas) - corte}</summary>{barras(linhas[corte:], met, topo=max(x["valor"] + x["pago"] for x in linhas))}</details>'
    s += leitura(c.get("leitura")) + "</div>"
    if c.get("destaques"):
        s += '<h3 class="sub">Por que estas peças foram bem ou mal</h3><div class="pecas">'
        for p in c["destaques"]:
            img = R.imagem(p.get("imagem"), 700)
            s += f'<article class="peca">{f"<img src={chr(34)}{img}{chr(34)} alt={chr(34)}{chr(34)}>" if img else ""}<div><p class="res">{e(p.get("resultado"))}</p><h4>{e(p["titulo"])}</h4><p>{rico(p["texto"])}</p><p class="licao"><b>O que levar daqui.</b> {rico(p["licao"])}</p>{link(p.get("link"), curto(p.get("link")))}</div></article>'
        s += "</div>"
    m = c.get("mistura")
    if m:
        # a mistura de hoje sai da própria amostra, para o gráfico nunca divergir da lista acima
        hoje = {t: round(sum(p.get("tipo") == t for p in pubs) / len(pubs) * 100) for t in TIPOS}
        topo = max(list(hoje.values()) + list(m["recomendada"].values()) + [1])
        s += '<div class="graf"><h3>Mistura dos quatro tipos de conteúdo, em % das peças</h3>' + legenda("Recomendada", "Hoje, na amostra") + '<div class="pares">'
        for t in TIPOS:
            h, r = hoje[t], m["recomendada"].get(t, 0)
            s += f'<div class="par"><b>{t}</b><div><span class="trilho" data-dica="{t}, hoje: {h}%" tabindex="0"><i style="width:{max(h / topo * 100, .6):.1f}%"></i><em>{h}%</em></span><span class="trilho forte" data-dica="{t}, recomendada: {r}%" tabindex="0"><i style="width:{max(r / topo * 100, .6):.1f}%"></i><em>{r}%</em></span></div><p>{rico(m.get("notas", {}).get(t, ""))}</p></div>'
        s += "</div>" + leitura(m.get("leitura")) + "</div>"
    return s


def sec_mercado(d, R, T):
    m = d["mercado"]
    s = cabeca("Mercado", m.get("titulo", "Quem disputa o mesmo cliente"), m.get("texto"))
    n = m.get("negocio")
    if n:
        s += f'<div class="negocio"><div><h3>Como se compra neste negócio</h3><p>{rico(n["como_decide"])}</p></div><div><h3>O que o cliente espera encontrar no perfil</h3><ul>' + "".join(f"<li>{rico(x)}</li>" for x in n.get("espera", [])) + "</ul></div></div>"
    if m.get("matriz"):
        s += f'<h3 class="sub">{e(m["matriz"].get("titulo", "Quem tem o quê"))}</h3>' + matriz(m["matriz"], d["cliente"]["nome"]) + leitura(m["matriz"].get("leitura"))
    if m.get("mapa"):
        s += f'<div class="graf"><h3>Onde cada um está</h3>{mapa(m["mapa"])}<p class="nota">Posição por leitura da Orbe a partir de preço, oferta e linguagem de cada marca. Não é medição.</p>{leitura(m["mapa"].get("leitura"))}</div>'
    return s


def sec_concorrentes(d, R, T):
    m = d["mercado"]
    nomes = {"direto": "Disputa direta", "indireto": "Resolve o mesmo problema de outro jeito", "referencia": "Referência de fora da praça"}
    s = cabeca("Concorrentes", m.get("titulo_concorrentes", "O que dá certo e o que não dá certo em cada um"), m.get("texto_concorrentes"))

    def pontos(xs):
        return "".join(f'<li>{rico(x["texto"])}<small>{rico(x.get("evidencia", ""))}</small></li>' for x in xs)
    for g in ("direto", "indireto", "referencia"):
        grupo = [c for c in m["concorrentes"] if c.get("grupo", "direto") == g]
        if not grupo:
            continue
        s += f'<h3 class="sub">{nomes[g]}</h3>'
        for c in grupo:
            dados = " · ".join(e(x) for x in (c.get("arroba"), c.get("seguidores"), c.get("preco")) if x)
            img = R.imagem(c.get("imagem"), 700)
            s += f"""<article class="conc">{f'<img class="print" src="{img}" alt="Perfil de {e(c["nome"])}">' if img else ""}<div class="conc-t"><h4>{link(c.get("link"), c["nome"]) or e(c["nome"])}</h4><p>{dados}</p></div><p class="pos">{rico(c.get("posicionamento", ""))}</p>
<div class="duas"><div class="certo"><h5>{selo("positivo").replace("Positivo", "Dá certo")}</h5><ul>{pontos(c["acertos"])}</ul></div><div class="errado"><h5>{selo("refazer").replace("Refazer", "Não dá certo")}</h5><ul>{pontos(c["erros"])}</ul></div></div>
<p class="trazer"><b>O que trazer para {e(d["cliente"]["nome"])}.</b> {rico(c.get("trazer", ""))}</p></article>"""
    return s


def sec_fora(d, R, T):
    f = d["de_fora"]
    s = cabeca("O que funciona fora", f.get("titulo", "Peças que deram certo em outros perfis e a versão do cliente"), f.get("texto")) + '<div class="fora">'
    for p in f["pecas"]:
        img = R.imagem(p.get("imagem"), 700)
        s += f"""<article>{f'<img src="{img}" alt="">' if img else ""}<div class="ref"><p class="res">{e(p["resultado"])}</p><h4>{e(p["titulo"])}</h4><p class="de">{e(p.get("conta", ""))}{" · " + e(p["formato"]) if p.get("formato") else ""}</p><p>{rico(p["por_que_funciona"])}</p>{link(p.get("link"), curto(p.get("link")))}
<div class="versao"><h5>Versão para {e(d["cliente"]["nome"])}</h5><p>{rico(p["versao_do_cliente"])}</p></div></div></article>"""
    s += "</div>" + leitura(f.get("leitura"))
    if f.get("evitar"):
        s += '<h3 class="sub">O que não vale copiar</h3><ul class="lista">' + "".join(f"<li>{rico(x)}</li>" for x in f["evitar"]) + "</ul>"
    return s


def sec_anuncios(d, R, T):
    a = d["anuncios"]
    itens = sorted(a["itens"], key=lambda i: -i["ativos"])
    s = cabeca("Anúncios", a.get("titulo", "O que os concorrentes pagam para mostrar"), a.get("texto"))
    s += '<div class="graf"><h3>Anúncios ativos na Biblioteca da Meta</h3>' + barras([{"nome": i["anunciante"], "valor": i["ativos"], "forte": i.get("cliente"), "nota": i.get("mensagem")} for i in itens], "anúncios") + "</div>"
    s += '<div class="rolar"><table class="tab"><thead><tr><th>Anunciante</th><th>Mais antigo no ar</th><th>O que dizem</th><th>Leitura</th></tr></thead><tbody>' + \
        "".join(f'<tr class="{"eu" if i.get("cliente") else ""}"><td><b>{e(i["anunciante"])}</b></td><td>{e(i.get("mais_antigo", ""))}</td><td>{rico(i.get("mensagem", ""))}</td><td>{rico(i.get("leitura", ""))}</td></tr>' for i in itens) + "</tbody></table></div>"
    s += leitura(a.get("leitura")) + (f'<p class="nota">{rico(a["fonte"])}</p>' if a.get("fonte") else "")
    for b in a.get("desempenho", []):  # conta de anúncios do próprio cliente, quando há acesso
        s += f'<div class="graf"><h3>{e(b["titulo"])}</h3>' + barras(b["itens"], b.get("unidade", "")) + leitura(b.get("leitura")) + "</div>"
    return s


def sec_voz(d, R, T):
    v = d["voz"]
    s = cabeca("Voz do cliente", v.get("titulo", "O que o público elogia, teme e reclama"), v.get("texto")) + '<div class="voz">'
    for t in v["temas"]:
        s += f'<article><h4>{e(t["tema"])}</h4><p class="diz">{rico(t["frase"])}</p><small>{rico(t["onde"])}</small><p class="uso"><b>Como usar.</b> {rico(t["uso"])}</p></article>'
    return s + "</div>" + leitura(v.get("leitura"))


def sec_funil(d, R, T):
    f = d["funil"]
    s = cabeca("Caminho até a venda", f.get("titulo", "Onde o interesse se perde"), f.get("texto")) + '<ol class="funil">'
    for t in f["etapas"]:
        g = int(t.get("gravidade", 1))
        nivel = {1: "vaza pouco", 2: "vaza", 3: "vaza muito"}[max(1, min(3, g))]
        s += f'<li class="g{g}"><div class="et"><h3>{e(t["nome"])}</h3><span class="nivel" aria-label="{nivel}"><i></i><i></i><i></i><em>{nivel}</em></span></div>' + \
            (f'<p><b>Funciona.</b> {rico(t["funciona"])}</p>' if t.get("funciona") else "") + (f'<p><b>Vaza.</b> {rico(t["vaza"])}</p>' if t.get("vaza") else "") + \
            (f'<p class="conserto"><b>Conserto.</b> {rico(t["conserto"])}</p>' if t.get("conserto") else "") + "</li>"
    return s + "</ol>"


def sec_ideias(d, R, T):
    i = d["ideias"]
    s = cabeca("Primeiras peças", i.get("titulo", "O que gravar primeiro"), i.get("texto")) + '<div class="rolar"><table class="tab ideias"><thead><tr><th>Peça</th><th>Tipo e formato</th><th>Gancho falado</th><th>De onde veio</th></tr></thead><tbody>'
    for p in i["pecas"]:
        s += f'<tr><td><b>{rico(p["titulo"])}</b></td><td>{e(p["tipo"])}<br>{e(p["formato"])}</td><td>{rico(p["gancho"])}</td><td>{rico(p["origem"])}</td></tr>'
    return s + "</tbody></table></div>"


def sec_sintese(d, R, T):
    x = d["sintese"]
    s = cabeca("Manter e corrigir", x.get("titulo", "O que não mexer e o que corrigir primeiro"), x.get("texto"))
    s += '<div class="duas sint"><div><h3 class="sub">Manter</h3><ul class="lista">' + "".join(f"<li>{rico(i)}</li>" for i in x["manter"]) + '</ul></div><div><h3 class="sub">Corrigir, por prioridade</h3><ol class="lista">'
    return s + "".join(f'<li>{rico(i["texto"])}<small>Impacto {e(i.get("impacto", "?"))}, esforço {e(i.get("esforco", "?"))}</small></li>' for i in x["corrigir"]) + "</ol></div></div>"


def sec_plano(d, R, T):
    s = cabeca("Plano", d.get("plano_titulo", "Os próximos 90 dias"), d.get("plano_texto")) + '<div class="plano">'
    for f in d["plano"]:
        s += f'<article><div class="quando"><strong>{e(f["periodo"])}</strong><span>{e(f["nome"])}</span></div><div><ul>' + \
            "".join(f'<li><b>{rico(i["titulo"])}</b> {rico(i["texto"])}' + (f'<small>{e(i["dono"])}</small>' if i.get("dono") else "") + "</li>" for i in f["itens"]) + \
            "</ul>" + (f'<p class="marco"><b>Marco.</b> {rico(f["marco"])}</p>' if f.get("marco") else "") + "</div></article>"
    return s + "</div>"


def sec_metodo(d, R, T):
    m = d["metodo"]
    s = cabeca("Método e fontes", m.get("titulo", "De onde veio cada dado"), m.get("coleta"))
    s += '<ul class="fontes">' + "".join(f'<li>{link(f.get("url"), f["nome"]) or e(f["nome"])}<small>{e(f.get("data", ""))}</small></li>' for f in m["fontes"]) + "</ul>"
    if m.get("nao_verificado"):
        s += '<h3 class="sub">O que ainda não foi verificado</h3><ul class="lista">' + "".join(f"<li>{rico(x)}</li>" for x in m["nao_verificado"]) + "</ul>"
    return s


# id, nome no índice, função, superfície, teste de presença
SECOES = [
    ("resumo", "Resumo", sec_resumo, "clara", lambda d: d.get("resumo")),
    ("conta", "Conta", sec_conta, "clara", lambda d: d.get("conta")),
    ("vitrine", "Vitrine", sec_vitrine, "clara", lambda d: d.get("vitrine")),
    ("conteudo", "Conteúdo", sec_conteudo, "escura", lambda d: lista(d, "conteudo", "publicacoes")),
    ("mercado", "Mercado", sec_mercado, "clara", lambda d: d.get("mercado")),
    ("concorrentes", "Concorrentes", sec_concorrentes, "clara", lambda d: lista(d, "mercado", "concorrentes")),
    ("fora", "O que funciona fora", sec_fora, "escura", lambda d: lista(d, "de_fora", "pecas")),
    ("anuncios", "Anúncios", sec_anuncios, "clara", lambda d: lista(d, "anuncios", "itens")),
    ("voz", "Voz do cliente", sec_voz, "clara", lambda d: lista(d, "voz", "temas")),
    ("funil", "Funil", sec_funil, "clara", lambda d: lista(d, "funil", "etapas")),
    ("sintese", "Manter e corrigir", sec_sintese, "escura", lambda d: d.get("sintese")),
    ("ideias", "Primeiras peças", sec_ideias, "clara", lambda d: lista(d, "ideias", "pecas")),
    ("plano", "Plano", sec_plano, "clara", lambda d: d.get("plano")),
    ("metodo", "Fontes", sec_metodo, "clara", lambda d: d.get("metodo")),
]


def montar(d, base, avisos, rascunho=False):
    R = Recursos(base, avisos)
    tema = d.get("tema") or {}
    tema.setdefault("marca", "#333333")
    T = montar_tema(tema, avisos)
    css_fontes, nomes = R.fontes(tema)
    c, capa = d["cliente"], d["capa"]

    def vars_(s):
        return ";".join(f"--{k}:{v}" for k, v in s.items())
    raiz = f'--marca:{T["marca"]};--sobre-marca:{T["sobre_marca"]};--ft:"{nomes["fonte_titulo"]}",Georgia,serif;--fx:"{nomes["fonte_texto"]}",system-ui,sans-serif;--raio:{int(tema.get("raio", 4))}px;--peso-t:{int(tema.get("peso_titulo", 400))};--linha-t:{float(tema.get("entrelinha_titulo", 1.08))}'
    css = (AQUI.parent / "assets" / "auditoria.css").read_text(encoding="utf-8")
    css = f"{css_fontes}\n:root{{{raiz}}}\n.clara{{{vars_(T['clara'])}}}\n.escura{{{vars_(T['escura'])}}}\n{css}\n@media print{{.escura:not(.capa){{{vars_(T['clara'])}}}}}"

    sup_capa = "clara" if tema.get("capa") == "clara" else "escura"
    logo = R.imagem(tema.get("logo_claro" if sup_capa == "clara" else "logo_escuro"), 800)
    marca = f'<img class="logo" src="{logo}" alt="{e(c["nome"])}">' if logo else f'<p class="logo-t">{e(c["nome"])}</p>'
    tese = e(capa["tese"])
    if capa.get("realce") and e(capa["realce"]) in tese:
        tese = tese.replace(e(capa["realce"]), f'<em>{e(capa["realce"])}</em>', 1)
    foto = R.imagem(tema.get("capa_imagem"), 1400)
    nums = "".join(f'<div><strong>{e(n["valor"])}</strong><span>{e(n["rotulo"])}</span></div>' for n in capa.get("numeros", []))
    faixa = ""
    if d.get("demonstracao"):
        faixa = '<p class="faixa-aviso">Demonstração com dados fictícios. Serve de modelo e não vale como auditoria.</p>'
    elif rascunho:
        faixa = '<p class="faixa-aviso">Rascunho interno: a coleta está incompleta. Não enviar ao cliente.</p>'

    ativas = [s for s in SECOES if s[4](d)]
    indice = "".join(f'<a href="#{i}">{n}</a>' for i, n, *_ in ativas)
    corpo = "".join(f'<section id="{i}" class="{sup}"><div class="w">{fn(d, R, T)}</div></section>' for i, n, fn, sup, _ in ativas)
    meta = " · ".join(e(x) for x in (c.get("arroba"), c.get("cidade"), c.get("data")) if x)
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Auditoria de {e(c["nome"])}</title><meta name="robots" content="noindex">
<style>{css}</style></head><body class="clara">
{faixa}<header class="capa {sup_capa}{' com-foto' if foto else ''}"><div class="w"><div class="topo-capa">{marca}<p>{meta}</p></div>
<div class="tese"><div><h1>{tese}</h1><p>{rico(capa.get("abertura", ""))}</p></div>{f'<img class="foto-capa" src="{foto}" alt="">' if foto else ""}</div>
<div class="nums-g">{nums}</div></div></header>
<nav class="indice clara" aria-label="Seções"><div class="w">{indice}</div></nav>
<main>{corpo}</main>
<footer class="escura"><div class="w"><p>{e(c["nome"])} · {e(c.get("segmento", ""))}</p><p>Auditoria feita pela {e(c.get("agencia", "Orbe"))} em {e(c["data"])}. Números públicos mudam com o tempo.</p></div></footer>
<div id="dica" role="status" hidden></div>
<script>{(AQUI.parent / "assets" / "auditoria.js").read_text(encoding="utf-8")}</script>
</body></html>"""


def main():
    ap = argparse.ArgumentParser(description="Monta a auditoria do cliente em HTML")
    ap.add_argument("json", help="dados da auditoria")
    ap.add_argument("-o", "--saida", help="HTML de saída (padrão: mesmo nome do JSON)")
    ap.add_argument("--conferir", action="store_true", help="só confere a profundidade")
    ap.add_argument("--rascunho", action="store_true", help="monta mesmo abaixo do piso, com aviso na página")
    a = ap.parse_args()
    origem = pathlib.Path(a.json).resolve()
    try:
        d = json.loads(origem.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as erro:
        sys.exit(f"ERRO   não consegui ler {a.json}: {erro}")
    faltas, avisos = conferir(d)
    for f in faltas:
        print(f"FALTA  {f}")
    if a.conferir or (faltas and not a.rascunho):
        for x in avisos:
            print(f"AVISO  {x}")
        print("Profundidade: " + (f"abaixo do piso, {len(faltas)} item(ns). Volte à coleta ou monte com --rascunho." if faltas else "no piso ou acima. Pode montar."))
        sys.exit(1 if faltas else 0)
    try:
        pagina = montar(d, origem.parent, avisos, rascunho=bool(faltas))
    except (KeyError, TypeError) as erro:
        sys.exit(f"ERRO   campo ausente ou com formato errado no JSON: {erro}. Compare com assets/exemplo-auditoria.json")
    for x in avisos:
        print(f"AVISO  {x}")
    saida = pathlib.Path(a.saida).resolve() if a.saida else origem.with_suffix(".html")
    saida.write_text(pagina, encoding="utf-8")
    print(f"HTML: {saida} ({saida.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
