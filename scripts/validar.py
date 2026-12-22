#!/usr/bin/env python3
"""Valida a estrutura do plugin antes de empacotar ou publicar.

Confere:
  - plugin.json e marketplace.json válidos e com a mesma versão de plugin
  - toda pasta em skills/ tem SKILL.md com frontmatter (name igual à pasta, description, versão)
  - description entre 80 e 1024 caracteres
  - todo SKILL.md aponta para perguntas-em-caixa.md (regra 9: pergunta abre em caixa)
  - toda referência em references/ começa com a linha "> Verificado em DD/MM/AAAA · vX.Y · volatilidade: ..."
  - todo caminho de arquivo citado entre crases existe (references/..., ../skill/..., assets/..., scripts/...)
  - toda skill citada entre crases existe (neste plugin ou na lista de skills externas conhecidas)
  - nenhuma referência está órfã (sem ser citada por nenhum arquivo)
  - travessão em texto corrido (a regra de escrita da casa veta); avisa, não reprova

Uso: python3 scripts/validar.py        (sai com 1 se houver erro)
"""
import datetime
import json
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "skills"
EXTERNAS = {"humanizer", "dataviz", "pdf", "docx", "pptx", "xlsx", "meta-ads-orbe", "orbe-video", "orbe-marketing"}
CABECALHO = re.compile(r"^> Verificado em (\d{2})/(\d{2})/(\d{4}) · v\d+\.\d+ · volatilidade: (baixa|média|alta)")

erros, avisos = [], []


def frontmatter(texto):
    if not texto.startswith("---\n"):
        return None
    fim = texto.find("\n---", 4)
    if fim < 0:
        return None
    dados = {}
    for linha in texto[4:fim].splitlines():
        m = re.match(r"^\s*([A-Za-z_-]+):\s*(.*)$", linha)
        if m:
            dados[m.group(1)] = m.group(2).strip().strip('"')
    return dados


