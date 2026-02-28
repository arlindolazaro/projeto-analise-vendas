import pandas as pd


def engenharia_atributos(df: pd.DataFrame) -> pd.DataFrame:
    """Aplica transformações de engenharia de atributos ao DataFrame.

    A função espera que o DataFrame contenha ao menos as colunas
    ``Data_Pedido``, ``Preco_Unitario`` e ``Quantidade``. Retorna uma
    cópia modificada com colunas ``Faturamento`` e ``Mes``.
    """

    required = ['Data_Pedido', 'Preco_Unitario', 'Quantidade']
    missing = set(required) - set(df.columns)
    if missing:
        raise ValueError(f"Colunas faltando para engenharia: {missing}")

    df = df.copy()
    df['Data_Pedido'] = pd.to_datetime(df['Data_Pedido'])
    df['Faturamento'] = df['Preco_Unitario'] * df['Quantidade']
    df['Mes'] = df['Data_Pedido'].dt.to_period('M')
    return df
