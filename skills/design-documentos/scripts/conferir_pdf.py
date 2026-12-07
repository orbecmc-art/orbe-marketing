#!/usr/bin/env python3
"""Confere um PDF antes da entrega e gera as prévias em PNG para a revisão visual.

Uso:
  python3 conferir_pdf.py documento.pdf
  python3 conferir_pdf.py documento.pdf --previas pasta/ --dpi 70
  python3 conferir_pdf.py carrossel.pdf --tamanho 1080x1350

O que confere:
  - número de páginas e tamanho de cada uma (avisa se houver tamanhos diferentes)
  - fontes: todas embutidas? alguma fonte de sistema entrou no lugar da escolhida?
  - páginas em branco ou quase em branco
  - última página com pouco conteúdo (página "viúva")
  - texto de exemplo esquecido (lorem ipsum, Cliente Exemplo, Marca Modelo, __FONTES__, [FALTA, [SUPOSIÇÃO)
  - tamanho do arquivo

Gera um PNG por página em --previas (padrão: <nome>-previas/). Olhe TODAS as
prévias antes de entregar: o script acha erro mecânico, e não acha feiura.

Precisa do poppler (pdfinfo, pdffonts, pdftotext, pdftoppm). Sai com código 1 se
houver erro, 0 se houver só avisos ou nada.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

FONTES_DE_SISTEMA = ("Arial", "Helvetica", "Times", "DejaVu", "Liberation", "Noto", "Courier", "Verdana", "Roboto")
ESQUECIDOS = ("lorem ipsum", "cliente exemplo", "marca modelo", "__fontes__", "[falta", "[suposição", "dados de exemplo", "frase de exemplo", "xxxx")


def rodar(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def main():
    ap = argparse.ArgumentParser(description="Conferência de PDF")
    ap.add_argument("pdf")
    ap.add_argument("--previas", help="pasta das prévias em PNG")
    ap.add_argument("--dpi", type=int, default=60, help="resolução das prévias")
    ap.add_argument("--tamanho", help="tamanho esperado em pixels CSS, ex.: 1080x1350")
    ap.add_argument("--sem-previas", action="store_true")
    a = ap.parse_args()

    pdf = pathlib.Path(a.pdf).resolve()
    if not pdf.is_file():
        sys.exit(f"Arquivo não encontrado: {pdf}")
    for ferramenta in ("pdfinfo", "pdffonts", "pdftotext", "pdftoppm"):
        if not shutil.which(ferramenta):
            sys.exit(f"{ferramenta} não encontrado. Instale o poppler.")

    erros, avisos = [], []

    info = rodar(["pdfinfo", "-l", "9999", str(pdf)])
    m = re.search(r"Pages:\s+(\d+)", info)
    paginas = int(m.group(1)) if m else 0
    if paginas == 0:
        sys.exit("Não foi possível ler o PDF.")
    tamanhos = re.findall(r"Page\s+\d+ size:\s+([\d.]+) x ([\d.]+) pts", info)
    distintos = sorted({(round(float(w)), round(float(h))) for w, h in tamanhos})
    print(f"Páginas: {paginas}")
    for w, h in distintos:
        print(f"Tamanho: {w} x {h} pt  ({w / 72 * 25.4:.0f} x {h / 72 * 25.4:.0f} mm, {w / 0.75:.0f} x {h / 0.75:.0f} px)")
    if len(distintos) > 1:
        avisos.append("Há páginas de tamanhos diferentes.")
    if a.tamanho:
        try:
            lw, lh = (int(v) for v in a.tamanho.lower().split("x"))
        except ValueError:
            sys.exit("--tamanho deve ser LARGURAxALTURA, ex.: 1080x1350")
        for w, h in distintos:
            if abs(w / 0.75 - lw) > 2 or abs(h / 0.75 - lh) > 2:
                erros.append(f"Tamanho {w / 0.75:.0f} x {h / 0.75:.0f} px difere do esperado {lw} x {lh} px.")

    fontes = rodar(["pdffonts", str(pdf)]).splitlines()[2:]
    nomes = []
    for linha in fontes:
        partes = linha.split()
        if len(partes) < 6:
            continue
        nome = partes[0].split("+")[-1]
        embutida = partes[-5] if len(partes) >= 5 else "?"
        nomes.append(nome)
        if embutida != "yes":
            erros.append(f"Fonte não embutida: {nome}")
        if any(nome.startswith(s) for s in FONTES_DE_SISTEMA):
            avisos.append(f"Fonte de sistema no PDF: {nome}. A fonte escolhida pode não ter carregado ou não ter o caractere.")
    print("Fontes: " + (", ".join(sorted(set(nomes))) or "nenhuma (PDF só de imagem?)"))

    quase_vazia = []
    contagens = []
    achados = set()
    for n in range(1, paginas + 1):
        texto = rodar(["pdftotext", "-f", str(n), "-l", str(n), "-layout", str(pdf), "-"])
        limpo = texto.strip()
        contagens.append(len(limpo))
        baixo = limpo.lower()
        for termo in ESQUECIDOS:
            if termo in baixo:
                achados.add((termo, n))
    for termo, n in sorted(achados, key=lambda x: (x[1], x[0])):
        erros.append(f"Texto de exemplo ou marcação esquecida na página {n}: “{termo}”")

    if not a.sem_previas:
        pasta = pathlib.Path(a.previas).resolve() if a.previas else pdf.with_name(pdf.stem + "-previas")
        pasta.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pdftoppm", "-png", "-r", str(a.dpi), str(pdf), str(pasta / "p")], check=True)
        pngs = sorted(pasta.glob("p-*.png"))
        try:
            # checagem de página em branco pela variação de cor, sem depender de biblioteca
            for i, png in enumerate(pngs, start=1):
                dados = png.read_bytes()
                # PNG muito pequeno para o tamanho da página indica página lisa
                if len(dados) < 2500 and contagens[i - 1] < 5:
                    quase_vazia.append(i)
        except OSError:
            pass
        print(f"Prévias: {pasta} ({len(pngs)} arquivos). Abra todas antes de entregar.")
    for n in quase_vazia:
        erros.append(f"Página {n} está em branco.")
    if paginas > 2 and contagens[-1] and contagens[-1] < 120 and max(contagens) > 600:
        avisos.append(f"A última página tem pouco texto ({contagens[-1]} caracteres). Veja se é fecho intencional ou sobra de quebra.")
    for n, c in enumerate(contagens[:-1], start=1):
        if 0 < c < 60 and n > 1 and max(contagens) > 600:
            avisos.append(f"Página {n} tem muito pouco texto ({c} caracteres). Confira se não é sobra de quebra de página.")

    kb = pdf.stat().st_size / 1024
    print(f"Arquivo: {kb:.0f} KB")
    if kb > 15 * 1024:
        avisos.append("Arquivo acima de 15 MB. Comprima as imagens antes de enviar por WhatsApp ou e-mail.")

    print()
    for e in erros:
        print(f"ERRO   {e}")
    for w in avisos:
        print(f"AVISO  {w}")
    if not erros and not avisos:
        print("Nada a corrigir na conferência mecânica. Falta a revisão visual das prévias.")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
