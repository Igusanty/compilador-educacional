# Do código-fonte à árvore sintática abstrata
## Materiais e métodos para avaliar um compilador educacional
Igor Santyago Candido Brito | Ciência da Computação | Universidade Federal de Jataí

### 1. Delimitação da proposta
Em uma expressão como resultado = 10 + 5 * 2, a ordem dos tokens é linear. Já a estrutura necessária para interpretar a expressão é hierárquica: a multiplicação reúne 5 e 2 e ocupa o lugar do operando direito da adição. O problema educacional deste trabalho consiste em ajudar o estudante a explicar como essas duas representações descrevem o mesmo trecho e a reconhecer em qual etapa uma entrada deixa de ser aceita.

A versão inicial do artigo propunha exemplos em C e a exibição de uma árvore de derivação. O protótipo disponível na Etapa 4 analisa um subconjunto de Python e apresenta uma árvore sintática abstrata (AST). Uma árvore de derivação explicita as produções gramaticais. A AST do protótipo conserva os operadores, operandos e comandos necessários para representar o programa, suprimindo símbolos intermediários da gramática. Essas duas mudanças delimitam o objeto do artigo.

O objetivo revisto é desenvolver e avaliar um ambiente web em português no qual graduandos possam relacionar o código aos tokens e à AST e usar os diagnósticos para localizar erros léxicos e sintáticos. A escolha de Python permite contrastar duas fontes de estrutura em exemplos breves: a precedência organiza expressões dentro da linha e o recuo reúne comandos dentro de um bloco. O aluno pode alterar uma delas mantendo a outra constante. A gramática em EBNF do projeto especifica exatamente as construções estudadas.

### 2. Ampliação da pesquisa bibliográfica
A busca complementar combinou termos sobre visualização de parsers e ensino da construção de compiladores com consultas pelos títulos. Foram examinados registros acadêmicos e textos integrais. A seleção acrescenta dois trabalhos internacionais aos cinco anteriores. Embora mais antigos, ambos descrevem decisões ainda pertinentes ao protótipo: como oferecer retorno durante uma análise e como verificar uma representação intermediária independentemente das fases posteriores.

### 2.1. Construção de tabelas com LLparse e LRparse
Blythe, James e Rodger (1994) discutem o intervalo entre a resolução de um exercício em papel e a descoberta do primeiro passo incorreto. Com LLparse e LRparse, o aluno fornece uma gramática, calcula conjuntos, preenche a tabela e experimenta cadeias. Em LRparse, também constrói os estados e as transições do autômato. A ferramenta assinala entradas incorretas e permite consultar a solução antes de prosseguir. O resultado demonstrado é o funcionamento desse ciclo, ilustrado por um exercício completo. Os autores relatam uso em aula com sugestões dos estudantes e projeção das etapas pelo professor. A seção 5 descreve a experiência, mas não apresenta tamanho de amostra, teste de retenção ou comparação de notas. Para este projeto, interessa observar se o estudante identifica e corrige uma decisão errada após receber uma indicação localizada. Consultar uma resposta pronta, por si só, não demonstra que o aluno conseguiria resolver outra entrada.
### 2.2. Ferramentas auxiliares no projeto Tiger
Demaille, Levillain e Perrot (2008) estudam um problema distinto: grupos que constroem um compilador em C++ podem só descobrir um defeito da AST ou do código intermediário quando já desenvolveram fases posteriores. No projeto Tiger, os autores descrevem rastros de análise do Bison, geração de componentes da AST e interpretadores de representações intermediárias. A estratégia permite inspecionar resultados parciais e aplicar testes antes de concluir o compilador. O artigo reúne exemplos técnicos, observações de encerramento das disciplinas e uma comparação entre anos. Os autores relatam que duplicou o número de grupos cujos parsers passaram em mais de 97% dos testes e triplicou o número de ASTs corretas. São contagens relativas de produtos dos grupos. A comparação não isola o efeito das ferramentas nem mede diretamente o aprendizado individual. Daí a decisão de usar duas verificações no presente trabalho: comparar automaticamente a forma da AST com uma estrutura de referência e pedir ao participante que explique o agrupamento com suas palavras.

### 2.3. Matriz cumulativa dos estudos
O Quadro 1 mantém os cinco registros anteriores e acrescenta os dois estudos desta etapa. As partes A e B usam os mesmos identificadores e a mesma ordem. ✓ indica confirmação na fonte indicada na linha; ✗ indica exclusão explícita do escopo publicado; NI indica informação insuficiente. Uma árvore de derivação aparece identificada como tal, mesmo quando atende ao critério mais amplo de visualização de árvore. Código emitido por um gerador de analisadores difere de código de destino emitido pelo compilador construído.

