#!/usr/bin/env python3
"""Testes do verificador. Uso: python3 testes/test_verificar.py"""

import importlib.util
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location(
    "verificar", RAIZ / "skills" / "humanizador-pt" / "scripts" / "verificar.py"
)
verificar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verificar)


def trechos(texto: str) -> list[str]:
    return [r["trecho"].lower() for r in verificar.analisar(texto)]


# (texto, fragmento que tem de aparecer num dos trechos assinalados)
DEVE_ASSINALAR = [
    ("Estou fazendo o relatório.", "estou fazendo"),
    ("Me diga quando puder.", "me diga"),
    ("O usuário abriu o arquivo de configuração.", "usuário"),
    ("Não é apenas uma ferramenta, é uma forma de pensar.", "não é apenas"),
    ("A empresa cresceu 20%, refletindo o seu compromisso.", "refletindo"),
    ("É importante notar que o prazo mudou.", "é importante notar que"),
    ("A parte que ninguém te conta é esta.", "a parte que ninguém te conta"),
    ("No geral, correu bem.", "no geral"),
    ("Excelente pergunta! O prazo é sexta.", "excelente pergunta"),
    ("Espero que este email o encontre bem.", "espero que este email o encontre bem"),
    ("A política — anunciada ontem — entra hoje em vigor.", "—"),
    ("Procedeu-se à realização de uma análise.", "procedeu-se à realização"),
    ("## Estratégias De Comunicação Digital", "estratégias de comunicação digital"),
]

# Textos que não podem gerar nenhum candidato
LIMPOS = [
    "Ver pp. 12–18 da edição de 2020.",
    "Os dados cobrem o período 2020–2024.",
    "Diz-me se recebeste o ficheiro. Envio-to amanhã.",
    "O guarda-chuva ficou na pós-graduação.",
    "Usa `git commit -m \"não é apenas um teste\"` para guardar.",
    "Estamos a preparar a candidatura para 11 de dezembro.",
]

falhas = 0
for texto, esperado in DEVE_ASSINALAR:
    if not any(esperado in t for t in trechos(texto)):
        print(f"FALHOU (devia assinalar {esperado!r}): {texto}")
        falhas += 1
for texto in LIMPOS:
    encontrados = trechos(texto)
    if encontrados:
        print(f"FALHOU (falso positivo {encontrados}): {texto}")
        falhas += 1

total = len(DEVE_ASSINALAR) + len(LIMPOS)
if falhas:
    print(f"{falhas} de {total} testes falharam.")
    sys.exit(1)
print(f"Verificador: {total} testes passaram.")