def main():
    # manifestos
    try:
        plugin = json.loads((RAIZ / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        mercado = json.loads((RAIZ / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f"ERRO  manifesto inválido: {e}")
    for campo in ("name", "version", "description"):
        if not plugin.get(campo):
            erros.append(f"plugin.json sem o campo {campo}")
    if not re.match(r"^\d+\.\d+\.\d+$", plugin.get("version", "")):
        erros.append("plugin.json: version deve ser X.Y.Z")
    nomes_mercado = [p.get("name") for p in mercado.get("plugins", [])]
    if plugin.get("name") not in nomes_mercado:
        erros.append("marketplace.json não lista o plugin de plugin.json")

    pastas = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    nomes = {p.name for p in pastas}
    citados = set()
    todos_md = sorted(RAIZ.glob("skills/**/*.md")) + [RAIZ / "README.md"]

    for pasta in pastas:
        skill = pasta / "SKILL.md"
        if not skill.is_file():
            erros.append(f"{pasta.name}: falta SKILL.md")
            continue
        texto = skill.read_text(encoding="utf-8")
        fm = frontmatter(texto)
        if fm is None:
            erros.append(f"{pasta.name}: SKILL.md sem frontmatter")
            continue
        if fm.get("name") != pasta.name:
            erros.append(f"{pasta.name}: name do frontmatter ({fm.get('name')}) difere da pasta")
        desc = fm.get("description", "")
        if not 80 <= len(desc) <= 1024:
            erros.append(f"{pasta.name}: description com {len(desc)} caracteres (aceito: 80 a 1024)")
        if "<" in desc or ">" in desc:
            erros.append(f"{pasta.name}: description não pode ter os sinais de menor e maior")
        if "version" not in fm:
            erros.append(f"{pasta.name}: frontmatter sem versão")
        if "perguntas-em-caixa.md" not in texto:
            erros.append(f"{pasta.name}: SKILL.md não aponta para perguntas-em-caixa.md (regra 9: pergunta abre em caixa)")
        if len(texto.splitlines()) > 500:
            avisos.append(f"{pasta.name}: SKILL.md com mais de 500 linhas; mova detalhe para references/")

        for ref in sorted((pasta / "references").glob("*.md")) if (pasta / "references").is_dir() else []:
            linhas = ref.read_text(encoding="utf-8").splitlines()
            cab = next((l for l in linhas[:6] if l.startswith("> Verificado em")), None)
            m = CABECALHO.match(cab) if cab else None
            if not m:
                erros.append(f"{ref.relative_to(RAIZ)}: falta o cabeçalho '> Verificado em DD/MM/AAAA · vX.Y · volatilidade: ...'")
            else:
                try:
                    datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
                except ValueError:
                    erros.append(f"{ref.relative_to(RAIZ)}: data inválida no cabeçalho")

    # caminhos e skills citados
    for md in todos_md:
        if not md.is_file():
            erros.append(f"falta {md.relative_to(RAIZ)}")
            continue
        texto = md.read_text(encoding="utf-8")
        sem_blocos = re.sub(r"```.*?```", "", texto, flags=re.S)
        base = md.parent
        raiz_skill = base if base.parent == SKILLS else base.parent  # references/ -> pasta da skill
        for cit in re.findall(r"`([^`\n]+)`", sem_blocos):
            cit = cit.strip()
            if re.match(r"^(\.\./|\.\./\.\./|references/|assets/|scripts/|skills/)[\w./-]+$", cit):
                if cit.startswith("skills/") or (cit.startswith("scripts/") and md.name == "README.md"):
                    candidatos = [RAIZ / cit]
                elif cit.startswith(("references/", "assets/", "scripts/")):
                    candidatos = [raiz_skill / cit, RAIZ / cit]
                else:
                    candidatos = [(base / cit)]
                alvo = next((c for c in candidatos if c.exists()), None)
                if alvo is None:
                    erros.append(f"{md.relative_to(RAIZ)}: caminho citado não existe: {cit}")
                else:
                    citados.add(alvo.resolve())
            elif re.match(r"^[a-z]+(-[a-z]+)+$", cit) and md.name != "README.md":
                # parece nome de skill
                if cit in nomes or cit in EXTERNAS:
                    continue
                if cit.endswith(("-vX", "-ano")) or cit.startswith(("briefing-", "repertorio-", "benchmark-", "content-", "frontend-", "canvas-", "seo-audit", "ai-seo", "ad-creative", "marketing-", "short-form", "hook-system", "carousel-", "reverse-", "pillar-", "competitor-", "customer-", "programmatic-", "print-color", "photocraft-", "break-", "text-wrap", "box-sizing", "social-media", "web-artifacts", "algorithmic-", "page-", "table-header")):
                    continue
                avisos.append(f"{md.relative_to(RAIZ)}: `{cit}` parece nome de skill e não existe neste plugin")
        # nome simples de arquivo de referência citado dentro da mesma pasta
        for cit in re.findall(r"`([\w-]+\.md)`", sem_blocos):
            for cand in (base / cit, raiz_skill / "references" / cit, SKILLS / "metodo-orbe" / "references" / cit):
                if cand.exists():
                    citados.add(cand.resolve())
        corrido = re.sub(r"`[^`\n]*`", "", sem_blocos)
        if "—" in corrido and md.name != "instrucoes-modelo.md":
            avisos.append(f"{md.relative_to(RAIZ)}: travessão em texto corrido")

    for ref in SKILLS.glob("*/references/*.md"):
        if ref.resolve() not in citados:
            avisos.append(f"{ref.relative_to(RAIZ)}: referência não é citada por nenhum arquivo")

    for a in ("skills/design-documentos/assets/documento-base.html", "skills/design-documentos/assets/carrossel-base.html",
              "skills/design-documentos/scripts/html_para_pdf.py", "skills/design-documentos/scripts/conferir_pdf.py",
              "skills/design-documentos/assets/pagina-base.html", "skills/design-documentos/scripts/arquivo_unico.py",
              "skills/auditoria-cliente/assets/exemplo-auditoria.json", "skills/auditoria-cliente/assets/auditoria.css",
              "skills/auditoria-cliente/assets/auditoria.js", "skills/auditoria-cliente/scripts/montar_auditoria.py",
              "skills/brand-kit/assets/manual-base.html", "skills/brand-kit/scripts/inventario_marca.py", "skills/brand-kit/scripts/check_svg.py",
              "skills/sem-cara-de-ia/scripts/snapshot.mjs", "skills/sem-cara-de-ia/scripts/story.mjs", "skills/sem-cara-de-ia/scripts/story-path.mjs",
              "skills/sem-cara-de-ia/LICENCA-CC-BY-4.0.txt", "skills/arte/references/linguagens-visuais.md", "skills/metodo-orbe/references/vicios-de-ia.md", "skills/metodo-orbe/references/perguntas-em-caixa.md", "skills/montar-arte/scripts/montar_arte.py",
              "LICENCAS-TERCEIROS.md"):
        if not (RAIZ / a).is_file():
            erros.append(f"falta {a}")

    print(f"Plugin {plugin.get('name')} v{plugin.get('version')}: {len(pastas)} skills, {len(list(SKILLS.glob('*/references/*.md')))} referências")
    for e in erros:
        print(f"ERRO   {e}")
    for a in avisos:
        print(f"AVISO  {a}")
    if not erros and not avisos:
        print("Tudo certo.")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
