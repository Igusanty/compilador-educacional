"""Análise estática de atribuições e tipos em um único escopo."""
from bisect import bisect_left

ABSENT = 'ausente'
UNKNOWN = 'desconhecido'


def analyze_semantics(tree, tokens):
    errors = []
    first_targets = {}
    identifiers = [t for t in tokens if t['tipo'] == 'IDENTIFICADOR']
    starts = [t['inicio'] for t in identifiers]

    def expression(node, state):
        kind = node['tipo']
        if kind == 'Inteiro':
            return {'int'}
        if kind == 'Real':
            return {'float'}
        if kind == 'Identificador':
            name = node['nome']
            types = state.get(name, {ABSENT})
            if ABSENT in types:
                # Um grupo entre parênteses pode ampliar o intervalo do nó.
                token = identifiers[bisect_left(starts, node['inicio'])]
                missing = name not in state
                reason = 'ainda não recebeu valor' if missing else 'pode ficar sem valor em um dos caminhos'
                errors.append(dict(tipo='ERRO_SEMANTICO', linha=token['linha'], coluna=token['coluna'],
                                   regra='NOME_SEM_ATRIBUICAO' if missing else 'ATRIBUICAO_CONDICIONAL',
                                   mensagem=f"'{name}' {reason}. Atribua um valor antes da leitura em todos os caminhos."))
                return {UNKNOWN}
            return types
        operands = [expression(child, state) for child in node['filhos']]
        if any(UNKNOWN in types for types in operands):
            return {UNKNOWN}
        if kind == 'Comparacao':
            return {'bool'}
        if node['operador'] == '/':
            return {'float'}
        numeric = [{'int' if t == 'bool' else t for t in types} for types in operands]
        result = set()
        if any('float' in types for types in numeric):
            result.add('float')
        if all('int' in types for types in numeric):
            result.add('int')
        return result

    def visit(block, state):
        for statement in block['filhos']:
            children = statement['filhos']
            if statement['tipo'] == 'Atribuicao':
                target, value = children
                state[target['nome']] = expression(value, state)
                first_targets.setdefault(target['nome'], target)
            else:
                expression(children[0], state)
                left = visit(children[1], state.copy())
                right = visit(children[2], state.copy()) if len(children) == 3 else state
                state = {name: left.get(name, {ABSENT}) | right.get(name, {ABSENT})
                         for name in left.keys() | right.keys()}
        return state

    final = visit(tree, {})
    symbols = []
    for name, target in first_targets.items():
        types = final[name]
        symbols.append(dict(nome=name, tipo=' | '.join(sorted(types - {ABSENT})),
                            escopo='global', linha=target['linha'], coluna=target['coluna'],
                            inicializado=ABSENT not in types and UNKNOWN not in types))
    return dict(sucesso=not errors, tabelaSimbolos=symbols, erros=errors)