Quadro 1A. Recursos e natureza da evidência. Na coluna Árv., considera-se a exibição da árvore ao estudante. Seu uso interno é descrito à parte.
| Estudo / fonte | Web | Entrada¹ | Ex.² | Léx. | Sint. | Árv. | Sem. | Símb.³ | Geração⁴ |
|---|---|---|---|---|---|---|---|---|---|
| Graciano Junior et al. (2022), §§5–7 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | NI | ✗ |
| Barbosa et al. (2019), análise de Flex, JFlex e GALS | NI | ✓ | ✓ | ✓ | ✓ | NI | NI | NI | NI |
| Del Vado Vírseda (2023), ITT, experiências de ensino | NI | NI | ✓ | ✓ | ✓ | ✓ | ✓ | NI | NI |
| Galante e Boll (2024), Celestial Suite, §§V–VI | ✓ | ✓ | ✓ | ✓ | ✓ | NI | ✓ | NI | ✓ |
| Almeida-Martínez et al. (2009), VAST, §§3–5 | NI | NI | ✓ | NI | ✓ | ✓ | NI | NI | NI |
| Blythe et al. (1994), LLparse/LRparse, §§3–5 | NI | NI | ✓ | NI | ✓ | NI | NI | NI | NI |
| Demaille et al. (2008), Tiger, fig. 1 e §§2–4 | NI | NI | ✓ | ✓ | ✓ | NI | ✓ | NI | ✓ |

¹ Entrada de programa ou especificação no ambiente descrito; em Barbosa et al., a análise inclui simulação no GALS. Inserir uma cadeia de terminais no LLparse não comprova a existência de editor de programas. ² Exemplos documentados para experimentação, inclusive de aula. ³ Exibição de tabela de símbolos. ⁴ Representação intermediária ou código de destino. As marcas nas linhas que agrupam ferramentas confirmam o recurso em pelo menos uma delas.
Quadro 1B. Interação, evidência e características mantidas das etapas anteriores. “Aval.” indica avaliação com estudantes; “Apr.” indica medida de desempenho relacionada à aprendizagem. Ambas se referem à evidência publicada.
| Estudo | Passos visuais | Diagnóst. | Explicações | Aval. | Apr. | Plataforma, linguagem e alcance |
|---|---|---|---|---|---|---|
| Graciano Junior (2022) | ✓ | ✓ | ✓ | ✓ | NI | Web responsiva; Portugol didático. Python e Angular. Tokens, autômatos e derivação. Cinco alunos; respostas não publicadas. |
| Barbosa (2019) | NI | NI | NI | ✓ | NI | Ferramentas locais; especificações e exemplo em Pascal. Flex gera C; JFlex, Java; GALS, Java, C++ ou Delphi. Quatro mestrandos. |
| Del Vado Vírseda (2023) | ✓ | NI | ✓ | ✓ | ✓ | Interface Java; Flex/Bison e C, expressões e PL/0. Autômatos, tabelas e árvores. Turmas de 39, 41 e 44; condições variáveis. |
| Galante (2024) | ✓ | ✓ | ✓ | ✓ | NI | ETAC para MIPS; Rust e JavaScript. Nove respostas; cinco apontaram dificuldades com os erros. AST usada internamente. |
| Almeida-Martínez (2009) | ✓ | ✓ | NI | ✓ | ✓ | Interface gráfica e API Java, representação XML. Anima árvores de gramáticas do usuário. Pré/pós-teste com 11 voluntários, grupo único. |
| Blythe (1994) | ✓ | ✓ | ✓ | NI | NI | C++ e X Window. Gramáticas pequenas e cadeias; anima a análise e assinala passos incorretos. Uso em aula relatado. |
| Demaille (2008) | NI | ✓ | NI | ✓ | ✓ | Ferramentas para grupos que implementam Tiger em C++; rastros e interpretadores. Desempenho dos projetos entre anos, sem medida individual. |

As classificações da parte B remetem às mesmas fontes e seções da parte A. No VAST o diagnóstico visual marca o ponto de recuperação quando o analisador do aluno o fornece (§4.2). No estudo de Demaille et al., o rastro textual de depuração não confirma animação visual. Para o ITT, os resultados acadêmicos são indicadores de associação. Para a Celestial Suite, a nota atribuída ao recurso expressa percepção de utilidade.

