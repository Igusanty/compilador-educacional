# Análise semântica do subconjunto de Python

A primeira atribuição introduz o nome. O lado direito é analisado antes de registrar o alvo: x=x+1 requer uma atribuição anterior. Reatribuições e mudanças de tipo são permitidas. O módulo é o único escopo; if/else não abre escopo. O analisador visita os dois ramos a partir do mesmo estado. Após a junção, um nome precisa ter sido atribuído em todos os caminhos para ser lido sem diagnóstico. Um if sem else admite o caminho que não executa seu corpo. A análise é conservadora: não avalia constantes nem correlaciona condições sucessivas.

Inteiros, reais e booleanos podem participar de aritmética e de condições. Comparações retornam bool; a divisão produz float. Operações com bool seguem a promoção numérica para int. O estado registra a união dos tipos possíveis. Não há execução, inferência de valores, análise de divisão por zero, funções, declarações tipadas ou escopos locais. A Etapa 6 poderá anotar os tipos em cada nó da árvore.

A API preserva os campos léxicos e sintáticos e acrescenta semantico com sucesso (true, false ou null), tabelaSimbolos e erros. Se a AST não existir, sucesso é null e as listas são vazias. Com AST, uma passada pelas instruções mantém um dicionário por nome. Cada linha da tabela mostra nome, tipo(s), escopo global, linha e coluna do primeiro alvo de atribuição textual e disponibilidade no fim do programa. Uma expressão já comprometida propaga tipo desconhecido para evitar diagnósticos derivados. A tabela é parcial quando há erros. Os diagnósticos registram tipo, regra, mensagem, linha e coluna do identificador lido. O programa nunca é executado.

Demonstração: envie x=1 e, na linha seguinte, y=x/2. A tabela final deve mostrar x como int e y como float. Troque x por z no lado direito. A AST continua disponível e o diagnóstico identifica o uso de z antes de uma atribuição. Compare o ponto informado com a tabela de tokens. Esse percurso entre três representações é o recurso didático em avaliação.

Fluxo: editor → validação → scanner → parser → AST → análise semântica → tabela e diagnósticos. Erro de entrada retorna à interface; erro léxico interrompe antes do parser e erro sintático interrompe antes da análise semântica.

## Validação e instrumento

Execute python -m pytest tests -q, python scripts/smoke.py e npm test segundo o README. A suíte Python ampliada passou nos 103 casos locais. O workflow da revisão executa novamente a suíte, sobe os contêineres e registra os testes HTTP e Chromium. Os casos adicionais cobrem promoção de tipos, divisão, reatribuição, ausência de valor em um ramo, grupos entre parênteses, escopos condicionais aninhados, propagação de tipo desconhecido e bloqueio da fase semântica sem AST.

No formulário já aplicado, o item sobre a AST pergunta se a árvore ajudou a entender a organização do código. Para uma rodada posterior com a Etapa 5, usar a tarefa x=z seguida de z=1 e x=z, em duas linhas. Perguntar se o participante conseguiu identificar por que o nome só estava disponível na segunda versão e se a mensagem com linha, coluna e regra o ajudou a corrigir a primeira. Esta é uma extensão planejada do instrumento.
