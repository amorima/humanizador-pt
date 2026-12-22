# Catálogo de padrões de escrita automática em português

Adaptação ao português europeu do guia *Signs of AI writing* (WikiProject AI Cleanup, Wikipédia em inglês) e da skill *humanizer* de blader (versão 5), com padrões acrescentados a partir da observação de texto gerado em português: gerúndio de comentário, nominalização burocrática, decalques e falsos amigos do inglês.

**Força.** Os padrões marcados **forte** justificam edição à primeira ocorrência. Os marcados *fraco* só se corrigem quando aparecem com outros sinais no mesmo trecho, porque qualquer pessoa os usa de vez em quando.

**Lembrete.** Um sinal é indício, não prova. Não declares um texto "escrito por IA" com base nesta lista; limita-te a melhorá-lo. Qualquer destas escolhas pode ser deliberada, e as regras de proteção do SKILL.md (citações, factos, conclusão do autor) vencem sempre o catálogo.

**Exemplos.** Os factos do "Depois" vêm todos do "Antes". Faz o mesmo: se o texto não traz o pormenor e não o sabes com certeza, corta o tique e fica com o que resta.

---

## A. Encenar em vez de afirmar

### 1. Oposição encenada (forte)

**Procurar:** não é apenas X, é Y; não só X, mas também Y; mais do que X, é Y; X, e não Y; longe de ser X; isto não significa X. Significa Y.; remate negativo cortado ("..., sem complicações", "..., sem adivinhações").

**Problema:** a metade negativa nega algo que ninguém afirmou, para que a positiva pareça maior. Acrescenta peso sem acrescentar informação. Diz a afirmação diretamente. Mantém a oposição só quando corrige uma ideia que o leitor tem mesmo, ou quando as duas metades informam.

> Antes: O design não é apenas estética; é a forma como o produto comunica com o utilizador. Mais do que uma ferramenta, o Figma tornou-se um espaço de colaboração.
>
> Depois: O design determina como o produto comunica com o utilizador. O Figma é hoje também um espaço de colaboração.

> Antes (partida em duas frases): Isto não significa que todas as opções sejam iguais. Significa que nenhuma regra externa diz qual é a certa.
>
> Depois: As opções diferem, mas nenhuma regra externa diz qual é a certa.

### 2. Remates de efeito e conclusões que repetem (forte)

**Procurar:** parágrafo de uma frase que repete o anterior; "E isso faz toda a diferença."; "Simples assim."; "Pensa nisso."; "Aqui está o segredo."; frase depois de um exemplo a dizer o que ele mostrou ("Isto demonstra a importância de..."); fila de fragmentos ("Sem atalhos. Sem desculpas."); "Em suma", "Em resumo", "Em última análise", "No fundo" a abrir um parágrafo final que repete o que já foi dito; o mesmo remate no fim de várias secções; "No geral," ou "Em última análise," a fechar um parágrafo com um veredicto que o repete; o mesmo acontecimento esticado numa fila de frases mínimas com uma frase de efeito no fim ("A impressora encravou. Outra vez. E outra.").

**Problema:** o remate pede ao leitor que pare numa afirmação em vez de lhe dar outra. Corta-o, e não escrevas outra moral no lugar da que cortaste. Uma frase curta tem lugar quando traz um facto ou consequência que o leitor não deduziria. Se os fragmentos só contam repetições, devolve a contagem à ação ("A impressora encravou três vezes em dez minutos."). Mantém uma interrupção ou uma mudança de ideia deliberada, e o ritmo que o autor já tem. Uma conclusão académica legítima sintetiza, assume limites e abre caminho; não recapitula.

> Antes: A cache reduz trabalho repetido: a mesma consulta passa de 800 para 40 milissegundos. E isso faz toda a diferença.
>
> Depois: A cache reduz trabalho repetido: a mesma consulta passa de 800 para 40 milissegundos.

> Antes: Em suma, a sustentabilidade é um desafio, mas também uma oportunidade. O futuro é promissor.
>
> Depois: (cortar; terminar no último dado concreto ou nos passos que a empresa já tem definidos)

### 3. Frases de sabedoria (forte)

