import argparse
import logging
from analise_vendas import (
    gerar_dados_vendas,
    engenharia_atributos,
    top_produtos,
    faturamento_mensal,
    faturamento_por_categoria,
    plot_top_produtos,
    plot_faturamento_mensal,
    plot_faturamento_categoria,
)


def main(num_records: int = 500) -> None:
    logging.info("Gerando dados ficticios...")
    df = gerar_dados_vendas(num_records)

    logging.info("Processando dados...")
    df = engenharia_atributos(df)

    logging.info("Executando analises...")
    top = top_produtos(df)
    mensal = faturamento_mensal(df)
    categoria = faturamento_por_categoria(df)

    logging.info("Gerando visualizacoes...")
    plot_top_produtos(top)
    plot_faturamento_mensal(mensal)
    plot_faturamento_categoria(categoria)

    logging.info("Processo finalizado com sucesso!")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Gera dados ficticios de vendas e cria graficos de analise."
    )
    parser.add_argument("-n", "--num", type=int, default=500,
                        help="número de registros a gerar")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    main(args.num)