### 2.4. Interação, acessibilidade e contribuição pretendida
A visualização interativa já existia antes deste projeto. O VAST permite recolher subárvores extensas; LLparse pede que o aluno complete etapas e recebe suas tentativas; o ITT articula teoria e implementação. A ferramenta de Graciano Junior et al. é a mais próxima da proposta por reunir código, tokens e árvore no navegador. A geração de código estudada na Celestial Suite responde a outra pergunta do aluno: como executar o resultado do compilador que ele construiu. Da comparação com Flex, JFlex e GALS também se depreende o custo de introduzir uma ferramenta cuja configuração precisa ser aprendida junto com o conteúdo.

O diferencial a investigar está em apresentar o mesmo exemplo curto de Python de três formas coordenadas: trecho editável, tokens localizados e agrupamento em AST ou diagnóstico da fase que impediu sua construção. A pergunta observável é se o aluno localiza a multiplicação na árvore e explica por que a inserção de parênteses muda sua posição. A apresentação da árvore pronta já existe; a previsão do agrupamento será uma tarefa do roteiro de avaliação. Não se pressupõe que a interface anime produções da gramática.
## 3. Materiais e métodos
### 3.1. Participantes, linguagem e materiais
A proposta dirige-se a estudantes de Computação ou de Inteligência Artificial que cursam ou já cursaram Compiladores. Pressupõe familiaridade com atribuições e expressões. O protótipo reconhece identificadores ASCII, inteiros, reais decimais, comentários de linha, atribuições, operações aritméticas com sinais unários, uma comparação por expressão e condicionais if/else com blocos aninhados por espaços. O recorte exclui declarações tipadas, expressões lógicas, funções, laços, coleções, strings, comparações encadeadas e comandos multilinha. A EBNF e o tutorial do repositório constituem material de consulta do estudante. Python é a linguagem de entrada e também a de implementação do analisador; as duas escolhas desempenham papéis distintos.

Os três exemplos editáveis do projeto tratam de atribuição simples, expressão com parênteses e condicional com dois ramos. O primeiro permite identificar lexemas; o segundo serve para prever a hierarquia de operações; o terceiro, para localizar a condição e distinguir os blocos. As variações e os casos inválidos apresentados adiante foram preparados para este protocolo. A interface oferece uma tabela de tokens e uma árvore hierárquica expansível. A inspeção pode começar pelo comando e avançar apenas sobre o ramo necessário, estratégia coerente com o manejo de árvores extensas discutido por Almeida-Martínez et al. (2009).

### 3.2. Arquitetura, ambiente e reprodução
O navegador recebe HTML, CSS e JavaScript servidos pelo Nginx. A interface mantém o texto editável e apresenta o resultado da requisição. O Nginx encaminha o pedido para uma API Flask, que valida o corpo, chama o scanner e, se houver uma sequência léxica íntegra, aciona o parser. A divisão mantém a gramática testável em Python independentemente da interface. A AST é serializada em JSON e apresentada por componentes HTML expansíveis. Git registra as revisões e o GitHub Actions executa a integração em Ubuntu 24.04. A versão de referência para este protocolo é 60db843. O sistema operacional pessoal do estudante não foi registrado.

O Dockerfile utiliza Python 3.12-slim no backend e Nginx 1.27-alpine no frontend; Flask 3.1.1 e flask-cors 6.0.1 constam nas dependências. O navegador acessa localhost:3000, mapeado para a porta 80 do frontend. A API usa a porta 5000 na rede interna. Para reproduzir o fluxo, registrar as saídas de docker version e docker compose version, validar com docker compose config --quiet, iniciar com docker compose up --build --wait e encerrar com docker compose down. O projeto não fixa uma versão exata do motor Docker ou do Compose. O navegador automatizado de referência é Chromium via Playwright; outras combinações de navegador e dispositivo exigem verificação própria.

