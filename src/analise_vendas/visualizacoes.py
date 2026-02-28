import os
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter


sns.set_style("whitegrid")


def formatar_mzn(valor, pos):
    return f"MZN {valor:,.0f}"


def salvar_grafico(nome_arquivo: str, output_dir: str = "outputs") -> None:
    """Grava a figura atual em um diretório de saída.

    O diretório é criado caso não exista.
    """
    os.makedirs(output_dir, exist_ok=True)
    plt.tight_layout()
    path = os.path.join(output_dir, f"{nome_arquivo}.png")
    plt.savefig(path)
    plt.close()


def plot_top_produtos(dados):
    plt.figure(figsize=(10, 5))
    dados.head(10).plot(kind='barh')
    plt.title("Top 10 Produtos Mais Vendidos")
    plt.xlabel("Quantidade Vendida")
    salvar_grafico("top_produtos")


def plot_faturamento_mensal(dados):
    plt.figure(figsize=(10, 5))
    dados.plot(marker='o')
    plt.title("Evolucao do Faturamento Mensal")
    plt.ylabel("Faturamento (MZN)")
    salvar_grafico("faturamento_mensal")


def plot_faturamento_categoria(dados):
    fig, ax = plt.subplots(figsize=(10, 5))

    formatter = FuncFormatter(formatar_mzn)
    ax.yaxis.set_major_formatter(formatter)

    dados.plot(kind='bar', ax=ax)
    plt.title("Faturamento por Categoria")
    salvar_grafico("faturamento_categoria")
