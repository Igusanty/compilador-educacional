import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'backend'))
from app import app
from scanner import scan
from syntax_analysis import analyze_syntax
from semantic_analysis import analyze_semantics


def analyze(source):
    tokens = scan(source)['tokens']
    tree = analyze_syntax(source, tokens)['ast']
    return analyze_semantics(tree, tokens)


@pytest.mark.parametrize('source,types', [
    ('# vazio', {}),
    ('x=1\ny=x/2', {'x':'int','y':'float'}),
    ('x=1\nx=2.5', {'x':'float'}),
    ('x=2>1\ny=-x', {'x':'bool','y':'int'}),
    ('if 1:\n    x=1\nelse:\n    x=1.5\ny=x+1', {'x':'float | int','y':'float | int'}),
    ('if 1:\n    if 0:\n        x=1\n    else:\n        x=2\nelse:\n    x=3\ny=x', {'x':'int','y':'int'}),
])
def test_valid(source, types):
    result = analyze(source)
    assert result['sucesso']
    assert {s['nome']:s['tipo'] for s in result['tabelaSimbolos']} == types
    assert all(s['inicializado'] for s in result['tabelaSimbolos'])


@pytest.mark.parametrize('source,rule,line,column', [
    ('x=x+1','NOME_SEM_ATRIBUICAO',1,3),
    ('x=((z))','NOME_SEM_ATRIBUICAO',1,5),
    ('if 1:\n    x=2\ny=x','ATRIBUICAO_CONDICIONAL',3,3),
    ('if 1:\n    x=2\nelse:\n    y=x','NOME_SEM_ATRIBUICAO',4,7),
])
def test_diagnostic(source, rule, line, column):
    error, = analyze(source)['erros']
    assert (error['regra'],error['linha'],error['coluna']) == (rule,line,column)
    assert 'Atribua' in error['mensagem']


def test_partial_and_no_cascades():
    result = analyze('x=z\ny=x+1')
    assert len(result['erros']) == 1
    assert all(s['tipo']=='desconhecido' and not s['inicializado'] for s in result['tabelaSimbolos'])


@pytest.mark.parametrize('source,lexical,syntax,semantic', [
    ('x=2',True,True,True), ('x=z',True,True,False),
    ('x=(',True,False,None), ('x=@',False,None,None),
])
def test_endpoint(source,lexical,syntax,semantic):
    response = app.test_client().post('/analisar',json={'codigo':source})
    data = response.get_json()
    assert response.status_code == 200
    assert (data['sucesso'],data['sintatico']['sucesso'],data['semantico']['sucesso']) == (lexical,syntax,semantic)
    if syntax:
        symbol, = data['semantico']['tabelaSimbolos']
        target = data['sintatico']['ast']['filhos'][0]['filhos'][0]
        token = data['tokens'][0]
        assert symbol['nome'] == target['nome'] == token['lexema']
        for key in ('linha','coluna'):
            assert symbol[key] == target[key] == token[key]
    else:
        assert data['semantico'] == dict(sucesso=None, tabelaSimbolos=[], erros=[])
