# Humanizador PT

Uma skill para agentes de IA que revê e reescreve texto em português europeu para que soe escrito por uma pessoa de Portugal, sem mudar o que diz.

Trata três camadas de problemas que costumam aparecer juntas no texto gerado por modelos de linguagem: os tiques de escrita automática ("não é apenas X, é Y", "desempenha um papel crucial", remates de efeito), as marcas de português do Brasil ("estou fazendo", "usuário", "me diga") e os decalques do inglês ("espero que este email o encontre bem", "endereçar um problema", títulos Com Maiúsculas Em Tudo).

```bash
npx skills add amorima/humanizador-pt
```

[Claude Code](#claude-code) · [Claude (web e desktop)](#claude-web-e-desktop) · [Outros agentes](#outros-agentes) · [Atualizar](#atualizar)

## O que muda

| Original | Depois do Humanizador PT |
|---|---|
| Num mundo cada vez mais digital, a criação do novo site, em março, marca um momento decisivo na história da empresa, refletindo uma visão de futuro. | A empresa criou um site novo em março. |
| Você está fazendo um ótimo trabalho no gerenciamento da equipe. Me avise se precisar de algo. | Estás a fazer um ótimo trabalho a gerir a equipa. Avisa-me se precisares de alguma coisa. |
| A empresa reduziu o consumo de água em 20% entre 2023 e 2025, reforçando o seu compromisso com a sustentabilidade e contribuindo para um futuro mais verde. | A empresa reduziu o consumo de água em 20% entre 2023 e 2025. |
| Procedeu-se à realização de uma análise dos dados com vista à identificação de tendências. | Analisámos os dados para identificar tendências. |
| Excelente pergunta! A biblioteca passa a abrir aos domingos. Espero que ajude! | A biblioteca passa a abrir aos domingos. |

Os factos da segunda coluna estão todos na primeira. A skill não inventa dados: se o texto é genérico e não há um pormenor verdadeiro para pôr no lugar, simplifica ou pergunta.

E às vezes o original já está bem.

> Ainda bem que mudámos de casa. Continuo a ter saudades do estúpido radiador.

## O que faz

A skill decide primeiro o registo (comum, académico, profissional, institucional, técnico, jornalístico ou marketing), o tratamento do leitor (tu, sujeito nulo, o senhor, V. Ex.ª) e a ortografia (AO90 por defeito, ou a anterior se o texto a usar de forma consistente). Depois lê o texto inteiro, marca os problemas pelas três camadas, reescreve a partir da ideia de cada parágrafo, relê a própria reescrita à procura de tiques novos e compara o resultado com o original para garantir que nenhum facto, número, citação ou conclusão mudou.

Há regras que vencem tudo o resto: as citações diretas ficam tal e qual, os factos e as relações entre eles (classificações, empates, causa e correlação) mantêm-se, os pedidos e prazos continuam claros e a conclusão do autor fica com a força que tinha.

O texto académico segue a norma APA 7 e as convenções portuguesas (vírgula decimal, 1.º, meses em minúscula, aspas angulares ou curvas sem mistura). Quando há uma norma da instituição (guia da faculdade, livro de estilo da empresa), vence essa norma.

### Terminologia por área

Cada área profissional tem o seu vocabulário e os seus decalques do inglês. A skill traz um ficheiro para cada uma: design, software, inteligência artificial, saúde, humanidades e ciências sociais, direito, economia, educação e estatística. Cada ficheiro indica o que evitar, o que preferir, os termos que ficam em inglês e as fontes onde confirmar.

A skill identifica a área do texto e abre só esse ficheiro, uma vez por conversa. Se um termo não estiver lá e o agente tiver acesso à web, confirma esse termo numa fonte da área. Se não o conseguir confirmar, mantém o teu e avisa.

### As tuas definições não interferem

Enquanto a skill está a ser usada, as preferências de língua e estilo do `CLAUDE.md`, do `AGENTS.md`, das definições do Claude ou da memória não se aplicam ao texto. Para as usar, basta pedir: `Humaniza isto e segue também as regras de escrita do meu CLAUDE.md.` As outras instruções (segurança, permissões, processo de trabalho) continuam a valer.

## Como usar

| O que queres | O que pedir |
|---|---|
| Só a reescrita | `Humaniza isto:` seguido do texto |
| A reescrita e o que mudou | `Humaniza isto e mostra as alterações.` |
| Só um diagnóstico | `Revê isto à procura de tiques de IA. Não reescrevas.` |
| Editar um ficheiro | `Humaniza a prosa de docs/relatorio.md.` |

Nos clientes que aceitam atalhos, podes usar `/humanizador-pt`. Num ficheiro, a skill lê-o inteiro, altera só a prosa (código, dados, metadados, links e referências ficam), e diz quantas secções reviu.

### Na tua voz

Junta dois ou três parágrafos escritos por ti, do mesmo género do texto a rever. A amostra define o ritmo, a pontuação e o vocabulário; o texto a rever define o conteúdo.

```text
Humaniza isto na minha voz.

Amostra:
[cola algo que escreveste]

Texto:
[cola o texto a rever]
```

### Verificador automático

A skill traz um verificador em Python, sem dependências, que aponta candidatos a revisão. Não corrige nada: cada ocorrência é um candidato e a decisão é de quem revê.

```bash
python3 skills/humanizador-pt/scripts/verificar.py texto.md
cat texto.txt | python3 skills/humanizador-pt/scripts/verificar.py
python3 skills/humanizador-pt/scripts/verificar.py texto.md --json
```

Com `--comparar`, confronta o original com a reescrita e avisa se falta uma citação ou um número, se há números novos ou se o texto encolheu muito:

```bash
python3 skills/humanizador-pt/scripts/verificar.py --comparar original.md novo.md
```

## Instalação

### Claude Code

```text
/plugin marketplace add amorima/humanizador-pt
/plugin install humanizador-pt@humanizador-pt
```

Instalada como plugin, a skill fica disponível como `/humanizador-pt:humanizador-pt`. Se preferires o atalho curto `/humanizador-pt`, instala-a com o Skills CLI:

```bash
npx skills add amorima/humanizador-pt --global --agent claude-code
```

### Claude (web e desktop)

1. Descarrega o [`humanizador-pt.zip` da versão mais recente](https://github.com/amorima/humanizador-pt/releases/latest/download/humanizador-pt.zip).
2. No Claude, abre as definições, procura a secção das skills e carrega o ZIP.

Não uses o botão **Code → Download ZIP** do GitHub para isto: esse ficheiro traz o repositório inteiro e o Claude espera a pasta da skill no topo do arquivo.

Se já tinhas a versão antiga com o nome `humanizar-pt`, remove-a depois de carregares esta, para não ficarem as duas ativas.

### Outros agentes

O [Skills CLI](https://github.com/vercel-labs/skills) instala a skill no Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode e outros:

```bash
npx skills add amorima/humanizador-pt --global --agent codex
npx skills add amorima/humanizador-pt --global --agent cursor
npx skills add amorima/humanizador-pt --global --agent '*'
```

Sem `--global`, instala só no projeto atual. Com o GitHub CLI:

```bash
gh skill install amorima/humanizador-pt humanizador-pt
```

Em qualquer outro agente, copia a pasta [`skills/humanizador-pt`](skills/humanizador-pt) inteira para a pasta de skills do agente. Copiar só o `SKILL.md` não chega, porque a skill consulta os ficheiros em `referencias/`.

Sem terminal nem suporte a skills, podes abrir o [`SKILL.md`](skills/humanizador-pt/SKILL.md), copiá-lo para a conversa e colar o texto por baixo. Funciona, mas sem o catálogo completo de padrões.

## Atualizar

| Onde instalaste | Como atualizar |
|---|---|
| Claude Code (plugin) | `/plugin marketplace update humanizador-pt` e depois atualiza o plugin no menu `/plugin` |
| Skills CLI | `npx skills check` para ver se há novidades, `npx skills update humanizador-pt` para atualizar |
| GitHub CLI | Volta a correr `gh skill install amorima/humanizador-pt humanizador-pt` |
| Claude (web e desktop) | Descarrega o ZIP da [versão mais recente](https://github.com/amorima/humanizador-pt/releases/latest) e carrega-o de novo no lugar do anterior |
| Cópia manual | Substitui a pasta `humanizador-pt` pela nova |

As alterações de cada versão estão no [CHANGELOG.md](CHANGELOG.md).

## Os 29 padrões

O catálogo completo, com exemplos antes e depois, está em [`referencias/padroes-ia.md`](skills/humanizador-pt/referencias/padroes-ia.md). Os padrões **fortes** corrigem-se à primeira ocorrência; os *fracos* só quando aparecem com outros sinais.

| Grupo | Padrões |
|---|---|
| A. Encenar em vez de afirmar | 1 Oposição encenada · 2 Remates de efeito · 3 Frases de sabedoria · 4 Abertura de palco · 5 Discutir com ninguém |
| B. Ritmo por regra | 6 Tríades forçadas · 7 Pronome sujeito repetido · 8 Travessões como conector · 9 Ressalvas empilhadas · 10 Gerúndio de comentário · 11 Conectores em cadeia |
| C. Inflação e autoridade emprestada | 12 Vocabulário de IA · 13 Importância inflacionada · 14 Ligação vaga · 15 Linguagem publicitária · 16 Autoridade emprestada · 17 Fuga ao verbo simples · 18 Nominalização e verbos-suporte |
| D. Decalques do inglês | 19 Expressões decalcadas · 20 Falsos amigos · 21 Ordem e forma inglesas |
| E. Formatação por regra | 22 Negrito decorativo · 23 Títulos decorativos · 24 Aspas inconsistentes |
| F. Resíduos de conversa e de rascunho | 25 Resíduos de chatbot · 26 Limites de conhecimento e palpites · 27 Título repetido na primeira frase · 28 O texto a falar de si próprio |
| G. Leitor errado | 29 Reexplicar o que o leitor já sabe |

Além dos padrões, a skill traz referências sobre a variedade europeia ([`variedade-pt-pt.md`](skills/humanizador-pt/referencias/variedade-pt-pt.md): gerúndio, colocação dos pronomes, sujeito nulo, tratamento, léxico, ortografia) e sobre cada registo ([`registos/`](skills/humanizador-pt/referencias/registos), um ficheiro por género: académico e APA 7, emails, texto institucional, técnico, jornalístico, marketing e ficção).

## Limites

Os modelos mais leves (testado com o Claude Haiku) funcionam bem em textos curtos e razoavelmente em textos médios, mas em ficheiros de mais de 1000 palavras encurtam o texto e estragam citações, apesar das instruções. Para esses, usa um modelo maior, ou dá o texto por partes. Confere sempre o resultado com `--comparar`.

O objetivo é texto melhor para quem o lê, não enganar detetores de IA. Um sinal de escrita automática é um indício, não uma prova, e a skill não afirma que um texto foi escrito por IA.

A skill pode acrescentar um pormenor concreto quando o conhece com certeza. Confirma os pormenores novos antes de publicar. Se precisares de uma revisão estrita, pede para usar só os factos que deste.

## Estrutura do repositório

```text
skills/humanizador-pt/        a skill (é isto que se instala)
  SKILL.md                    instruções principais
  referencias/                catálogo de padrões, variedade, fontes
  referencias/areas/          terminologia por área profissional
  referencias/registos/       regras por género de texto
  scripts/verificar.py        verificador de candidatos
.claude-plugin/               plugin e marketplace do Claude Code
ferramentas/validar.py        valida o pacote (nomes, versões, padrões, áreas)
ferramentas/empacotar.sh      gera dist/humanizador-pt.zip
testes/                       testes do verificador e casos de comportamento
```

## Contribuir

Sugestões de padrões novos e exemplos de reescritas que correram mal são bem-vindos nas [issues](https://github.com/amorima/humanizador-pt/issues). Para alterações ao código ou às regras, lê primeiro o [AGENTS.md](AGENTS.md) e corre:

```bash
python3 ferramentas/validar.py
python3 testes/test_verificar.py
```

## Créditos e fontes

O catálogo adapta ao português europeu o guia [*Signs of AI writing*](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) da Wikipédia e a skill [humanizer](https://github.com/blader/humanizer) de blader, e acrescenta padrões próprios do português (gerúndio de comentário, nominalização, decalques, marcas de pt-BR). As regras de variedade e registo apoiam-se no Acordo Ortográfico de 1990, no Ciberdúvidas da Língua Portuguesa, no Código de Redação Interinstitucional da UE, no Livro de Estilo da Lusa e em estudos de linguística sobre pt-PT e pt-BR. A lista completa está em [`fontes.md`](skills/humanizador-pt/referencias/fontes.md).

## Licença

[MIT](LICENSE), por António Amorim.
