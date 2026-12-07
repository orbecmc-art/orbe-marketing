#!/usr/bin/env python3
"""Converte um HTML em PDF (e, se pedido, em PNGs por página) com o Chrome em modo headless.

Uso:
  python3 html_para_pdf.py documento.html                    # gera documento.pdf
  python3 html_para_pdf.py documento.html -o saida.pdf
  python3 html_para_pdf.py carrossel.html --png              # gera também carrossel-01.png, -02.png...
  python3 html_para_pdf.py carrossel.html --png --escala 2   # PNG com o dobro de pixels

O tamanho da página vem do CSS (@page { size: ... }). Para peça de rede social,
use @page { size: 1080px 1350px; margin: 0 } e --png: cada página vira uma imagem
de 1080 x 1350 (ou o dobro com --escala 2).

No HTML, o texto __FONTES__ é trocado pelo caminho da pasta de fontes do plugin
(assets/fontes), ou pela pasta passada em --fontes.

Não precisa de biblioteca Python. Precisa do Google Chrome ou do Chromium.
Os PNGs precisam do pdftoppm (poppler).
"""
import argparse
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

CANDIDATOS = [
    os.environ.get("CHROME_BIN", ""),
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]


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


def main():
    ap = argparse.ArgumentParser(description="HTML para PDF com Chrome headless")
    ap.add_argument("html", help="arquivo HTML de entrada")
    ap.add_argument("-o", "--saida", help="PDF de saída (padrão: mesmo nome do HTML)")
    ap.add_argument("--fontes", help="pasta de fontes que substitui __FONTES__")
    ap.add_argument("--png", action="store_true", help="gera também um PNG por página")
    ap.add_argument("--escala", type=float, default=1.0, help="multiplicador de pixels dos PNGs (1 = 96 dpi)")
    ap.add_argument("--espera", type=int, default=4000, help="tempo virtual em ms para fontes e imagens carregarem")
    a = ap.parse_args()

    origem = pathlib.Path(a.html).resolve()
    if not origem.is_file():
        sys.exit(f"Arquivo não encontrado: {origem}")
    saida = pathlib.Path(a.saida).resolve() if a.saida else origem.with_suffix(".pdf")
    fontes = pathlib.Path(a.fontes).resolve() if a.fontes else (pathlib.Path(__file__).resolve().parent.parent / "assets" / "fontes")

    chrome = achar_chrome()
    if not chrome:
        sys.exit("Chrome ou Chromium não encontrado. Instale um deles ou defina CHROME_BIN com o caminho do executável.")

    texto = origem.read_text(encoding="utf-8")
    temporario = None
    alvo = origem
    if "__FONTES__" in texto:
        if not fontes.is_dir():
            sys.exit(f"Pasta de fontes não encontrada: {fontes}")
        texto = texto.replace("__FONTES__", fontes.as_uri())
        # o temporário fica ao lado do original para as imagens relativas continuarem valendo
        temporario = origem.with_name(f".{origem.stem}.render.html")
        temporario.write_text(texto, encoding="utf-8")
        alvo = temporario

    perfil = tempfile.mkdtemp(prefix="orbe-chrome-")
    cmd = [
        chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
        "--no-pdf-header-footer", "--allow-file-access-from-files",
        f"--user-data-dir={perfil}", f"--virtual-time-budget={a.espera}",
        f"--print-to-pdf={saida}", alvo.as_uri(),
    ]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    except subprocess.TimeoutExpired:
        sys.exit("O Chrome demorou mais de 180 s e foi interrompido.")
    finally:
        if temporario and temporario.exists():
            temporario.unlink()
        shutil.rmtree(perfil, ignore_errors=True)

    if not saida.is_file() or saida.stat().st_size == 0:
        sys.stderr.write(r.stderr[-2000:])
        sys.exit("O PDF não foi gerado.")
    print(f"PDF: {saida} ({saida.stat().st_size // 1024} KB)")

    if a.png:
        pdftoppm = shutil.which("pdftoppm")
        if not pdftoppm:
            sys.exit("pdftoppm não encontrado (instale o poppler). O PDF foi gerado; os PNGs não.")
        prefixo = saida.with_suffix("")
        # tamanho exato em pixels: primeiro o que o CSS declara em @page (em px),
        # depois o tamanho da página do PDF. O Chrome arredonda a página para cima,
        # e 1080 x 1350 viraria 1080 x 1351 sem isso.
        cmd_png = [pdftoppm, "-png"]
        css = re.search(r"@page\s*\{[^}]*?size:\s*([\d.]+)px\s+([\d.]+)px", texto)
        info = subprocess.run(["pdfinfo", str(saida)], capture_output=True, text=True).stdout if shutil.which("pdfinfo") else ""
        pts = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", info)
        if css:
            largura, altura = (int(round(float(v) * a.escala)) for v in css.groups())
            cmd_png += ["-scale-to-x", str(largura), "-scale-to-y", str(altura)]
        elif pts:
            largura, altura = (int(float(v) / 0.75 * a.escala) for v in pts.groups())
            cmd_png += ["-scale-to-x", str(largura), "-scale-to-y", str(altura)]
        else:
            cmd_png += ["-r", str(int(round(96 * a.escala)))]
        subprocess.run(cmd_png + [str(saida), str(prefixo)], check=True)
        pngs = sorted(saida.parent.glob(f"{prefixo.name}-*.png"))
        for p in pngs:
            print(f"PNG: {p}")


if __name__ == "__main__":
    main()
