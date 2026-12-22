# Guia para agentes e contribuidores

Este ficheiro explica como alterar o Humanizador PT sem partir o pacote nem a skill.

## O que está no repositório

O Humanizador PT é uma skill escrita em Markdown, com um verificador em Python sem dependências. Não há passo de compilação. A skill vive em `skills/humanizador-pt/` e é essa pasta, inteira, que se instala.

Mantém a skill portável: as instruções não podem depender de um agente em particular. Claude Code, Codex ou Cursor aparecem como exemplos, nunca como requisito.

## Ficheiros principais

- `skills/humanizador-pt/SKILL.md`: as instruções que o agente lê em cada uso. É a fonte de verdade do comportamento.
- `skills/humanizador-pt/referencias/padroes-ia.md`: o catálogo de padrões, numerados a partir de 1 e agrupados por secções.
- `skills/humanizador-pt/referencias/variedade-pt-pt.md`: regras de variedade europeia e de tratamento.
- `skills/humanizador-pt/referencias/registos/`: um ficheiro por género de texto.
- `skills/humanizador-pt/referencias/areas/`: um ficheiro de terminologia por área profissional.
- `skills/humanizador-pt/referencias/fontes.md`: fontes em APA 7. Dados em falta assinalam-se entre parênteses retos, nunca se inventam.
- `skills/humanizador-pt/scripts/verificar.py`: verificador de candidatos.
- `.claude-plugin/plugin.json` e `marketplace.json`: plugin e marketplace do Claude Code. O plugin descobre a skill na pasta `skills/`.
- `ferramentas/validar.py`: verifica nomes, versões, descrições, numeração dos padrões e ficheiros referidos.
- `ferramentas/empacotar.sh`: gera `dist/humanizador-pt.zip` (e `.skill`) para carregar no Claude.
- `testes/test_verificar.py`: testes do verificador. `testes/casos.md`: casos de comportamento para testar a skill à mão.

## Regras para alterações

- **Padrões.** Numerados a partir de 1, sem falhas. Um tique novo só ganha número quando nenhum padrão existente o cobre; de preferência, junta-o a um existente. Se acrescentares, retirares ou renumerares um padrão, atualiza a tabela e o título "Os N padrões" do README, as referências "padrão N" no verificador e no SKILL.md, e a tabela resumo do SKILL.md se for o caso.
- **Verificador.** Cada padrão novo no verificador leva pelo menos um caso em `DEVE_ASSINALAR` nos testes. Cada falso positivo corrigido leva um caso em `LIMPOS`.
- **Áreas.** Cada ficheiro abre-se sozinho, por isso tem de se bastar. Leva os decalques, os termos e a secção "Onde confirmar", com ligações. O número entre parênteses retos ([1]) só se põe num termo que viste mesmo nessa fonte; sem número, o termo é uso corrente por confirmar. O limite é de 450 palavras: entram os erros frequentes, não um glossário completo. Uma área nova tem de entrar na tabela do SKILL.md.
- **Versão.** A mesma em três sítios: `metadata.version` no SKILL.md, o primeiro título do CHANGELOG.md e `version` no `plugin.json`. Segue versionamento semântico: correções são PATCH, regras ou padrões novos são MINOR, mudanças que alteram o que a skill devolve por defeito são MAJOR.
- **Descrição.** Os manifestos usam a primeira frase da descrição do SKILL.md.
- **Comprimento.** O SKILL.md é lido inteiro em cada uso. O validador limita-o a 3200 palavras; o pormenor vai para `referencias/`, em ficheiros pequenos que se abrem um a um. Um ficheiro novo só serve se o SKILL.md disser quando o ler.
- **Histórico.** Qualquer mudança de comportamento ou correção não óbvia leva uma nota curta no CHANGELOG.md.

## Antes de publicar

```bash
python3 ferramentas/validar.py
python3 testes/test_verificar.py
npx skills add . --list
claude plugin validate .
```

Para lançar uma versão: atualiza a versão nos três sítios, faz commit, cria a tag `vX.Y.Z` e envia-a (`git push origin vX.Y.Z`). O workflow de lançamento cria a release no GitHub com o `humanizador-pt.zip` anexado, que é o ficheiro para onde aponta o link de instalação do README.

## Estilo de escrita

Tudo neste repositório (instruções, documentação, mensagens do validador) está em português europeu e segue as regras da própria skill: frases diretas, voz ativa, sem travessões a fazer de pausa, títulos só com a primeira palavra em maiúscula, termos técnicos em inglês apenas quando é essa a forma corrente entre profissionais em Portugal.
