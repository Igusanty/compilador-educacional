# Registro de validação da Etapa 5

Revisão do software: 02b87e0956a67402839f7949016d4dcbb8dfa28d. A suíte local aprovou 103 testes em `python -m pytest tests -q`, 9 verificações em `python scripts/smoke.py` e 24 verificações em `npm test`. O ensaio HTTP foi repetido com servidor e testes na mesma sessão após conexão recusada na primeira tentativa.

O [workflow reproduzível](https://github.com/Igusanty/compilador-educacional/actions/runs/47731344730) passou nas etapas de compilação e inicialização com Docker Compose, comunicação HTTP, interface e regressão. Consulte o [fluxo de processamento](fluxo-etapa5.svg) e o [roteiro de demonstração](semantica.md).
