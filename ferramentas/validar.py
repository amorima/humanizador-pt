#!/usr/bin/env python3
"""Valida o pacote do Humanizador PT sem dependências externas.

Verifica que o nome, a versão e a descrição coincidem em todos os ficheiros,
que os padrões do catálogo estão numerados sem falhas, que as referências a
ficheiros no SKILL.md existem, que cada área e registo está indicado no SKILL.md e
que o SKILL.md e as áreas não passam do limite de palavras.

Uso: python3 ferramentas/validar.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NOME = "humanizador-pt"
SKILL_DIR = RAIZ / "skills" / NOME
LIMITE_PALAVRAS = 3200
LIMITE_PALAVRAS_AREA = 450

erros: list[str] = []


def ler(caminho: Path) -> str:
    try:
        return caminho.read_text(encoding="utf-8")
    except OSError as erro:
        sys.exit(f"Não foi possível ler {caminho.relative_to(RAIZ)}: {erro}")


def json_de(caminho: Path) -> dict:
    try:
        return json.loads(ler(caminho))
    except json.JSONDecodeError as erro:
        sys.exit(f"JSON inválido em {caminho.relative_to(RAIZ)}: {erro}")


skill = ler(SKILL_DIR / "SKILL.md")
catalogo = ler(SKILL_DIR / "referencias" / "padroes-ia.md")
changelog = ler(RAIZ / "CHANGELOG.md")
readme = ler(RAIZ / "README.md")
plugin = json_de(RAIZ / ".claude-plugin" / "plugin.json")
mercado = json_de(RAIZ / ".claude-plugin" / "marketplace.json")

# Cabeçalho YAML
cab = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
if not cab:
    sys.exit("O SKILL.md tem de começar com um cabeçalho YAML.")
yaml = cab.group(1)

nome = re.search(r"(?m)^name:\s*(\S+)\s*$", yaml)
if not nome or nome.group(1) != NOME:
    erros.append(f"O campo name do SKILL.md tem de ser {NOME}.")
if plugin.get("name") != NOME:
    erros.append(f"O plugin.json tem de se chamar {NOME}.")
if mercado.get("name") != NOME or [p.get("name") for p in mercado.get("plugins", [])] != [NOME]:
    erros.append(f"O marketplace.json tem de ter o nome {NOME} e um único plugin {NOME}.")

desc = re.search(r"(?m)^description:\s*(.+)$", yaml)
if not desc:
    erros.append("Falta a descrição no SKILL.md.")
else:
    descricao = desc.group(1).strip()
    if len(descricao) > 1024:
        erros.append("A descrição do SKILL.md passa de 1024 caracteres.")
    primeira = descricao.split(". ")[0].rstrip(".") + "."
    manifestos = {plugin.get("description", "")} | {
        p.get("description", "") for p in mercado.get("plugins", [])
    }
    if manifestos != {primeira}:
        erros.append(
            "Os manifestos têm de usar a primeira frase da descrição do SKILL.md: "
            f"{primeira!r} vs {sorted(manifestos)}"
        )

# Versão
v_skill = re.search(r'(?m)^\s+version:\s*["\']?(\d+\.\d+\.\d+)["\']?\s*$', yaml)
v_changelog = re.search(r"(?m)^## (\d+\.\d+\.\d+)", changelog)
versoes = {
    v_skill.group(1) if v_skill else "?",
    v_changelog.group(1) if v_changelog else "?",
    str(plugin.get("version", "?")),
}
if len(versoes) != 1 or "?" in versoes:
    erros.append(f"Usa a mesma versão no SKILL.md, CHANGELOG.md e plugin.json: {sorted(versoes)}")

# Padrões numerados sem falhas e sem repetições
numeros = [int(n) for n in re.findall(r"(?m)^### (\d+)\. ", catalogo)]
if numeros != list(range(1, len(numeros) + 1)):
    erros.append(f"Numera os padrões de padroes-ia.md a partir de 1, sem falhas nem repetições: {numeros}")
total = len(numeros)
for ficheiro, texto in (("SKILL.md", skill), ("README.md", readme)):
    for n in re.findall(r"padrão (\d+)", texto):
        if not 1 <= int(n) <= total:
            erros.append(f"{ficheiro} refere o padrão {n}, que não existe (há {total}).")
if f"{total} padrões" not in readme:
    erros.append(f"O README tem de dizer quantos padrões há ({total} padrões).")

# Ficheiros referidos no SKILL.md
for ref in sorted(set(re.findall(r"`((?:referencias|scripts)/[\w./-]+\.\w+)`", skill))):
    if not (SKILL_DIR / ref).is_file():
        erros.append(f"O SKILL.md refere {ref}, que não existe.")

# Áreas e registos: o agente só abre o que o SKILL.md lhe indica
for pasta in ("areas", "registos"):
    for caminho in sorted((SKILL_DIR / "referencias" / pasta).glob("*.md")):
        ref = f"referencias/{pasta}/{caminho.name}"
        if f"`{caminho.name}`" not in skill or f"`referencias/{pasta}/`" not in skill:
            erros.append(f"O SKILL.md não indica {ref}, por isso nenhum agente o vai ler.")
        if pasta == "areas":
            texto_area = ler(caminho)
            n = len(texto_area.split())
            if n > LIMITE_PALAVRAS_AREA:
                erros.append(f"{ref} tem {n} palavras; o limite é {LIMITE_PALAVRAS_AREA}.")
            corpo, _, fontes_area = texto_area.partition("## Onde confirmar")
            if "https://" not in fontes_area:
                erros.append(f"{ref} precisa de uma secção 'Onde confirmar' com ligações.")
            numeradas = set(re.findall(r"(?m)^(\d+)\. ", fontes_area))
            for marca in sorted(set(re.findall(r"\[(\d+)\]", corpo)) - numeradas):
                erros.append(f"{ref} cita a fonte [{marca}], que não está em 'Onde confirmar'.")

indicados = set(re.findall(r"`([a-z]+\.md)`", skill))
existentes = {c.name for pasta in ("areas", "registos") for c in (SKILL_DIR / "referencias" / pasta).glob("*.md")}
for nome_ficheiro in sorted(indicados - existentes):
    erros.append(f"O SKILL.md indica {nome_ficheiro}, que não existe em areas/ nem em registos/.")

# Nome antigo
for caminho in [*SKILL_DIR.rglob("*.md"), *SKILL_DIR.rglob("*.py")]:
    if "humanizar-pt" in ler(caminho):
        erros.append(f"{caminho.relative_to(RAIZ)} ainda usa o nome antigo humanizar-pt.")

# Comprimento: o SKILL.md é lido inteiro em cada uso
palavras = len(skill.split())
if palavras > LIMITE_PALAVRAS:
    erros.append(f"O SKILL.md tem {palavras} palavras; o limite é {LIMITE_PALAVRAS}.")

if erros:
    print("Problemas no pacote:")
    for e in erros:
        print(f"  - {e}")
    sys.exit(1)

print(f"Pacote {NOME} v{versoes.pop()} válido: {total} padrões, SKILL.md com {palavras} palavras.")