### 3.3. Decisões de análise
O scanner percorre caracteres, preserva lexema e posição e acumula erros recuperáveis. O parser utiliza descida recursiva, com níveis separados para fatores, produtos, somas e comparações. A alternativa manual permite relacionar uma decisão à regra da EBNF e indicar o símbolo esperado. O parser obtém os limites de linha e de bloco a partir do código e das posições dos tokens. Na AST, cada nó possui tipo, filhos e intervalo; operações têm operador, identificadores têm nome e literais preservam a grafia em valor. A posição inicial começa em linha e coluna 1. O intervalo em caracteres inclui o início e exclui o fim.
### 3.4. Fluxo e contrato de comunicação
A Figura 1 mostra os três retornos possíveis depois da validação. Um caractere inválido conserva os tokens reconhecidos, mas impede que uma sequência incompleta chegue ao parser. Um erro sintático conserva todos os tokens e produz um diagnóstico com elemento encontrado, alternativas esperadas, linha e coluna. Quando a sintaxe é aceita, a interface mostra a AST. A linha tracejada situa a próxima fase do projeto: a análise semântica poderá consumir a árvore e produzir informações sobre símbolos. O protótipo desta etapa termina ao apresentar a árvore ou o erro.

![Figura 1. Fluxo da análise. Os elementos contínuos representam a revisão prática da Etapa 4.](fluxo.svg)

