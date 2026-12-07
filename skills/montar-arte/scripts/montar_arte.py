#!/usr/bin/env python3
"""Monta uma arte em camadas a partir de uma ficha de montagem (JSON).

A imagem de fundo vem pronta (foto ou imagem gerada). O texto é digitado com a
fonte da marca e a logo entra do arquivo original, sem passar por gerador de imagem.

Saídas, na pasta da ficha ou em --saida:
  <peca>.png          a arte final, no tamanho exato do formato
  <peca>.html         a mesma arte, editável (cada camada é um elemento)
  <peca>.jsx          com --jsx: script que remonta a arte em camadas no Photoshop
  relatório no terminal: tamanho, camadas, avisos de logo ampliada, texto cortado
                         e camada fora da área segura

Uso:
  python3 montar_arte.py ficha.json
  python3 montar_arte.py ficha.json --jsx --escala 2 --saida ./entrega

Precisa de Google Chrome ou Chromium. Pillow é opcional (confere o tamanho da logo).
"""
import argparse
import html
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

CANDIDATOS = [
    os.environ.get("CHROME_BIN"),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
    "/opt/pw-browsers/chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]
TIPOS = {"imagem", "logo", "texto", "forma"}
ALINHA = {"esquerda": "left", "centro": "center", "direita": "right"}


def achar_chrome():
    for c in CANDIDATOS:
        if not c:
            continue
        if os.path.isfile(c):
            return c
        achado = shutil.which(c)
        if achado:
            return achado
    return None


def erro(msg):
    sys.exit(f"ERRO  {msg}")


def cor_ok(c):
    return isinstance(c, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", c) is not None


def ler_ficha(caminho):
    try:
        ficha = json.loads(caminho.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        erro(f"não consegui ler a ficha: {e}")
    fmt = ficha.get("formato") or {}
    if not (isinstance(fmt.get("largura"), int) and isinstance(fmt.get("altura"), int)):
        erro("a ficha precisa de formato.largura e formato.altura em pixels inteiros")
    camadas = ficha.get("camadas")
    if not isinstance(camadas, list) or not camadas:
        erro("a ficha precisa de uma lista de camadas (a primeira fica embaixo)")
    base = caminho.parent
    for i, c in enumerate(camadas, 1):
        tipo = c.get("tipo")
        if tipo not in TIPOS:
            erro(f"camada {i}: tipo deve ser imagem, logo, texto ou forma")
        c.setdefault("nome", f"{tipo}-{i}")
        for campo in ("x", "y"):
            if not isinstance(c.get(campo), (int, float)):
                erro(f"camada {c['nome']}: falta {campo} em pixels")
        if tipo in ("imagem", "logo"):
            arq = base / str(c.get("arquivo", ""))
            if not arq.is_file():
                erro(f"camada {c['nome']}: arquivo não encontrado: {c.get('arquivo')}")
            c["_caminho"] = arq.resolve()
            if not isinstance(c.get("largura"), (int, float)):
                erro(f"camada {c['nome']}: falta largura em pixels")
            if tipo == "logo" and "altura" in c:
                erro(f"camada {c['nome']}: logo só recebe largura; a altura segue a proporção do arquivo")
            if tipo == "imagem" and not isinstance(c.get("altura"), (int, float)):
                erro(f"camada {c['nome']}: imagem precisa de largura e altura da moldura")
        if tipo == "forma":
            for campo in ("largura", "altura"):
                if not isinstance(c.get(campo), (int, float)):
                    erro(f"camada {c['nome']}: falta {campo}")
            if not cor_ok(c.get("cor")):
                erro(f"camada {c['nome']}: cor deve ser hex de seis dígitos, como #064434")
        if tipo == "texto":
            if not str(c.get("texto", "")).strip():
                erro(f"camada {c['nome']}: texto vazio")
            for campo in ("largura", "tamanho"):
                if not isinstance(c.get(campo), (int, float)):
                    erro(f"camada {c['nome']}: falta {campo}")
            if not c.get("fonte"):
                erro(f"camada {c['nome']}: falta o nome da fonte")
            if not cor_ok(c.get("cor")):
                erro(f"camada {c['nome']}: cor deve ser hex de seis dígitos")
            if c.get("arquivo_fonte"):
                f = base / c["arquivo_fonte"]
                if not f.is_file():
                    erro(f"camada {c['nome']}: arquivo de fonte não encontrado: {c['arquivo_fonte']}")
                c["_fonte"] = f.resolve()
    return ficha


def montar_html(ficha):
    w, h = ficha["formato"]["largura"], ficha["formato"]["altura"]
    seg = ficha.get("area_segura") or {}
    fontes, partes = {}, []
    for i, c in enumerate(ficha["camadas"]):
        nome = html.escape(c["nome"], quote=True)
        estilo = [f"left:{c['x']}px", f"top:{c['y']}px", f"z-index:{i + 1}"]
        if "opacidade" in c:
            estilo.append(f"opacity:{c['opacidade']}")
        if c["tipo"] in ("imagem", "logo"):
            estilo.append(f"width:{c['largura']}px")
            if c["tipo"] == "imagem":
                ajuste = "cover" if c.get("ajuste", "cobrir") == "cobrir" else "contain"
                estilo += [f"height:{c['altura']}px", f"object-fit:{ajuste}"]
            else:
                estilo.append("height:auto")
            partes.append(f'<img class="camada {c["tipo"]}" data-nome="{nome}" data-tipo="{c["tipo"]}" '
                          f'src="{c["_caminho"].as_uri()}" style="{";".join(estilo)}">')
        elif c["tipo"] == "forma":
            estilo += [f"width:{c['largura']}px", f"height:{c['altura']}px", f"background:{c['cor']}"]
            if c.get("raio"):
                estilo.append(f"border-radius:{c['raio']}px")
            partes.append(f'<div class="camada forma" data-nome="{nome}" data-tipo="forma" style="{";".join(estilo)}"></div>')
        else:
            if c.get("_fonte"):
                fontes[(c["fonte"], c.get("peso", 400))] = c["_fonte"]
            estilo += [
                f"width:{c['largura']}px", f"font-family:'{c['fonte']}'", f"font-weight:{c.get('peso', 400)}",
                f"font-size:{c['tamanho']}px", f"line-height:{c.get('entrelinha', 1.15)}", f"color:{c['cor']}",
                f"text-align:{ALINHA.get(c.get('alinhamento', 'esquerda'), 'left')}",
                f"letter-spacing:{c.get('espacamento', 0)}em",
            ]
            if c.get("caixa_alta"):
                estilo.append("text-transform:uppercase")
            if "altura" in c:
                estilo.append(f"max-height:{c['altura']}px")
            texto = html.escape(str(c["texto"])).replace("\n", "<br>")
            partes.append(f'<div class="camada texto" data-nome="{nome}" data-tipo="texto" style="{";".join(estilo)}">{texto}</div>')
    faces = "\n".join(
        f"@font-face {{ font-family: '{fam}'; src: url('{arq.as_uri()}'); font-weight: {peso}; }}"
        for (fam, peso), arq in fontes.items())
    fundo = (ficha.get("fundo") or {}).get("cor", "#FFFFFF")
    medidor = """
<script>
document.fonts.ready.then(function () {
  var W = %d, H = %d, seg = %s, saida = [];
  document.querySelectorAll('.camada').forEach(function (el) {
    var r = el.getBoundingClientRect(), o = { nome: el.dataset.nome, tipo: el.dataset.tipo,
      x: Math.round(r.left), y: Math.round(r.top), largura: Math.round(r.width), altura: Math.round(r.height) };
    if (el.tagName === 'IMG') { o.natural = el.naturalWidth; o.carregou = el.complete && el.naturalWidth > 0; }
    if (o.tipo === 'texto') {
      o.cortado = el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1;
      o.fonte_ok = document.fonts.check(getComputedStyle(el).fontWeight + ' ' + getComputedStyle(el).fontSize + ' ' + getComputedStyle(el).fontFamily);
    }
    o.fora = r.left < 0 || r.top < 0 || r.right > W + 0.5 || r.bottom > H + 0.5;
    if (o.tipo === 'texto' || o.tipo === 'logo') {
      o.fora_segura = r.left < (seg.esquerda || 0) - 0.5 || r.top < (seg.topo || 0) - 0.5 ||
        r.right > W - (seg.direita || 0) + 0.5 || r.bottom > H - (seg.base || 0) + 0.5;
    }
    saida.push(o);
  });
  var pre = document.createElement('pre'); pre.id = 'medidas'; pre.textContent = JSON.stringify(saida);
  document.body.appendChild(pre);
});
</script>""" % (w, h, json.dumps(seg))
    titulo = html.escape(f"{ficha.get('cliente', 'cliente')} · {ficha.get('peca', 'arte')}")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{titulo}</title>
<style>
{faces}
html, body {{ margin: 0; padding: 0; }}
body {{ width: {w}px; height: {h}px; overflow: hidden; }}
.arte {{ position: relative; width: {w}px; height: {h}px; overflow: hidden; background: {fundo}; }}
.camada {{ position: absolute; margin: 0; display: block; }}
.texto {{ overflow: hidden; white-space: normal; text-rendering: geometricPrecision; -webkit-font-smoothing: antialiased; }}
#medidas {{ display: none; }}
</style>
</head>
<body>
<div class="arte">
{chr(10).join(partes)}
</div>
{medidor}
</body>
</html>
"""


def rodar_chrome(chrome, args, timeout=120):
    base = [chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
            "--allow-file-access-from-files", "--virtual-time-budget=6000"]
    return subprocess.run(base + args, capture_output=True, text=True, timeout=timeout)


def medir(chrome, arq_html, w, h):
    r = rodar_chrome(chrome, [f"--window-size={w},{h}", "--dump-dom", arq_html.as_uri()])
    m = re.search(r'<pre id="medidas">(.*?)</pre>', r.stdout, flags=re.S)
    if not m:
        return None
    return json.loads(html.unescape(m.group(1)))


def js(s):
    return json.dumps(str(s), ensure_ascii=True)


def montar_jsx(ficha, medidas, destino_psd):
    """Script ExtendScript para o Photoshop: uma camada por item da ficha, na mesma ordem."""
    w, h = ficha["formato"]["largura"], ficha["formato"]["altura"]
    alt = {m["nome"]: m for m in (medidas or [])}
    L = [
        "#target photoshop",
        "// Gerado por montar_arte.py (plugin orbe-marketing). Arquivo > Scripts > Procurar... e escolha este arquivo.",
        "// A logo e as imagens entram como objeto inteligente, a partir do arquivo original. O texto fica editável.",
        "app.preferences.rulerUnits = Units.PIXELS;",
        "app.preferences.typeUnits = TypeUnits.PIXELS;",
        "var avisos = [];",
        f"var doc = app.documents.add(UnitValue({w}, 'px'), UnitValue({h}, 'px'), 72, {js(ficha.get('peca', 'arte'))}, NewDocumentMode.RGB, DocumentFill.TRANSPARENT);",
        "function hex(c) { var s = new SolidColor(); s.rgb.hexValue = c.replace('#', ''); return s; }",
        "function colocar(caminho, nome) {",
        "  var f = new File(caminho);",
        "  if (!f.exists) { avisos.push('Arquivo não encontrado: ' + caminho); return null; }",
        "  var d = new ActionDescriptor();",
        "  d.putPath(charIDToTypeID('null'), f);",
        "  d.putEnumerated(charIDToTypeID('FTcs'), charIDToTypeID('QCSt'), charIDToTypeID('Qcsa'));",
        "  executeAction(charIDToTypeID('Plc '), d, DialogModes.NO);",
        "  doc.activeLayer.name = nome; return doc.activeLayer;",
        "}",
        "function medidas(l) { var b = l.bounds; return { x: b[0].as('px'), y: b[1].as('px'), w: b[2].as('px') - b[0].as('px'), h: b[3].as('px') - b[1].as('px') }; }",
        "function encaixar(l, x, y, largura) {  // mantém a proporção: só a largura manda",
        "  var m = medidas(l), s = largura / m.w * 100; l.resize(s, s, AnchorPosition.TOPLEFT);",
        "  m = medidas(l); l.translate(x - m.x, y - m.y);",
        "}",
        "function cobrir(l, x, y, largura, altura) {  // preenche a moldura sem distorcer",
        "  var m = medidas(l), s = Math.max(largura / m.w, altura / m.h) * 100; l.resize(s, s, AnchorPosition.MIDDLECENTER);",
        "  m = medidas(l); l.translate(x + (largura - m.w) / 2 - m.x, y + (altura - m.h) / 2 - m.y);",
        "}",
        "function forma(nome, x, y, largura, altura, cor, opacidade) {",
        "  var l = doc.artLayers.add(); l.name = nome;",
        "  doc.selection.select([[x, y], [x + largura, y], [x + largura, y + altura], [x, y + altura]]);",
        "  doc.selection.fill(hex(cor)); doc.selection.deselect(); l.opacity = opacidade; return l;",
        "}",
        "function texto(nome, conteudo, fonte, tamanho, entrelinha, cor, x, y, largura, altura, alinhamento, tracking, caixaAlta) {",
        "  var l = doc.artLayers.add(); l.kind = LayerKind.TEXT; l.name = nome;",
        "  var t = l.textItem; t.kind = TextType.PARAGRAPHTEXT; t.contents = conteudo;",
        "  t.size = UnitValue(tamanho, 'px'); t.color = hex(cor);",
        "  try { t.font = fonte; } catch (e) { avisos.push('Fonte não instalada: ' + fonte + ' (camada ' + nome + ')'); }",
        "  if (t.font !== fonte) { avisos.push('Fonte não aplicada na camada ' + nome + ': pedido ' + fonte + ', ficou ' + t.font); }",
        "  t.useAutoLeading = false; t.leading = UnitValue(tamanho * entrelinha, 'px'); t.tracking = tracking;",
        "  t.justification = alinhamento; if (caixaAlta) { t.capitalization = TextCase.ALLCAPS; }",
        "  t.width = UnitValue(largura, 'px'); t.height = UnitValue(altura, 'px');",
        "  t.position = [UnitValue(x, 'px'), UnitValue(y, 'px')]; return l;",
        "}",
        "var l;",
    ]
    just = {"esquerda": "Justification.LEFT", "centro": "Justification.CENTER", "direita": "Justification.RIGHT"}
    for c in ficha["camadas"]:
        nome = js(c["nome"])
        if c["tipo"] == "logo":
            L.append(f"l = colocar({js(c['_caminho'])}, {nome}); if (l) {{ encaixar(l, {c['x']}, {c['y']}, {c['largura']}); }}")
        elif c["tipo"] == "imagem":
            fn = "cobrir" if c.get("ajuste", "cobrir") == "cobrir" else "encaixar"
            args = f"{c['x']}, {c['y']}, {c['largura']}, {c['altura']}" if fn == "cobrir" else f"{c['x']}, {c['y']}, {c['largura']}"
            L.append(f"l = colocar({js(c['_caminho'])}, {nome}); if (l) {{ {fn}(l, {args}); }}")
        elif c["tipo"] == "forma":
            L.append(f"forma({nome}, {c['x']}, {c['y']}, {c['largura']}, {c['altura']}, {js(c['cor'])}, {round(float(c.get('opacidade', 1)) * 100)});")
        else:
            altura = c.get("altura") or (alt.get(c["nome"], {}).get("altura") or round(c["tamanho"] * c.get("entrelinha", 1.15) * 4)) + round(c["tamanho"] * 0.4)
            conteudo = js(str(c["texto"]).replace("\n", "\r"))
            fonte = js(c.get("fonte_postscript") or c["fonte"])
            L.append(f"texto({nome}, {conteudo}, {fonte}, {c['tamanho']}, {c.get('entrelinha', 1.15)}, {js(c['cor'])}, {c['x']}, {c['y']}, "
                     f"{c['largura']}, {altura}, {just.get(c.get('alinhamento', 'esquerda'), 'Justification.LEFT')}, "
                     f"{round(float(c.get('espacamento', 0)) * 1000)}, {'true' if c.get('caixa_alta') else 'false'});")
            if "opacidade" in c:
                L.append(f"doc.activeLayer.opacity = {round(float(c['opacidade']) * 100)};")
    L += [
        f"try {{ doc.saveAs(new File({js(destino_psd)}), new PhotoshopSaveOptions(), false); }} catch (e) {{ avisos.push('Não salvei o PSD: ' + e); }}",
        "alert(avisos.length ? 'Montagem concluída com avisos:\\n' + avisos.join('\\n') : 'Montagem concluída. Confira a logo e o texto em 100%.');",
    ]
    # ExtendScript lê mal UTF-8 sem BOM: todo caractere fora do ASCII vira escape \uXXXX
    texto_jsx = "\n".join(L) + "\n"
    return "".join(ch if ord(ch) < 128 else "\\u%04X" % ord(ch) for ch in texto_jsx)


def main():
    ap = argparse.ArgumentParser(description="Monta uma arte em camadas a partir de uma ficha de montagem")
    ap.add_argument("ficha", help="arquivo JSON da ficha de montagem")
    ap.add_argument("--saida", help="pasta de saída (padrão: a pasta da ficha)")
    ap.add_argument("--escala", type=float, default=1.0, help="multiplicador de pixels do PNG (2 = dobro, para peça que será ampliada)")
    ap.add_argument("--jsx", action="store_true", help="gera também o script que remonta a arte em camadas no Photoshop")
    ap.add_argument("--so-html", action="store_true", help="gera só o HTML, sem abrir o Chrome")
    a = ap.parse_args()

    caminho = pathlib.Path(a.ficha).resolve()
    ficha = ler_ficha(caminho)
    w, h = ficha["formato"]["largura"], ficha["formato"]["altura"]
    saida = pathlib.Path(a.saida).resolve() if a.saida else caminho.parent
    saida.mkdir(parents=True, exist_ok=True)
    nome = re.sub(r"[^A-Za-z0-9_-]+", "-", str(ficha.get("peca") or caminho.stem)).strip("-") or "arte"
    arq_html = saida / f"{nome}.html"
    arq_html.write_text(montar_html(ficha), encoding="utf-8")
    print(f"HTML: {arq_html}")

    medidas, avisos = None, []
    if not a.so_html:
        chrome = achar_chrome()
        if not chrome:
            erro("não achei o Chrome nem o Chromium. Instale o Google Chrome ou aponte CHROME_BIN para o executável.")
        medidas = medir(chrome, arq_html, w, h)
        arq_png = saida / f"{nome}.png"
        with tempfile.TemporaryDirectory() as tmp:
            r = rodar_chrome(chrome, [f"--window-size={w},{h}", f"--force-device-scale-factor={a.escala}",
                                      f"--user-data-dir={tmp}", f"--screenshot={arq_png}", arq_html.as_uri()])
        if not arq_png.is_file():
            erro(f"o Chrome não gerou o PNG: {r.stderr[-400:]}")
        print(f"PNG:  {arq_png}")
        try:
            from PIL import Image
            with Image.open(arq_png) as im:
                esperado = (round(w * a.escala), round(h * a.escala))
                if im.size != esperado:
                    avisos.append(f"o PNG saiu com {im.size[0]} x {im.size[1]} px; o esperado era {esperado[0]} x {esperado[1]}")
                print(f"Tamanho: {im.size[0]} x {im.size[1]} px")
        except ImportError:
            print("Tamanho: não conferido (Pillow não instalado)")

    if medidas is None and not a.so_html:
        avisos.append("não consegui medir as camadas; confira a arte olhando o PNG")
    for m in medidas or []:
        if m["tipo"] in ("imagem", "logo") and not m.get("carregou"):
            avisos.append(f"{m['nome']}: a imagem não carregou")
        if m["tipo"] == "logo" and m.get("natural") and m["largura"] * a.escala > m["natural"]:
            avisos.append(f"{m['nome']}: a logo tem {m['natural']} px de largura e será mostrada com {round(m['largura'] * a.escala)} px. "
                          "Vai perder nitidez: peça o arquivo maior ou o SVG")
        if m["tipo"] == "texto" and m.get("cortado"):
            avisos.append(f"{m['nome']}: o texto não cabe na caixa e está cortado")
        if m["tipo"] == "texto" and m.get("fonte_ok") is False:
            avisos.append(f"{m['nome']}: a fonte pedida não carregou; o texto saiu com fonte substituta")
        if m.get("fora") and m["tipo"] in ("texto", "logo"):
            avisos.append(f"{m['nome']}: passa da borda da peça")
        elif m.get("fora_segura"):
            avisos.append(f"{m['nome']}: está fora da área segura")
    for c in ficha["camadas"]:
        if c["tipo"] == "texto" and not c.get("_fonte"):
            avisos.append(f"{c['nome']}: sem arquivo_fonte; o texto usa a fonte {c['fonte']} só se ela estiver instalada neste computador")

    if a.jsx:
        arq_jsx = saida / f"{nome}.jsx"
        arq_jsx.write_text(montar_jsx(ficha, medidas, saida / f"{nome}.psd"), encoding="utf-8")
        print(f"JSX:  {arq_jsx}  (Photoshop: Arquivo > Scripts > Procurar...)")
        for c in ficha["camadas"]:
            if c["tipo"] == "texto" and not c.get("fonte_postscript"):
                avisos.append(f"{c['nome']}: sem fonte_postscript; o Photoshop precisa do nome PostScript da fonte (ex.: Archivo-Bold)")

    print(f"Camadas: {len(ficha['camadas'])} (" + ", ".join(c["nome"] for c in ficha["camadas"]) + ")")
    for av in avisos:
        print(f"AVISO  {av}")
    if not avisos:
        print("Nada a corrigir na conferência mecânica. Falta olhar o PNG.")


if __name__ == "__main__":
    main()
