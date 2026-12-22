#!/usr/bin/env python3
"""Verificador de padrões para a skill humanizador-pt.

Aponta candidatos a revisão num texto em português europeu: marcas de pt-BR,
tiques de escrita gerada, decalques do inglês e problemas de tipografia.
Não corrige nada. Cada ocorrência é um candidato; quem decide é o revisor.

Uso:
    python3 verificar.py ficheiro.txt
    cat texto.md | python3 verificar.py
    python3 verificar.py ficheiro.md --json
    python3 verificar.py --comparar original.md novo.md

Sem dependências externas. Ignora blocos de código delimitados por ``` e
código em linha entre acentos graves.
"""

import json
import re
import sys
import unicodedata
from collections import Counter

W = r"[\wÀ-ÿ]"  # carácter de palavra com acentos

# (categoria, força, regex, sugestão)
# força: "forte" corrige-se à primeira; "fraco" só com outros sinais
PADROES = [
    # ---------------- Variedade: pt-BR ----------------
    ("variedade", "forte",
     r"\b(estou|estás|está|estamos|estão|estava|estavas|estávamos|estavam|esteve|estive|estiveram|"
     r"fico|fica|ficou|ficam|ficaram|continua|continuam|continuou|ando|anda|andam|andava|"
     r"vou estar|vai estar|vamos estar|vão estar)\s+(?!(?:lindo|linda|quando|tremendo|estupendo|horrendo|brando|comando|bando)\b)" + W + r"+(ando|endo|indo)\b",
     "Perífrase com gerúndio (pt-BR). Em pt-PT: estar/ficar/continuar/andar + a + infinitivo."),
    ("variedade", "forte",
     r"(?:^|[.!?]\s+|\n\s*)(?-i:Me|Te|Lhe|Lhes)\s+" + W + r"+",
     "Pronome átono no início da frase (pt-BR). Em pt-PT: ênclise (Diz-me, Ligo-te)."),
    ("variedade", "forte",
     r"\b(ele|ela|eles|elas|você|vocês|isso|isto|a empresa|o projeto)\s+(se|me|te|lhe|lhes)\s+"
     r"(chama|chamam|tornou|torna|tornam|comprometeu|compromete|preocupa|preocupou|"
     r"encontra|encontram|refere|referem|baseia|baseiam|destaca|destacam|trata)\b",
     "Próclise sem elemento atrator (pt-BR). Em pt-PT: ênclise (Ele chama-se, A empresa comprometeu-se)."),
    ("variedade", "forte",
     r"\b(usuários?|usuárias?|arquivos? (?:de|em|pdf|zip|csv)|tela|telas|celular(?:es)?|equipe|equipes|"
     r"registro|registros|registrar|contato|contatos|contatar|planejar|planejamento|gerenciar|"
     r"gerenciamento|cadastro|cadastrar|ônibus|trem|café da manhã|banheiro|geladeira|xícara|"
     r"esporte|esportes|aplicativo|aplicativos|deletar|parabenizar|ensino médio|aluguel|"
     r"acadêmic\w*|econômic\w*|gênero|gênio|Antônio|fenômeno|polêmic\w*|tênis|bebê|"
     r"recepção|aspecto|aspectos|perspectiva|perspectivas|espectador|concepção|o fato de que|de fato)\b",
     "Léxico ou grafia de pt-BR. Ver referencias/variedade-pt-pt.md, secções 3 e 4."),
    ("variedade", "forte",
     r"\b(a gente|pra|pro|pros|pras|fico no aguardo|chegar em casa|chegou em casa|fui no|vou no|"
     r"tem muita gente|tem muitos|tem muitas|assistir o|assistiu o|presidenta|ademais|outrossim|"
     r"diante disso|vale ressaltar|cabe destacar|cabe ressaltar|visando a|visando o)\b",
     "Construção típica de pt-BR ou de texto gerado. Ver variedade-pt-pt.md, secções 1.5 e 6."),
    ("variedade", "fraco",
     r"\b(você|vocês)\b",
     "'Você' escrito: em pt-PT pode soar distante. Preferir sujeito nulo, tu ou o senhor/a senhora."),
    ("variedade", "fraco",
     r"\btenho que|tens que|tem que|temos que|têm que\b",
     "'Ter que': aceite, mas 'ter de' é preferível em pt-PT para obrigação."),

    # ---------------- Tiques de IA ----------------
    ("ia", "forte",
     r"\b(não (?:é|são|foi|se trata) (?:apenas|só|somente|simplesmente|meramente)|não só\b.{0,80}\bmas também|"
     r"mais do que (?:um|uma|apenas|simples)\b.{0,60}[,;]\s*(?:é|são)|longe de ser)",
     "Oposição encenada (padrão 1). Dizer a afirmação diretamente."),
    ("ia", "forte",
     r"\b(e isso faz toda a diferença|simples assim|pensa nisso|pense nisso|aqui está o segredo|"
     r"em suma|em resumo|em última análise|em jeito de conclusão|no fundo(?=,)|no geral(?=,)|"
     r"o futuro (?:é|afigura-se|parece) promissor|um passo na direção certa)\b",
     "Remate ou conclusão de efeito (padrões 2 e 13)."),
    ("ia", "forte",
     r"\b(a verdadeira questão|o que realmente importa|na sua essência|a chave está em|"
     r"é a (?:linguagem|moeda) d[aoe])\b",
     "Frase de sabedoria (padrão 3). Trocar pelo conteúdo concreto."),
    ("ia", "forte",
     r"\b(vamos mergulhar|vamos explorar|neste (?:artigo|texto|post|guia),? (?:vamos|iremos|exploramos)|"
     r"eis o que precisa de saber|é importante (?:notar|salientar|referir|sublinhar|destacar|ressaltar|mencionar) que|"
     r"importa (?:referir|salientar|sublinhar|destacar) que|convém (?:destacar|salientar|referir) que|"
     r"vale a pena (?:mencionar|referir|destacar) que|sejamos honestos|a verdade é que|"
     r"a parte (?:difícil|mais difícil|que ninguém (?:te |lhe |vos )?(?:conta|diz)|que vale a pena partilhar)|"
     r"temos o prazer de anunciar|é com (?:enorme |grande )?(?:orgulho|prazer) que anunciamos)\b",
     "Abertura de palco (padrão 4). Começar pelo conteúdo."),
    ("ia", "forte",
     r"(?:^|[.!?]\s+)(?:e )?(?:[oa] (?:melhor|pior)(?: parte)?(?: de tudo| disto tudo)?|"
     r"o segredo|o truque|[oa] (?:pormenor|detalhe|parte|coisa) que [^.:!?\n]{3,50}):(?=[ \t]+\S)",
     "Revelação com dois pontos (padrão 4). Juntar numa frase normal."),
    ("ia", "forte",
     r",\s*(destacando|sublinhando|evidenciando|refletindo|reflectindo|reforçando|contribuindo|"
     r"promovendo|garantindo|assegurando|consolidando|demonstrando|ressaltando|salientando|"
     r"simbolizando|potenciando|fomentando|impulsionando|enfatizando)\b",
     "Gerúndio de comentário (padrão 10). Cortar ou tornar afirmação verificável."),
    ("ia", "forte",
     r"\b(desempenh\w+ um papel (?:crucial|fundamental|essencial|central|determinante|chave|importante|vital)|"
     r"num mundo cada vez mais|no cenário atual|nos dias de hoje|na era digital|"
     r"marco (?:importante|decisivo|histórico)|momento (?:crucial|decisivo)|marca indelével|"
     r"legado duradouro|abre caminho para|num contexto de constante mudança)\b",
     "Importância inflacionada (padrão 13)."),
    ("ia", "fraco",
     r"\b(crucial|robust[oa]s?|abrangente|holístic[oa]s?|disruptiv[oa]s?|transformador(?:a|es)?|"
     r"revolucionári[oa]s?|poderos[oa]s?|sinergias?|panorama|paradigma|ecossistema|jornada|"
     r"mergulh\w+|navegar|desbloque\w+|potenci(?:ar|a|am|ou)|potencializ\w+|alavanc\w+|"
     r"foment\w+|impulsion\w+|catalis\w+|primordial|intrínsec[oa]|multifacetad[oa]|"
     r"meticulos[oa]|vibrante|incontornável|pilar(?:es)?|tapeçaria|verdadeiramente|"
     r"profundamente|significativamente)\b",
     "Vocabulário típico de IA (padrão 12). Atenção se houver vários no mesmo parágrafo."),
    ("ia", "forte",
     r"\b(situad[oa] no coração d|deslumbrante|de cortar a respiração|imperdível|"
     r"compromisso com a excelência|experiência única|soluções à medida)\b",
     "Linguagem publicitária (padrão 15)."),
    ("ia", "forte",
     r"\b(especialistas (?:afirmam|defendem|referem|apontam)|estudos (?:indicam|mostram|revelam|demonstram)|"
     r"segundo diversos autores|é amplamente reconhecido|vários observadores)\b",
     "Autoridade sem nome (padrão 16). Nomear a fonte ou cortar."),
    ("ia", "forte",
     r"\b(funciona como|serve como|atua como|apresenta-se como|assume-se como|afirma-se como|"
     r"dispõe de)\b",
     "Fuga ao verbo simples (padrão 17). Usar é, são, tem."),
    ("ia", "fraco", r"\b(conta com|contam com|possui|possuem|constitui|constituem)\b",
     "Possível fuga ao verbo simples (padrão 17). Verificar se 'tem' ou 'é' serve."),
    ("ia", "forte",
     r"\b(proced[\w-]+ à (?:realização|análise|implementação|verificação|elaboração)|"
     r"levar a cabo|efetu\w+ (?:a|o) (?:análise|levantamento|verificação)|"
     r"fazer a implementação|realizar a verificação|com vista à|tendo em vista a)\b",
     "Nominalização com verbo-suporte (padrão 18). Devolver o verbo."),
    ("ia", "forte",
     r"\b(claro!|com certeza!|excelente pergunta|ótima pergunta|tem toda a razão|espero que (?:isto|isso) (?:ajude|tenha ajudado)|"
     r"se quiser,? posso|quer que eu|diga-me se precisar|aqui está (?:o|a|um|uma)|segue abaixo)\b",
     "Resíduo de chatbot (padrão 25). Retirar."),
    ("ia", "forte",
     r"\b(até à data do meu|com base na informação disponível|não está amplamente documentad|"
     r"embora não existam dados detalhados)\b",
     "Limite de conhecimento ou palpite (padrão 26)."),
    ("ia", "fraco",
     r"(?:^|\n)\s*(além disso|adicionalmente|por outro lado|neste sentido|nesse sentido|desta forma|"
     r"deste modo|por fim|por último, mas não menos importante)\s*,",
     "Conector a abrir parágrafo (padrão 11). Verificar se é sistemático."),

    # ---------------- Decalques do inglês ----------------
    ("decalque", "forte",
     r"\b(espero que este (?:e-?mail|email) o encontre bem|não hesite em contactar|"
     r"no final do dia|isto dito|dito isto|isto é sobre|endereçar (?:o|a|os|as|este|esta) (?:problema|questão|desafio)|"
     r"aplicar para|impact(?:ar|ou|a|am)\b|performance|agregar valor|entregar valor|"
     r"orgulhos[oa] de anunciar|mais e mais|em ordem a)\b",
     "Decalque do inglês (padrão 19)."),
    ("decalque", "fraco",
     r"\b(eventualmente|atualmente,|realiz(?:ei|ou|ámos|aram) que|suport(?:ar|a|ou) (?:a equipa|o cliente|o projeto)|"
     r"facilidades|compreensiv[oa]|excitante)\b",
     "Possível falso amigo (padrão 20). Confirmar o sentido."),
    ("decalque", "forte",
     r"\b" + W + r"+,\s+" + W + r"+,\s+e\s+" + W + r"+",
     "Vírgula antes do último 'e' numa enumeração (vírgula de Oxford). Não se usa em português."),

    ("decalque", "forte",
     r"\b(?:re)?desenh(?:ar|o|as|a|amos|ámos|am|ei|ou|aram|ando|ad[oa]s?)\s+(?:(?:de|d?[oa]s?|uns|umas|uma?|nov[oa]s?|"
     r"vári[oa]s|tod[oa]s|nossos?|nossas?|seus?|suas?)\s+){0,3}"
     r"(?:ecrãs?|interfaces?|experiências?|wireframes?|protótipos?|aplicaç(?:ão|ões)|apps?|sites?|websites?|"
     r"funcionalidades?|APIs?|software)\b",
     "'Desenhar' por *design* (padrão 19). Conceber, criar, fazer, ou 'o design de'. Fica se for desenho a sério."),
    ("decalque", "fraco",
     r"\bdesenhad[oa]s? (?:para|a pensar)\b",
     "Possível decalque de *designed for* (padrão 19). Concebido, pensado ou feito para."),

    # ---------------- Tipografia ----------------
    ("tipografia", "forte", r"—|(?<!\d)–|–(?!\d)",
     "Travessão. Retirar, salvo diálogo de ficção, citação ou amostra do autor. Intervalos numéricos (2020–2024, pp. 12–18) ficam."),
    ("tipografia", "forte", r"(?<=\S)[ \t]-{1,2}[ \t]",
     "Hífen solto a fazer de pausa. Substituir por vírgula, dois pontos ou parênteses."),
    ("tipografia", "forte", r"\*\*[^*\n]{1,40}:\*\*|\*\*[^*\n]{1,40}\*\*:",
     "Rótulo a negrito com dois pontos (padrão 22)."),
    ("tipografia", "fraco", r"\b\d+º\b|\b\d+ª\b|\bn[º°]\b",
     "Ordinal sem ponto. Em pt-PT: 1.º, 2.ª, n.º."),
    ("tipografia", "fraco",
     r"\b(?:\d{1,2} de|em|desde|até|de) (?-i:Janeiro|Fevereiro|Março|Abril|Maio|Junho|Julho|Agosto|Setembro|Outubro|Novembro|Dezembro)\b",
     "Mês com maiúscula. Pelo AO90, meses em minúscula (texto pré-AO90 consistente: manter)."),
]

EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF→←⇒]"
)

TITLE_CASE_STOP = {"de", "da", "do", "das", "dos", "e", "em", "a", "o", "as", "os", "para",
                   "com", "por", "na", "no", "nas", "nos", "um", "uma", "à", "às", "ao", "aos"}


def limpar_codigo(texto: str) -> str:
    """Substitui código por espaços para preservar números de linha."""
    def apagar(m):
        return re.sub(r"[^\n]", " ", m.group(0))
    texto = re.sub(r"```.*?```", apagar, texto, flags=re.S)
    texto = re.sub(r"`[^`\n]+`", apagar, texto)
    return texto


def linha_de(texto: str, pos: int) -> int:
    return texto.count("\n", 0, pos) + 1


def titulos_title_case(texto: str):
    for n, linha in enumerate(texto.splitlines(), 1):
        m = re.match(r"\s*#{1,6}\s+(.+)", linha)
        if not m:
            continue
        palavras = [p for p in re.findall(W + r"+", m.group(1)) if p.lower() not in TITLE_CASE_STOP]
        if len(palavras) >= 3 and sum(p[0].isupper() for p in palavras[1:]) >= len(palavras[1:]) * 0.75:
            yield n, m.group(1).strip()


def pronomes_repetidos(texto: str):
    frases = re.split(r"(?<=[.!?])\s+", texto)
    inicios = [re.match(r"\s*(" + W + r"+)", f) for f in frases]
    inicios = [m.group(1).lower() if m else "" for m in inicios]
    for i in range(len(inicios) - 2):
        a, b, c = inicios[i:i + 3]
        if a and a == b == c and a in {"ele", "ela", "eles", "elas", "você", "nós",
                                                   "a", "o", "este", "esta", "isto"}:
            yield a


