"""Responde perguntas sobre os pedidos e salva os gráficos."""
import matplotlib.pyplot as plt
import pandas as pd

pedidos = pd.read_csv("pedidos.csv")
reprovados = pedidos[pedidos["status"] == "Reprovado"]

# 1. Qual o percentual de reprovação por tipo de cliente?
taxa = pedidos.groupby("tipo_cliente")["status"].apply(
    lambda s: (s == "Reprovado").mean() * 100).round(1)

# 2. Quais os principais motivos de reprovação?
motivos = reprovados["motivo_reprovacao"].value_counts()

# 3. Quantos dias leva a análise, em média?
prazo = pedidos.groupby("tipo_cliente")["dias_analise"].mean().round(1)

print("Total de pedidos:", len(pedidos))
print("\nReprovação (%):\n", taxa)
print("\nMotivos:\n", motivos)
print("\nPrazo médio (dias):\n", prazo)


def salvar_grafico(dados, titulo, arquivo, horizontal=False):
    plt.figure(figsize=(8, 4.5))
    eixo = dados.plot(kind="barh" if horizontal else "bar", color="#2f6f9f", rot=0)
    eixo.bar_label(eixo.containers[0], padding=3)
    eixo.margins(x=0.08, y=0.12)
    if horizontal:
        eixo.invert_yaxis()  # maior valor no topo
    plt.title(titulo)
    plt.xlabel("")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(arquivo, dpi=120)
    plt.close()


salvar_grafico(taxa, "Reprovação por tipo de cliente (%)", "grafico_reprovacao.png")
salvar_grafico(motivos, "Motivos de reprovação (quantidade)", "grafico_motivos.png", True)
salvar_grafico(prazo, "Prazo médio de análise (dias)", "grafico_prazo.png")
