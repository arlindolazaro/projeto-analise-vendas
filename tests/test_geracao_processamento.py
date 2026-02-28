import pandas as pd

from analise_vendas.gerar_dados import gerar_dados_vendas
from analise_vendas.processamento import engenharia_atributos


def test_gerar_dados_has_expected_columns():
    df = gerar_dados_vendas(10)
    expected = {
        'ID_Pedido', 'Data_Pedido', 'Produto', 'Categoria',
        'Preco_Unitario', 'Quantidade', 'Cidade', 'Provincia'
    }
    assert set(df.columns).issuperset(expected)
    assert len(df) == 10


def test_engenharia_atributos_adds_columns():
    df = gerar_dados_vendas(5)
    df2 = engenharia_atributos(df.copy())
    assert 'Faturamento' in df2.columns
    assert 'Mes' in df2.columns


def test_engenharia_atributos_missing_raises():
    df = pd.DataFrame({'Data_Pedido': []})
    import pytest

    with pytest.raises(ValueError):
        engenharia_atributos(df)