def analisar(texto: str):
    texto_norm = unicodedata.normalize("NFC", texto)
    alvo = limpar_codigo(texto_norm)
    resultados = []
    for cat, forca, padrao, sugestao in PADROES:
        for m in re.finditer(padrao, alvo, flags=re.I | re.M):
            trecho = m.group(0).strip()
            resultados.append({
                "linha": linha_de(alvo, m.start()),
                "categoria": cat,
                "forca": forca,
                "trecho": trecho[:80],
                "sugestao": sugestao,
            })
    for m in EMOJI.finditer(alvo):
        resultados.append({"linha": linha_de(alvo, m.start()), "categoria": "tipografia",
                           "forca": "fraco", "trecho": m.group(0),
                           "sugestao": "Emoji ou seta decorativa (padrão 23). Retirar salvo pedido."})
    for n, titulo in titulos_title_case(alvo):
        resultados.append({"linha": n, "categoria": "tipografia", "forca": "forte",
                           "trecho": titulo[:80],
                           "sugestao": "Título em Title Case. Só a primeira palavra e nomes próprios com maiúscula."})
    for inicio in pronomes_repetidos(alvo):
        resultados.append({"linha": 0, "categoria": "ia", "forca": "forte",
                           "trecho": f"«{inicio}» a abrir três frases seguidas",
                           "sugestao": "Sujeito repetido (padrão 7). Juntar frases ou omitir o sujeito."})
    resultados.sort(key=lambda r: (r["linha"], r["categoria"]))
    return resultados