O frontend envia POST /api/analisar com o corpo {"codigo":"x=1"}. A resposta HTTP 200 preserva recebido, etapa, codigo, caracteres, linhas, mensagem, sucesso, tokens e erros. O campo etapa mantém o valor lexica por compatibilidade. O objeto sintatico contém sucesso, ast e erros. Para x=1, o sucesso léxico e o sintático são verdadeiros e a AST representa uma atribuição. Para x=@, sucesso é falso e sintatico contém sucesso nulo, ast nula e erros vazios. Para x=(1, sucesso é verdadeiro e sintatico.sucesso é falso, com ast nula e o primeiro diagnóstico. Um erro de requisição segue outro contrato: recebido falso, erro e mensagem. Entrada vazia ou acima de 20.000 caracteres retorna HTTP 400; tipo de conteúdo indevido, 415; corpo acima de 512 KiB, 413.
### 3.5. Casos de teste e critérios de aceitação
A unidade de verificação é uma entrada submetida à revisão identificada. A referência será fixada antes da rodada de avaliação. A suíte de desenvolvimento já existente é anterior a este protocolo. Todos os casos a seguir começam pendentes para a nova rodada. Os resultados históricos não serão usados para ajustar a expectativa de um caso após observar sua execução. Mudanças posteriores exigirão registro da data, motivo e revisão do código.

Quadro 2. Entradas e resultados esperados. O símbolo ↵ representa quebra de linha; · representa um espaço nos blocos.
| ID | Fase e entrada | Resultado esperado ou condição de aprovação |
|---|---|---|
| 01 | Léxica e sintática: x=1 | Três tokens nas colunas 1, 2 e 3. Programa contém atribuição com identificador x e inteiro 1. |
| 02 | AST: x=2+3*4 | Atribuição cujo lado direito é soma de 2 com o produto de 3 por 4. |
| 03 | AST: x=(2+3)*4 | Raiz do lado direito é produto; o operando esquerdo é a soma. Parênteses alteram o agrupamento. |
| 04 | AST: x=9-4-1 | A subtração externa recebe à esquerda a subtração de 9 e 4. |
| 05 | Sintaxe: if x>0:↵··x=-1↵else:↵··x=2 | Condicional com comparação, dois blocos e operação unária no primeiro. |
| 06 | Blocos: if x:↵··if y:↵····z=1 | Condicional interna pertence ao bloco da externa; z é atribuído no bloco interno. |
| 07 | Léxica: x=01 @↵y=2 | Erros em 01 (1,3) e @ (1,6); tokens de y=2 preservados; estado sintático nulo. |
| 08 | Sintaxe: x=(1+2 | Tokens válidos; diagnóstico espera fechamento do grupo. Sem AST parcial. |
| 09 | Sintaxe: x=2*/3 | Scanner aceita os operadores; parser aponta / na coluna 5 como operando inválido. |
| 10 | Sintaxe: else:↵··x=1 | Primeiro diagnóstico no else sem condicional correspondente. |
| 11 | Sintaxe: if x: | Diagnóstico de bloco ausente ao final da entrada. |
| 12 | Entrada: vazio; depois três espaços | Nas duas tentativas, a interface solicita código e a chamada direta à API retorna 400. |
| 13 | Borda: # apenas comentário | Zero tokens e programa válido com lista vazia de comandos. |
| 14 | Borda: 20.001 caracteres | HTTP 400 por excesso de caracteres, mantido o corpo abaixo de 512 KiB. |
| 15 | Borda: x= seguido de 24 pares de parênteses em torno de 1 | Diagnóstico do limite de profundidade; sem interrupção do serviço. |
| 16 | Interface: abrir cada um dos três exemplos e analisar | Os exemplos exibem tokens e AST. Após editar e reenviar, a árvore corresponde à nova entrada. |
| 17 | Semântica futura: x=y+1 | Na Etapa 4 a sintaxe é aceita. Na Etapa 5, se adotada a regra de atribuição anterior ao uso, apontar y como nome ainda não definido. |

Declarações formais, comentários de bloco e laços ficam fora das regras pactuadas. Um sinal unário pode seguir um operador binário; por isso o caso 09 usa */. O caso 17 fica fora do denominador da Etapa 4.
### 3.6. Procedimento e instrumentos de avaliação
A verificação técnica ocorrerá em uma cópia limpa da revisão. Instalar as dependências com python -m pip install -r requirements-test.txt e npm ci (Node 22). Executar python -m pytest tests -q para scanner, parser, contrato e regressão. Instalar o navegador com npx playwright install --with-deps --only-shell chromium. Com os serviços saudáveis, executar python scripts/smoke.py e npm test. No ensaio manual, selecionar um exemplo, analisá-lo, expandir a atribuição, modificar a precedência e reenviar. Em seguida, provocar os erros dos casos 07 e 08 e conferir qual painel apresenta cada diagnóstico.

O avaliador registrará, por ID, revisão, ambiente, entrada literal, esperado, observado, situação, evidência e eventual correção. Um caso técnico passa apenas se todas as condições de sua linha forem atendidas. Publicar separadamente execução (casos executados/elegíveis) e aprovação (aprovados/executados), com numeradores e denominadores. Para o fluxo completo, exigir inicialização saudável, comunicação bem-sucedida, renderização coerente e encerramento dos serviços. Para documentação, verificar se um avaliador consegue localizar no README o escopo, os limites, o comando de inicialização, o exemplo e a instrução de encerramento.

A correção da AST será verificada pela relação entre operador e filhos, conforme a prática de inspecionar resultados intermediários de Demaille et al. (2008). Um diagnóstico será considerado localizado quando fase e posição coincidirem com a referência. A adequação didática será observada separadamente: após ler a mensagem, o participante deve identificar o trecho problemático e propor uma correção que resolva o caso. O retorno por etapa em Blythe et al. (1994) e a dificuldade de interpretar mensagens registrada por Galante e Boll (2024) sustentam essa distinção.

A avaliação por pares será voluntária, em sessão individual de aproximadamente 15 minutos, com alunos elegíveis de Computação ou IA. Um docente poderá revisar os resultados de referência em separado. Registrar apenas perfil por categoria, experiência prévia com Compiladores, dispositivo e navegador. Apresentar o objetivo e solicitar consentimento antes das atividades. O formulário poderá ser aplicado no Google Forms sem coleta de nomes ou e-mails. Registrar ajuda solicitada e conclusão de cada tarefa. A quantidade de convidados e respostas será informada após a coleta.

As tarefas são prever a árvore do caso 02 antes de abri-la, explicar a mudança no caso 03, localizar o primeiro erro do caso 07 e corrigir o caso 08. Atribuir um ponto por resposta correta em cada tarefa (0–4) conforme o Quadro 2; registrar as justificativas sem identificação. Uma justificativa de precedência precisa nomear o operador externo e o agrupamento interno. A transcrição de uma mensagem, sem indicar a correção solicitada, é resposta incompleta. Em telas estreitas, verificar se os rótulos e o diagnóstico permanecem legíveis. Ensaiar foco por teclado, abertura de nós sem mouse, leitura do estado por leitor de tela e operação por toque. Registrar ambiente e obstáculo por tarefa.
### 3.7. Formulário, interpretação e limites
Após as tarefas, apresentar as afirmações abaixo em escala de 1 (discordo totalmente), 2 (discordo), 3 (nem concordo nem discordo), 4 (concordo) e 5 (concordo totalmente), com opção “não se aplica”. Solicitar duas respostas abertas: “Em qual trecho você precisou de ajuda e por quê?” e “Que mudança tornaria mais fácil comparar o código com a árvore?”.

| Item | Afirmação apresentada ao participante |
|---|---|
| 1 | Consegui selecionar, editar e reenviar um exemplo sem ajuda. |
| 2 | A linha e a coluna permitiram localizar no editor o lexema indicado. |
| 3 | Ao comparar os dois exemplos, consegui identificar na árvore qual operação agrupava as demais. |
| 4 | Consegui explicar por que uma entrada produziu tokens, mas não produziu uma árvore. |
| 5 | A mensagem indicou o que eu precisava alterar para fechar o grupo. |
| 6 | Pude recolher e abrir os ramos sem perder a posição da operação que procurava. |
| 7 | Os rótulos e controles permaneceram legíveis e utilizáveis no dispositivo escolhido. |
| 8 | As explicações me ajudaram a distinguir o trabalho do scanner do trabalho do parser. |

Os itens 3, 4 e 6 investigam diretamente a contribuição pretendida. Para cada item, descrever distribuição de respostas, mediana e quantidade de respostas aplicáveis. Categorizar os relatos abertos por dificuldade observada (localização, interpretação da hierarquia, navegação ou mensagem). Relacionar cada comentário à tarefa em que ocorreu. Divergências entre a resposta de percepção e a execução serão preservadas. Sem grupo de comparação nem medidas equivalentes antes e depois da intervenção, o desempenho na tarefa não permite estimar ganho causal de aprendizagem.

A publicação de Graciano Junior et al. (2022) descreve uma interface responsiva. Nos demais trabalhos, a adequação a celulares fica como NI nesta análise. Também são NI, quando não documentados, suporte formal a leitores de tela, interação por toque e comandos de desfazer/refazer. Uma tela que se ajusta à largura não comprova que o aluno consiga navegar por uma árvore extensa. Por isso, os resultados serão relatados por dispositivo efetivamente utilizado, e os testes de teclado e leitor de tela serão registrados à parte. Há limites de 128 tokens por linha, 24 níveis de bloco e profundidade de fator inferior a 24. Estes restringem a generalização a programas extensos. A AST apresentada descreve a estrutura reconhecida; o programa não é executado.

### Referências
Almeida-Martínez, F. J., Urquiza-Fuentes, J. e Velázquez-Iturbide, J. Á. (2009). Visualization of Syntax Trees for Language Processing Courses. Journal of Universal Computer Science, 15(7), 1546–1561. https://doi.org/10.3217/jucs-015-07-1546

Barbosa, C. R. S. C. de, Bonidia, R. P. e Coelho Neto, J. (2019). Flex, JFlex e GALS: Ferramentas de Apoio ao Ensino de Compiladores. Anais do XXVII Workshop sobre Educação em Computação, 176–187. SBC. https://doi.org/10.5753/wei.2019.6628
### Referências (continuação)
Blythe, S. A., James, M. C. e Rodger, S. H. (1994). LLparse and LRparse: Visual and Interactive Tools for Parsing. Proceedings of the Twenty-fifth SIGCSE Technical Symposium on Computer Science Education, 208–212. ACM. https://scholars.duke.edu/publication/796188

Del Vado Vírseda, R. (2023). Visualizing Compiler Design Theory from Implementation Through an Interactive Tutoring Tool: Experiences and Results. Proceedings of the 15th International Conference on Computer Supported Education, v. 2, 333–340. SciTePress. https://doi.org/10.5220/0011709800003470

Demaille, A., Levillain, R. e Perrot, B. (2008). A Set of Tools to Teach Compiler Construction. Proceedings of the 13th Annual Conference on Innovation and Technology in Computer Science Education, 68–72. ACM. https://www.lrde.epita.fr/dload/papers/demaille.08.iticse.pdf

Galante, G. e Boll, D. C. C. (2024). Celestial Suite: uma Ferramenta para a Tradução e Execução de Código de Três Endereços. International Journal of Computer Architecture Education, 13(1), 17–23. https://doi.org/10.5753/ijcae.2024.5340

Graciano Junior, W., Grossert, I. T. da S., Branco Neto, W. C. e Avila, A. J. (2022). Ferramenta interativa para o ensino de compiladores. Anais do II Simpósio Brasileiro de Educação em Computação, 224–233. SBC. https://doi.org/10.5753/educomp.2022.19217

Brito, I. S. C. Compilador Educacional: revisão prática da Etapa 4. Código, EBNF, documentação e testes. https://github.com/Igusanty/compilador-educacional/tree/60db843cfc7566f4f92727a8baf32d97257c70e4

### Anexos
A. Blythe, James e Rodger (1994). Texto integral, cinco páginas.

B. Demaille, Levillain e Perrot (2008). Texto integral, cinco páginas.
