# Registo de alterações

## 1.0.0

Primeira versão pública. A skill chamava-se `humanizar-pt` e passa a chamar-se `humanizador-pt`.

**Comportamento, com base no humanizer 5.0.0 de blader**

- Texto colado devolve só a versão final. A lista de alterações aparece quando o utilizador a pede ("mostra as alterações"); o diagnóstico sem reescrita continua disponível. Se o texto não precisa de mudanças, volta igual.
- Nova secção "O que proteger", que vence todos os padrões: citações diretas tal e qual, factos e relações (classificações, empates, causa e correlação, plano e promessa), pedidos e prazos, e a conclusão do autor com a força original. A amostra de escrita serve só para o estilo.
- Novo passo de releitura da própria reescrita: fragmentos dramáticos criados pela edição, moral nova no lugar da cortada, reações genéricas e parágrafos com a mesma estrutura.
- Comparação final mais rigorosa: citações carácter a carácter, contas conferidas com o original, informação reposta quando se simplificam listas e ressalvas.
- Nova secção "Quando o texto fica plano": tornar pessoal, tornar claro (incluindo fazer as contas pelo leitor) e manter o ritmo do autor.
- Texto informal só se edita com dois problemas sem relação entre si ou um resíduo de chatbot, e só na passagem afetada.
- Modo ficheiro: mencionar um caminho não autoriza escrever; num diagnóstico os ficheiros ficam intactos; o relatório diz quantas secções foram revistas.
- A edição avalia-se pelo efeito no leitor, não pelo número de palavras; limites de comprimento só quando o utilizador ou o formato os impõem.

**Catálogo de padrões**

- Padrão 2: "No geral" e "Em última análise" como veredicto final, filas de fragmentos que só contam repetições, e a regra de não pôr outra moral no lugar da cortada.
- Padrão 4: "a parte que ninguém te conta", "temos o prazer de anunciar"; nomear aquilo para que "a parte" aponta.
- Padrão 8: os travessões ficam em citações, intervalos numéricos e notação (pp. 12–18 em APA, 2020–2024).
- Padrão 13: cenas inventadas para dramatizar um ganho genérico.
- Padrão 16: distinção entre crédito (numa biografia) e apelo ao prestígio.
- Padrão 25: pedidos genuínos de correspondência não são resíduo.

**Verificador e pacote**

- O verificador deixa de assinalar travessões em intervalos numéricos e passa a apanhar "No geral,", "No fundo," (que falhava antes), "a parte que ninguém te conta" e "procedeu-se à".
- Plugin e marketplace do Claude Code, ZIP pronto a carregar no Claude, validação do pacote, testes do verificador e casos de comportamento.