CITACAO = re.compile(r'«([^«»]{3,}?)»|“([^“”]{3,}?)”|"([^"\n]{3,}?)"')


def comparar(original: str, novo: str) -> list[str]:
    """Aponta o que a reescrita pode ter perdido: citações, números e texto."""
    original, novo = (unicodedata.normalize("NFC", t) for t in (original, novo))
    avisos = []
    citacoes_novas = {next(g for g in m.groups() if g) for m in CITACAO.finditer(novo)}
    for m in CITACAO.finditer(original):
        citacao = next(g for g in m.groups() if g)
        if citacao in citacoes_novas:  # o tipo de aspas não interessa
            continue
        if citacao in novo:
            avisos.append(f"Citação sem aspas: {m.group(0)[:90]}")
        else:
            avisos.append(f"Citação alterada ou em falta: {m.group(0)[:90]}")

    def numeros(t):
        # Espaços de milhares contam como parte do número: 2 000 000.
        return Counter(re.sub(r"\s", "", n) for n in re.findall(r"\d{1,3}(?:[ \u00a0\u202f]\d{3})+\b|\d+(?:[.,:]\d+)*", t))
    perdidos = numeros(original) - numeros(novo)
    if perdidos:
        avisos.append("Números em falta (ou escritos por extenso): " + ", ".join(perdidos))
    acrescentados = set(numeros(novo)) - set(numeros(original))
    if acrescentados:
        avisos.append("Números que não estavam no original: " + ", ".join(sorted(acrescentados)))

    antes, depois = len(original.split()), len(novo.split())
    if antes >= 100 and depois < antes * 0.75:
        avisos.append(f"Texto muito mais curto: {antes} para {depois} palavras. Confirmar que só saíram tiques, não ideias.")
    return avisos