**Procurar:** a verdadeira questão é; no fundo; na sua essência; o que realmente importa; a chave está em; X é a linguagem de Y; X é a moeda de Y; X não é uma ferramenta, é um espelho.

**Problema:** uma ideia banal vestida de aforismo. Troca pelo conteúdo concreto.

> Antes: A confiança é a moeda da era digital. No fundo, o que realmente importa é a experiência.
>
> Depois: Num serviço digital, a confiança e a experiência são o que mais conta para o utilizador.

### 4. Abertura de palco (forte)

**Procurar:** vamos mergulhar em; vamos explorar; vamos analisar em detalhe; neste artigo vamos ver; eis o que precisa de saber; antes de mais; é importante notar/salientar/referir/sublinhar que; importa referir que; convém destacar que; vale a pena mencionar que; a verdade é que; sejamos honestos; a parte difícil é; o mais interessante é que; a parte que ninguém te conta; a parte que vale a pena partilhar; temos o prazer de anunciar.

**Problema:** anuncia o assunto em vez de o tratar. Corta o anúncio e começa pelo conteúdo. "É importante notar que X" passa a "X". Se a coisa é mesmo importante, o leitor percebe pelo que ela diz. Quando "a parte" aponta para algo que o texto nunca nomeia, nomeia-o. Mantém uma comparação real ("o passo mais lento"), uma parte literal de um todo e um aviso de que o leitor precisa.

> Antes: Neste artigo, vamos explorar como funciona a cache no Next.js. É importante notar que existem várias camadas: a memorização de pedidos, a cache de dados e a cache do router.
>
> Depois: O Next.js guarda dados em cache em várias camadas: memorização de pedidos, cache de dados e cache do router.

**Revelação com dois pontos:** "O melhor de tudo: ..."; "A melhor parte: ..."; "O pormenor que faz a diferença: ..."; "O segredo: ...". O rótulo cria suspense e os dois pontos entregam a resposta. Junta tudo numa frase normal. Ficam os dois pontos que abrem uma enumeração, uma citação ou uma explicação, e os rótulos de formulários e fichas.

> Antes: O pormenor que faz a diferença: um segundo revisor confirma cada fatura. O melhor de tudo: o sistema avisa o cliente.
>
> Depois: Um segundo revisor confirma cada fatura e o sistema avisa o cliente.

### 5. Discutir com ninguém (forte)

**Procurar:** não estou a dizer que; para que fique claro; não me interpretem mal; alguns poderão pensar que... mas; seria tentador; poder-se-ia argumentar que; à primeira vista pode parecer que.

**Problema:** o texto responde a uma objeção que não aparece em lado nenhum. Corta a defesa. Mantém objeções atribuídas a alguém concreto e opções que o leitor consideraria mesmo.

---

## B. Ritmo por regra

### 6. Tríades forçadas (forte em sequência, fraco isolado)

**Problema:** ideias em grupos de três porque três soa completo, mesmo quando o conteúdo tem duas partes, ou quatro. Pode ser numa frase ("inovação, criatividade e excelência"), em três exemplos paralelos ou em três factos seguidos de uma moral. Junta, desenvolve o melhor exemplo ou varia a estrutura. Três itens reais ficam.

> Antes: O evento contou com palestras inspiradoras, debates enriquecedores e momentos de networking. Os participantes saíram com conhecimento, motivação e novas ligações.
>
> Depois: O evento teve palestras, debates e tempo para os participantes se conhecerem.

### 7. Pronome sujeito repetido e inícios iguais (forte em pt-PT)

**Problema:** frases seguidas a abrir com o mesmo sujeito ("Ela...", "A empresa...", "Este projeto..."). Em português, língua de sujeito nulo, é ainda mais artificial do que em inglês. Junta frases, omite o sujeito ou começa pela ação. Ver `variedade-pt-pt.md`, secção 1.3.

> Antes: A plataforma permite criar relatórios. A plataforma também integra com o Excel. A plataforma tem uma API aberta.
>
> Depois: A plataforma cria relatórios, integra com o Excel e tem uma API aberta.

