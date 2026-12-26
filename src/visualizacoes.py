import matplotlib.pyplot as plt
import pandas as pd


def mostrar_grafico_validade(resumo_validade: pd.Series) -> None:
    plt.figure(figsize=(10, 5))
    barras = plt.barh(
        resumo_validade.index,
        resumo_validade.values,
        color=["#E74C3C", "#F39C12", "#299D79"],
        edgecolor="black",
    )

    for barra in barras:
        largura = barra.get_width()
        plt.text(largura + 0.1, barra.get_y() + barra.get_height() / 2,
                 int(largura), va="center")

    plt.title("Controle de Validade dos Treinamentos - SST Analytics",
              fontsize=14, fontweight="bold")
    plt.xlabel("Quantidade de treinamentos")
    plt.ylabel("Situação da validade")
    plt.tight_layout()
    plt.show()


def mostrar_grafico_treinamentos_por_tipo(tipos: pd.Series) -> None:
    plt.figure(figsize=(11, 6))
    barras = plt.barh(
        tipos.index,
        tipos.values,
        color=["#3498DB", "#299D79", "#E5A13A", "#E74C3C", "#9B59B6",
               "#1ABC9C", "#34495E", "#F39C12", "#D35400"],
        edgecolor="black",
    )

    for barra in barras:
        largura = barra.get_width()
        plt.text(largura + 0.1, barra.get_y() + barra.get_height() / 2,
                 int(largura), va="center")

    plt.title("Treinamentos por Tipo - SST Analytics", fontsize=14, fontweight="bold")
    plt.xlabel("Quantidade de registros")
    plt.ylabel("Tipo de treinamento")
    plt.tight_layout()
    plt.show()


def mostrar_grafico_troca_epis(resumo_troca: pd.Series) -> None:
    plt.figure(figsize=(10, 5))
    barras = plt.barh(resumo_troca.index, resumo_troca.values,
                      color=["#E74C3C", "#299D79", "#F39C12"], edgecolor="black")

    for barra in barras:
        largura = barra.get_width()
        plt.text(largura + 0.1, barra.get_y() + barra.get_height() / 2,
                 int(largura), va="center")

    plt.title("Controle de Troca de EPIs - SST Analytics", fontsize=14, fontweight="bold")
    plt.xlabel("Quantidade de registros")
    plt.ylabel("Situação da troca")
    plt.tight_layout()
    plt.show()


def mostrar_grafico_epis_por_setor(epis_por_setor: pd.DataFrame) -> None:
    plt.figure(figsize=(9, 5))
    barras = plt.bar(
        epis_por_setor["SETOR_FUNCIONARIO"],
        epis_por_setor["QUANTIDADE"],
        color=["#299D79", "#E5A13A"],
        edgecolor="black",
    )

    for barra in barras:
        altura = barra.get_height()
        plt.text(barra.get_x() + barra.get_width() / 2, altura, int(altura),
                 ha="center", va="bottom")

    plt.title("Distribuição de EPIs por Setor - SST Analytics", fontsize=14, fontweight="bold")
    plt.xlabel("Setor")
    plt.ylabel("Quantidade de equipamentos")
    plt.tight_layout()
    plt.show()


def mostrar_grafico_epis_por_tipo(epis_por_tipo: pd.DataFrame) -> None:
    plt.figure(figsize=(10, 6))
    barras = plt.barh(
        epis_por_tipo["EPI"],
        epis_por_tipo["QUANTIDADE"],
        color="#299D79",
        edgecolor="black",
    )

    for barra in barras:
        largura = barra.get_width()
        plt.text(largura + 0.2, barra.get_y() + barra.get_height() / 2,
                 int(largura), va="center")

    plt.title("Distribuição de EPIs - SST Analytics", fontsize=14, fontweight="bold")
    plt.xlabel("Quantidade entregue")
    plt.ylabel("Tipo de EPI")
    plt.tight_layout()
    plt.show()


def mostrar_grafico_ocorrencias_tipo(ocorrencias_tipo: pd.DataFrame) -> None:
    plt.figure(figsize=(9, 5))
    barras = plt.bar(
        ocorrencias_tipo["TIPO"],
        ocorrencias_tipo["QUANTIDADE"],
        color=["#E74C3C", "#F39C12", "#3498DB"],
        edgecolor="black",
    )

    for barra in barras:
        altura = barra.get_height()
        plt.text(barra.get_x() + barra.get_width() / 2, altura, int(altura),
                 ha="center", va="bottom", fontsize=11)

    plt.title("Ocorrências por Tipo - SST Analytics", fontsize=14, fontweight="bold")
    plt.xlabel("Tipo de ocorrência")
    plt.ylabel("Quantidade")
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.show()


def mostrar_grafico_ocorrencias_setor(ocorrencias_setor: pd.DataFrame) -> None:
    plt.figure(figsize=(9, 5))
    barras = plt.bar(
        ocorrencias_setor["SETOR_FUNCIONARIO"],
        ocorrencias_setor["QUANTIDADE"],
        color=["#16A085", "#F39C12", "#3498DB"],
        edgecolor="black",
    )

    for i, barra in enumerate(barras):
        altura = barra.get_height()
        percentual = ocorrencias_setor.iloc[i]["PERCENTUAL"]
        plt.text(barra.get_x() + barra.get_width() / 2, altura,
                 f"{int(altura)} ({percentual:.1f}%)",
                 ha="center", va="bottom")

    plt.title("Ocorrências por Setor - SST Analytics")
    plt.xlabel("Setor")
    plt.ylabel("Quantidade de ocorrências")
    plt.tight_layout()
    plt.show()
