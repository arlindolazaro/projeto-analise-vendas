import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from typing import Optional


def gerar_dados_vendas(
    num_registros: int = 600,
    data_inicial: Optional[datetime] = None,
) -> pd.DataFrame:
    """Gera um DataFrame com dados fictícios de vendas.

    Parameters
    ----------
    num_registros : int
        Quantidade de linhas a criar (default 600).
    data_inicial : datetime, optional
        Data de início para os pedidos (padrão: 1º jan de 2026).

    Returns
    -------
    pandas.DataFrame
        Conjunto de dados com colunas esperadas pelo resto da análise.
    """

    produtos = {
        'Laptop HP': {'categoria': 'Eletronicos', 'preco': 45000},
        'Mouse Logitech': {'categoria': 'Acessorios', 'preco': 1200},
        'Teclado Mecanico': {'categoria': 'Acessorios', 'preco': 3500},
        'Monitor Samsung': {'categoria': 'Eletronicos', 'preco': 18000},
        'Cadeira Escritorio': {'categoria': 'Moveis', 'preco': 15000},
        'SSD 1TB': {'categoria': 'Hardware', 'preco': 8000}
    }

    cidades_provincias = {
        'Maputo': 'Maputo',
        'Matola': 'Maputo',
        'Beira': 'Sofala',
        'Nampula': 'Nampula',
        'Chimoio': 'Manica',
        'Tete': 'Tete'
    }

    lista_produtos = list(produtos.keys())
    lista_cidades = list(cidades_provincias.keys())

    dados = []
    if data_inicial is None:
        data_inicial = datetime(2026, 1, 1)

    for i in range(num_registros):

        produto = random.choice(lista_produtos)
        cidade = random.choice(lista_cidades)
        quantidade = np.random.randint(1, 6)

        dados.append({
            'ID_Pedido': 1000 + i,
            'Data_Pedido': data_inicial + timedelta(days=int(i / 5)),
            'Produto': produto,
            'Categoria': produtos[produto]['categoria'],
            'Preco_Unitario': produtos[produto]['preco'],
            'Quantidade': quantidade,
            'Cidade': cidade,
            'Provincia': cidades_provincias[cidade]
        })

    df = pd.DataFrame(dados)
    return df