### 8. Travessões como conector universal (fraco isolado, forte em quantidade)

**Regra:** sem travessões (— –) nem hífen solto com espaços ( - ) na versão final, salvo amostra do autor que os use ou diálogo de ficção. Substitui por vírgula, ponto, dois pontos ou parênteses. Nunca mexas no hífen de ênclise, mesóclise ou palavras compostas.

**Problema:** o travessão dispensa o escritor de decidir como duas orações se relacionam, por isso os modelos usam-no em todo o lado.

**Fica:** dentro de citações diretas; em intervalos numéricos e notação estabelecida (20–25 °C, 2020–2024, pp. 12–18 nas referências APA, um resultado de 7–2); em código, comandos, caminhos e URL.

> Antes: A nova política — anunciada sem aviso — afeta milhares de trabalhadores.
>
> Depois: A nova política, anunciada sem aviso, afeta milhares de trabalhadores.

### 9. Ressalvas empilhadas (fraco)

**Procurar:** poderá eventualmente; pode, em certa medida, potencialmente; de alguma forma poderá; é possível que talvez.

**Problema:** cada afirmação parece incerta, normalmente para compensar um exagero anterior. Uma ressalva por afirmação, e só quando a fonte a justifica. Em texto académico, a cautela epistémica legítima ("os dados sugerem") fica.

> Antes: Esta medida poderá, eventualmente, vir a ter algum impacto potencial nos resultados.
>
> Depois: Esta medida pode afetar os resultados.

### 10. Gerúndio de comentário (forte)

**Procurar:** uma oração no gerúndio pendurada no fim da frase que interpreta o facto anterior: ..., destacando; ..., sublinhando; ..., evidenciando; ..., refletindo; ..., reforçando; ..., contribuindo para; ..., promovendo; ..., garantindo; ..., permitindo; ..., consolidando; ..., demonstrando.

**Problema:** é o equivalente português do *-ing* superficial do inglês, e talvez o tique mais comum em texto gerado em português. Cola-se uma leitura simbólica a um facto simples. Corta, ou transforma numa afirmação própria se for verificável.

> Antes: A empresa reduziu o consumo de água em 20% entre 2023 e 2025, reforçando o seu compromisso com a sustentabilidade e contribuindo para um futuro mais verde.
>
> Depois: A empresa reduziu o consumo de água em 20% entre 2023 e 2025.

### 11. Conectores em cadeia (forte quando sistemático)

**Procurar:** todos os parágrafos a abrir com conector: Além disso, / Adicionalmente, / Por outro lado, / Neste sentido, / Ademais, / Desta forma, / Por fim,; "Por último, mas não menos importante".

**Problema:** os conectores aparecem por hábito de redação escolar, não porque a lógica os peça. A Lusa, no seu livro de estilo, manda evitar *por outro lado*, *entretanto* e *com efeito* como muletas. Corta os que não mudam o sentido. Se a relação lógica é óbvia pela ordem das frases, não precisa de conector.

---

## C. Inflação e autoridade emprestada

### 12. Vocabulário de IA em português (forte em grupo)

**Procurar:** crucial; fundamental (em excesso); essencial; robusto (fora do sentido técnico); abrangente; holístico; inovador; disruptivo; transformador; revolucionário; poderoso; sinergia; panorama; paradigma; ecossistema (figurado); jornada (figurado); mergulhar; navegar (figurado); desbloquear; potenciar; potencializar; alavancar; fomentar; impulsionar; catalisar; otimizar (em excesso); destacar-se; evidenciar; salientar; sublinhar; ressaltar; primordial; intrínseco; multifacetado; meticuloso; minucioso; vibrante; rico (figurado); notável; incontornável; pilar; alicerce; tapeçaria; testemunho; verdadeiramente; profundamente; significativamente.

**Problema:** palavras que os modelos usam muito mais do que as pessoas, sobretudo em conjunto. Uma isolada num texto longo não é sinal. Três num parágrafo são. Troca pela palavra simples ou corta. "Desempenha um papel fundamental" passa quase sempre a um verbo concreto.

