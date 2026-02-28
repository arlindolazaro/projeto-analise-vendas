import pandas as pd
import pytest

from analise_vendas.analises import (
    top_produtos,
    faturamento_mensal,
    faturamento_por_categoria,
    faturamento_por_provincia,
)


def test_top_produtos_basic():
    df = pd.DataFrame({
        "Produto": ["A", "B", "A"],
        "Quantidade": [1, 2, 3],
    })
    result = top_produtos(df)
    assert result.iloc[0] == 4
    assert result.index[0] == "A"


def test_faturamento_mensal_basic():
    df = pd.DataFrame({
        "Mes": ["2026-01", "2026-01", "2026-02"],
        "Faturamento": [100, 50, 200],
    })
    df["Mes"] = pd.to_datetime(df["Mes"]).dt.to_period("M")
    result = faturamento_mensal(df)
    assert result.loc[pd.Period("2026-01", "M")] == 150
    assert result.loc[pd.Period("2026-02", "M")] == 200


def test_faturamento_categoria_basic():
    df = pd.DataFrame({
        "Categoria": ["E", "A", "E"],
        "Faturamento": [50, 100, 150],
    })
    result = faturamento_por_categoria(df)
    assert result.iloc[0] == 200
    assert result.index[0] == "E"


def test_faturamento_provincia_basic():
    df = pd.DataFrame({
        "Provincia": ["P1", "P2", "P1"],
        "Faturamento": [10, 20, 30],
    })
    result = faturamento_por_provincia(df)
    assert result.iloc[0] == 40
    assert result.index[0] == "P1"


def test_missing_columns_raises():
    df = pd.DataFrame({"Outro": [1, 2, 3]})
    with pytest.raises(ValueError):
        top_produtos(df)
