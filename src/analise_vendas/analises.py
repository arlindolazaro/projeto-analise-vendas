import pandas as pd


def _check_columns(df: pd.DataFrame, cols: list[str]) -> None:
    missing = set(cols) - set(df.columns)
    if missing:
        raise ValueError(f"DataFrame is missing required columns: {missing}")


def top_produtos(df: pd.DataFrame) -> pd.Series:
    """Retorna a quantidade vendida por produto, ordenada em ordem decrescente."""
    _check_columns(df, ['Produto', 'Quantidade'])
    return (
        df.groupby('Produto')['Quantidade']
        .sum()
        .sort_values(ascending=False)
    )


def faturamento_mensal(df: pd.DataFrame) -> pd.Series:
    """Soma o faturamento por período mensal (objeto Period)."""
    _check_columns(df, ['Mes', 'Faturamento'])
    return (
        df.groupby('Mes')['Faturamento']
        .sum()
    )


def faturamento_por_provincia(df: pd.DataFrame) -> pd.Series:
    """Calcula faturamento total por província, ordenado decrescentemente."""
    _check_columns(df, ['Provincia', 'Faturamento'])
    return (
        df.groupby('Provincia')['Faturamento']
        .sum()
        .sort_values(ascending=False)
    )


def faturamento_por_categoria(df: pd.DataFrame) -> pd.Series:
    """Calcula faturamento total por categoria de produto, ordenado decrescentemente."""
    _check_columns(df, ['Categoria', 'Faturamento'])
    return (
        df.groupby('Categoria')['Faturamento']
        .sum()
        .sort_values(ascending=False)
    )