> Antes: O novo ERP desempenha um papel crucial na otimização dos processos, potenciando sinergias entre o comercial e a produção, que deixam de trocar encomendas em papel.
>
> Depois: Com o novo ERP, o comercial e a produção deixam de trocar encomendas em papel.

### 13. Importância inflacionada (forte)

**Procurar:** marco importante/decisivo/histórico; momento crucial; deixou uma marca indelével; legado duradouro; reflete uma tendência mais ampla; abre caminho para; num mundo cada vez mais (digital, globalizado, competitivo); no cenário atual; nos dias de hoje; na era digital; num contexto de constante mudança; o futuro afigura-se promissor; um passo na direção certa; apesar dos desafios, continua a afirmar-se; secções "Desafios e perspetivas futuras".

**Problema:** um pormenor comum é apresentado como viragem, prova de legado ou promessa de futuro. Fica com o facto, larga o significado. Termina no último facto concreto ou nos planos que a fonte realmente menciona.

Variante frequente: uma cena inventada para dramatizar um ganho genérico ("Sente-se a diferença numa terça à tarde, quando alguém está à espera do ficheiro."). Termina no resultado. Uma experiência concreta que o autor conta é outra coisa e fica.

> Antes: Exportar um ficheiro de 2 GB demorava 14 minutos. Agora demora 11. É o tipo de melhoria que muda a forma como as equipas pensam o trabalho.
>
> Depois: Exportar um ficheiro de 2 GB passou de 14 para 11 minutos.

> Antes: Num mundo cada vez mais digital, a criação do novo site, em março, marca um momento decisivo na história da empresa, refletindo uma visão de futuro.
>
> Depois: A empresa criou um site novo em março.

### 14. Ligação vaga (fraco)

**Procurar:** associado a; ligado a; relacionado com; em articulação com; no âmbito de (em cadeia).

**Problema:** diz que duas coisas estão ligadas sem dizer como. Nomeia a relação. Se não a souberes, deixa a formulação vaga em vez de inventar.

### 15. Linguagem publicitária (forte fora do marketing)

**Procurar:** situado no coração de; envolto em; deslumbrante; de cortar a respiração; imperdível; rico património; beleza natural; compromisso com a excelência; soluções à medida; experiência única; qualidade superior; de renome; referência no setor.

**Problema:** o texto parece um anúncio. Diz o que a coisa é. Em marketing legítimo, mesmo assim, prefere uma afirmação verificável a um adjetivo vazio.

> Antes: Situada no coração do Minho, na foz do Cávado, Esposende é uma cidade encantadora com paisagens deslumbrantes.
>
> Depois: Esposende é uma cidade do Minho, na foz do Cávado.

### 16. Autoridade emprestada (forte)

**Procurar:** especialistas afirmam; estudos indicam; segundo diversos autores; a literatura sugere (sem citação); é amplamente reconhecido que; vários observadores; tem sido destaque em vários meios de comunicação.

**Problema:** uma autoridade sem nome segura uma afirmação. Se souberes a fonte e o que disse, nomeia-a (em texto académico, com citação APA). Se não souberes, corta a afirmação ou assinala que falta a fonte. Nunca inventes a referência.

Distingue um crédito de um apelo ao prestígio. Numa biografia ou num currículo, "publicou no *Público* e no *Expresso*" é informação e fica.

### 17. Fuga ao verbo simples (forte)

**Procurar:** funciona como; serve como; atua como; constitui; representa; apresenta-se como; assume-se como; afirma-se como; conta com; dispõe de; possui; detém; oferece (em vez de *tem*).

**Problema:** troca *é* e *tem* por perífrases mais compridas. Usa *é*, *são*, *tem*.

> Antes: A galeria constitui o principal espaço expositivo da associação e conta com quatro salas, dispondo de mais de 300 m².
>
> Depois: A galeria é o principal espaço expositivo da associação. Tem quatro salas e mais de 300 m².

### 18. Nominalização e verbos-suporte (forte em texto profissional)

**Procurar:** proceder à realização de; efetuar a análise; levar a cabo; dar início a; fazer a implementação de; realizar a verificação; tendo em vista a concretização de; com vista à otimização.

