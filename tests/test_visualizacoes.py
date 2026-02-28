import pandas as pd
import os

from analise_vendas.visualizacoes import (
    plot_top_produtos,
    plot_faturamento_mensal,
    plot_faturamento_categoria,
    salvar_grafico,
)


def test_plots_produce_files(tmp_path):
    data = pd.Series([1, 2, 3], index=["a", "b", "c"])
    outdir = tmp_path / "outputs"

    plot_top_produtos(data)
    plot_faturamento_mensal(data)
    plot_faturamento_categoria(data)

    # just ensure salvar_grafico can write to custom directory
    salvar_grafico("teste", output_dir=str(outdir))
    assert os.path.exists(outdir / "teste.png")
