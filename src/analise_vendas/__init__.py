"""Pacote analise_vendas: geração, processamento e visualização de dados de vendas."""

from .gerar_dados import gerar_dados_vendas
from .processamento import engenharia_atributos
from .analises import (
    top_produtos,
    faturamento_mensal,
    faturamento_por_categoria,
    faturamento_por_provincia,
)
from .visualizacoes import (
    plot_top_produtos,
    plot_faturamento_mensal,
    plot_faturamento_categoria,
    salvar_grafico,
)

__all__ = [
    "gerar_dados_vendas",
    "engenharia_atributos",
    "top_produtos",
    "faturamento_mensal",
    "faturamento_por_categoria",
    "faturamento_por_provincia",
    "plot_top_produtos",
    "plot_faturamento_mensal",
    "plot_faturamento_categoria",
    "salvar_grafico",
]