**Problema:** o verbo de ação é transformado em substantivo e entregue a um verbo vazio. É burocratês, e os modelos adoram-no em registo formal. Devolve o verbo.

> Antes: Procedeu-se à realização de uma análise dos dados com vista à identificação de tendências.
>
> Depois: Analisámos os dados para identificar tendências. (ou, impessoal: Os dados foram analisados para identificar tendências.)

---

## D. Decalques do inglês

### 19. Expressões decalcadas (forte)

| Decalque | Em português |
|---|---|
| Espero que este email o encontre bem. | (cortar) / Espero que esteja tudo bem. |
| Não hesite em contactar-me. | Qualquer dúvida, disponha. / Estou à disposição. |
| No final do dia (*at the end of the day*) | No fim de contas / Afinal |
| Isto dito / Dito isto (*that said*) | Ainda assim / Mesmo assim |
| Isto é sobre X (*this is about*) | Trata-se de X / O tema é X |
| Fazer sentido (em excesso) | Ser lógico, ter lógica, perceber-se |
| Endereçar um problema (*address*) | Tratar, resolver, responder a |
| Desenhar ecrãs, uma solução, uma estratégia (*design*) | Conceber, criar, definir; *o design de* |
| Desenhado para (*designed for*) | Concebido para, pensado para, feito para |
| Aplicar para uma vaga (*apply*) | Candidatar-se a |
| Tomar uma decisão informada | Decidir com conhecimento de causa |
| Ter um impacto (*have an impact*) | Afetar, influenciar, mudar |
| Impactar (verbo) | Afetar, ter efeito em |
| Performance | Desempenho |
| Agregar valor / Entregar valor | (dizer qual o ganho concreto) |
| Orgulhoso de anunciar (*proud to announce*) | (anunciar diretamente) |
| Mais e mais | Cada vez mais |
| Colocar em perspetiva | Relativizar, comparar |
| De forma a (+ infinitivo, em excesso) | Para |
| Em ordem a (*in order to*) | Para |
| Ao nível de (*at the level of*, em excesso) | Em, quanto a |
| Baseado em (a abrir frase: *Based on...*) | Com base em / A partir de |

Os decalques próprios de cada área profissional estão em `areas/`.

### 20. Falsos amigos (forte)

| Inglês | Erro típico | Em português |
|---|---|---|
| eventually | eventualmente | por fim, acabou por |
| actually | atualmente | na verdade, de facto |
| realize | realizar | perceber, dar-se conta |
| assume | assumir | presumir, partir do princípio |
| support | suportar | apoiar (suportar = aguentar) |
| sensible | sensível | sensato |
| comprehensive | compreensivo | abrangente, completo |
| facilities | facilidades | instalações |
| introduce (alguém) | introduzir | apresentar |
| exciting | excitante | entusiasmante, empolgante |
| pretend | pretender | fingir (pretender = tencionar) |
| library | livraria | biblioteca |
| evidence | evidência (*fraco*) | provas, dados, indícios |

*Evidência* no sentido de "prova científica" já se fixou em algumas áreas (saúde, por exemplo). Fora delas, prefere *provas* ou *dados*.

### 21. Ordem e forma inglesas (forte em conjunto)

- **Vírgula antes do último "e" de uma enumeração** (vírgula de Oxford): em português não se usa. "Maçãs, peras e laranjas."
- **Títulos com Maiúscula Em Cada Palavra**: em português só a primeira palavra e os nomes próprios.
- **Adjetivo antes do nome por sistema**: "um importante passo", "uma significativa melhoria". Em português a posição normal é depois; antes, ganha valor subjetivo. Se todos os adjetivos vêm antes, é decalque.
- **Possessivo desnecessário**: "abriu os seus olhos", "levantou a sua mão". Em português o artigo basta.
- **Passiva analítica em excesso**: "O relatório foi escrito pela equipa." Em português, a voz ativa ou a passiva com *se* ("Escreveu-se o relatório") soam mais naturais. A passiva legítima fica quando o agente é irrelevante.
- **Gerúndio a abrir frase para traduzir *By doing*:** "Utilizando esta ferramenta, é possível..." passa a "Com esta ferramenta, pode-se..." ou "Esta ferramenta permite...".

