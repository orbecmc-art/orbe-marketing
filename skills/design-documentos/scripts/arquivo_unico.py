#!/usr/bin/env python3
"""Junta uma página HTML e tudo o que ela usa em um arquivo só, para abrir sem internet.

Uso:
  python3 arquivo_unico.py pagina.html
  python3 arquivo_unico.py pagina.html -o relatorio-cliente-2026-12.html

Leva para dentro do arquivo: fontes e imagens de CSS (url(...)), imagens (<img src>),
folhas de estilo (<link rel="stylesheet">) e scripts (<script src>). __FONTES__ vira a
pasta assets/fontes desta skill. Só lê arquivo local: endereço de internet é listado no
fim, porque a página dependeria de conexão. Não usa biblioteca externa.
"""
import argparse
import base64
import mimetypes
import pathlib
import re
import sys
import urllib.parse

FONTES = pathlib.Path(__file__).resolve().parent.parent / "assets" / "fontes"
TIPOS = {".ttf": "font/ttf", ".otf": "font/otf", ".woff": "font/woff", ".woff2": "font/woff2", ".webp": "image/webp"}
URL_CSS = re.compile(r"url\(\s*(['\"]?)([^'\")]+)\1\s*\)")
faltando, externos = [], []


def achar(ref, pasta):
    """Caminho local do arquivo citado, ou None quando não é para embutir."""
    if ref.startswith(("data:", "#", "about:", "blob:")):
        return None
    if re.match(r"(https?:)?//", ref):
        externos.append(ref)
        return None
    caminho = urllib.parse.unquote(re.split(r"[?#]", ref.removeprefix("file://"))[0])
    arquivo = pathlib.Path(caminho)
    arquivo = arquivo if arquivo.is_absolute() else pasta / arquivo
    if not arquivo.is_file():
        faltando.append(ref)
        return None
    return arquivo


def dados(arquivo):
    tipo = TIPOS.get(arquivo.suffix.lower()) or mimetypes.guess_type(arquivo.name)[0] or "application/octet-stream"
    return f"data:{tipo};base64,{base64.b64encode(arquivo.read_bytes()).decode()}"


def css(texto, pasta):
    def troca(m):
        arquivo = achar(m.group(2).strip(), pasta)
        return f'url("{dados(arquivo)}")' if arquivo else m.group(0)
    return URL_CSS.sub(troca, texto)


def juntar(html, pasta):
    html = html.replace("__FONTES__", str(FONTES))

    def estilo(m):
        if not re.search(r"rel=['\"]?stylesheet", m.group(0), re.I):
            return m.group(0)
        ref = re.search(r"href=['\"]([^'\"]+)", m.group(0), re.I)
        arquivo = achar(ref.group(1), pasta) if ref else None
        return f"<style>\n{css(arquivo.read_text(encoding='utf-8'), arquivo.parent)}\n</style>" if arquivo else m.group(0)

    def script(m):
        arquivo = achar(m.group(1), pasta)
        # "</script" dentro do código fecharia a etiqueta antes da hora
        return "<script>\n" + arquivo.read_text(encoding="utf-8").replace("</script", "<\\/script") + "\n</script>" if arquivo else m.group(0)

    def imagem(m):
        arquivo = achar(m.group(2), pasta)
        return m.group(1) + dados(arquivo) + m.group(3) if arquivo else m.group(0)

    html = re.sub(r"(<style[^>]*>)(.*?)(</style>)", lambda m: m.group(1) + css(m.group(2), pasta) + m.group(3), html, flags=re.S | re.I)
    html = re.sub(r"(<[^>]+\sstyle=\")([^\"]*url\([^\"]*)(\")", lambda m: m.group(1) + css(m.group(2), pasta).replace('"', "'") + m.group(3), html, flags=re.I)
    html = re.sub(r"<link\b[^>]*>", estilo, html, flags=re.I)
    html = re.sub(r"<script\b[^>]*\bsrc=['\"]([^'\"]+)['\"][^>]*>\s*</script>", script, html, flags=re.I)
    return re.sub(r"(<img\b[^>]*?\bsrc=['\"])([^'\"]+)(['\"])", imagem, html, flags=re.I)


def main():
    ap = argparse.ArgumentParser(description="Página HTML em um arquivo só")
    ap.add_argument("html")
    ap.add_argument("-o", "--saida", help="padrão: <nome>-unico.html")
    a = ap.parse_args()
    origem = pathlib.Path(a.html).resolve()
    if not origem.is_file():
        print(f"ERRO: não encontrado: {a.html}", file=sys.stderr)
        return 1
    saida = pathlib.Path(a.saida) if a.saida else origem.with_name(origem.stem + "-unico.html")
    if saida.resolve() == origem:
        print("ERRO: a saída não pode ser o próprio original, que é o arquivo editável.", file=sys.stderr)
        return 1
    texto = juntar(origem.read_text(encoding="utf-8"), origem.parent)
    if faltando:
        for ref in dict.fromkeys(faltando):
            print(f"ERRO: arquivo citado não encontrado: {ref}", file=sys.stderr)
        return 1
    saida.write_text(texto, encoding="utf-8")
    print(f"HTML: {saida} ({saida.stat().st_size // 1024} KB)")
    for ref in dict.fromkeys(externos):
        print(f"AVISO: depende de internet: {ref}")
    if saida.stat().st_size > 15 * 1024 * 1024:
        print("AVISO: passou de 15 MB. Reduza as imagens antes de enviar.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
