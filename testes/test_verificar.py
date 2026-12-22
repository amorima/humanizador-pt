#!/usr/bin/env python3
"""Testes do verificador. Uso: python3 testes/test_verificar.py"""

import importlib.util
import subprocess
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
    ("Esta semana vou desenhar os novos ecrãs da aplicação.", "desenhar os novos ecrãs"),
    ("A equipa redesenhou a interface.", "redesenhou a interface"),
    ("Um sistema desenhado para hospitais.", "desenhado para"),
    ("Funciona bem. O melhor de tudo: aprende sozinho.", "o melhor de tudo:"),
    ("O pormenor que faz a diferença: há um segundo revisor.", "o pormenor que faz a diferença:"),
    ("## Estratégias De Comunicação Digital", "estratégias de comunicação digital"),
]

# Textos que não podem gerar nenhum candidato
LIMPOS = [
    "Ver pp. 12–18 da edição de 2020.",
    "Os dados cobrem o período 2020–2024.",
    "Diz-me se recebeste o ficheiro. Envio-to amanhã.",
    "O guarda-chuva ficou na pós-graduação.",
    "Usa `git commit -m \"não é apenas um teste\"` para guardar.",
    "Ela desenhou um gato no caderno e o ícone à mão.",
    "O design dos ecrãs ficou pronto ontem.",
    "Faltam três coisas: pão, leite e ovos.",
    "O melhor aluno da turma disse: até amanhã.",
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

# (original, novo, aviso esperado; None quando não pode haver avisos)
COMPARAR = [
    ("Disse «pensa nisso — já». Foram 12.", "Foram 12. Disse «pensa nisso — já».", None),
    ("Disse «pensa nisso — já».", "Disse «pensa nisso já».", "alterada"),
    ("É o “design de produtos” (Silva, 2002).", "É o design de produtos (Silva, 2002).", "sem aspas"),
    ("É o “design de produtos”.", 'É o "design de produtos".', None),
    ("São 2 mil milhões (2 000 000 000 €).", "São 2 mil milhões.", "2000000000"),
    ("Desistiram alguns.", "Desistiram 3.", "não estavam"),
    ("palavra " * 200, "palavra " * 100, "mais curto"),
]
for original, novo, esperado in COMPARAR:
    avisos = verificar.comparar(original, novo)
    if (esperado is None and avisos) or (esperado and not any(esperado in a for a in avisos)):
        print(f"FALHOU (comparar, esperado {esperado!r}): {avisos}")
        falhas += 1

# Linha de comandos: os acentos têm de sobreviver ao stdin, também no Windows
saida = subprocess.run(
    [sys.executable, spec.origin], input="O usuário abriu.\nO usuário saiu.\n".encode("utf-8"),
    capture_output=True, check=False,
).stdout.decode("utf-8", errors="replace")
if saida.count("usuário") != 2 or saida.count("Léxico ou grafia") != 1:
    print(f"FALHOU (stdin em UTF-8, uma sugestão por regra): {saida}")
    falhas += 1

total = len(DEVE_ASSINALAR) + len(LIMPOS) + len(COMPARAR) + 1
if falhas:
    print(f"{falhas} de {total} testes falharam.")
    sys.exit(1)
print(f"Verificador: {total} testes passaram.")