---

## E. Formatação por regra

### 22. Negrito decorativo e listas com rótulo (forte)

**Problema:** palavras a negrito sem motivo e listas em que cada item tem rótulo a negrito e dois pontos. Tira o negrito. Transforma a lista em prosa quando os rótulos não trazem informação própria.

> Antes:
> - **Experiência do utilizador:** A experiência do utilizador foi melhorada com uma nova interface.
> - **Desempenho:** O desempenho foi otimizado, com páginas que carregam mais depressa.
> - **Segurança:** A segurança foi reforçada com cifra de ponta a ponta.
>
> Depois: A atualização traz uma interface nova, carrega as páginas mais depressa e cifra os dados de ponta a ponta.

### 23. Títulos decorativos (forte)

**Problema:** títulos em Title Case, emojis ou setas (→) nos títulos e listas, linha horizontal entre todas as secções, título principal repetido. Usa maiúscula só na primeira palavra, tira a decoração, deixa o título aparecer uma vez. Um título "de efeito" ("A decisão, num só ecrã") deve dizer o que a secção tem ("Comparação das seis opções").

### 24. Aspas inconsistentes (fraco)

**Problema:** mistura de « », " " e " " no mesmo documento. Escolhe um sistema (ver SKILL.md, "Pontuação e tipografia") e aplica-o a tudo.

---

## F. Resíduos de conversa e de rascunho

### 25. Resíduos de chatbot (forte, retirar sempre)

**Procurar:** Claro!; Com certeza!; Excelente pergunta!; Tem toda a razão!; Aqui está...; Segue abaixo...; Espero que isto ajude!; Se quiser, posso...; Quer que eu...?; Diga-me se precisar de mais alguma coisa; Fico à disposição para qualquer esclarecimento adicional (fora de uma carta).

**Problema:** o invólucro do chatbot ficou no texto final. Tira-o e mantém o conteúdo. Pedidos genuínos de correspondência ficam: "Diz-me até ao meio-dia se podes fazer o turno; senão, peço à Joana." não é resíduo.

### 26. Limites de conhecimento e palpites (forte)

**Procurar:** até à data do meu último treino; com base na informação disponível; embora não existam dados detalhados; não está amplamente documentado; presume-se que; provavelmente terá (estudado, crescido...).

**Problema:** o texto confessa que não encontrou fonte e depois preenche o vazio com um palpite plausível. Diz o que a fonte não mostra, ou corta a frase.

### 27. Título repetido na primeira frase (forte)

> Antes:
> ## Desempenho
> O desempenho é importante.
> Quando uma página demora, o utilizador sai.
>
> Depois:
> ## Desempenho
> Quando uma página demora, o utilizador sai.

### 28. O texto a falar de si próprio (fraco isolado)

**Procurar:** neste texto/documento/trabalho vamos; como referido anteriormente; conforme mencionado acima; a tabela abaixo apresenta; esta secção está organizada da seguinte forma; este documento foi elaborado com base em.

**Problema:** descreve o documento em vez do assunto. Em trabalhos académicos, uma frase na introdução a indicar a estrutura é convenção aceite; o problema é repeti-la em cada secção. Fora disso, corta.

---

## G. Leitor errado

### 29. Reexplicar o que o leitor já sabe (forte em respostas)

**Problema:** numa resposta a um email ou num comentário, o texto reconstrói o problema, o diagnóstico e as provas antes de chegar à decisão, que fica na última linha. O leitor já tem o contexto. Abre com a decisão e mantém só o argumento que poderia mudar a opinião dele.

> Antes: Olá Pedro, como sabes, o problema da faturação surgiu porque o plugin não atualiza o NIF quando o cliente muda os dados. Analisei o caso e verifiquei que há 14 faturas afetadas. Tendo em conta que o plugin é usado em várias lojas, parece-me melhor abrir um pedido ao suporte do que alterar o código aqui.
>
> Depois: Olá Pedro, prefiro abrir um pedido ao suporte do plugin em vez de mexer no código. Está instalado em várias lojas. Há 14 faturas afetadas.