def main():
    # No Windows, stdin e stdout não são UTF-8 por defeito e os acentos perdem-se.
    for fluxo in (sys.stdin, sys.stdout):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")

    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    como_json = "--json" in sys.argv
    if "--comparar" in sys.argv:
        if len(args) != 2:
            sys.exit("Uso: verificar.py --comparar original.md novo.md")
        textos = []
        for caminho in args:
            with open(caminho, encoding="utf-8") as f:
                textos.append(f.read())
        avisos = comparar(*textos)
        print("\n".join(avisos) if avisos else "Citações, números e extensão conferem. Falta confirmar o sentido.")
        return

    if args:
        with open(args[0], encoding="utf-8") as f:
            texto = f.read()
    else:
        texto = sys.stdin.read()

    res = analisar(texto)
    if como_json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return

    if not res:
        print("Nenhum candidato encontrado. Ainda assim, ler o texto: o verificador não apanha ritmo nem estrutura.")
        return

    contagem = Counter((r["categoria"], r["forca"]) for r in res)
    print("Resumo:")
    for (cat, forca), n in sorted(contagem.items()):
        print(f"  {cat:<11} {forca:<6} {n}")
    print()
    # Uma linha por regra: repetir a sugestão em cada ocorrência gasta contexto ao agente.
    grupos = {}
    for r in res:
        grupos.setdefault((r["forca"], r["categoria"], r["sugestao"]), []).append(r)
    for (forca, cat, sugestao), itens in sorted(grupos.items(), key=lambda g: (g[0][0] != "forte", g[1][0]["linha"])):
        print(f"[{forca}] {cat}: {sugestao}")
        print("    " + "; ".join(
            (f"l.{r['linha']} " if r["linha"] else "") + f"«{r['trecho']}»" for r in itens))
    print()
    print("Candidatos, não veredictos. Confirmar cada um no contexto antes de alterar.")


if __name__ == "__main__":
    main()
