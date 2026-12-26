"""Funções usadas em todos os notebooks do projeto."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import requests

# Pastas do projeto (este arquivo está em "notebooks", então ".parent.parent" é a pasta principal)
PROJETO = Path(__file__).resolve().parent.parent
BRUTOS = PROJETO / "dados" / "brutos"
TRATADOS = PROJETO / "dados" / "tratados"
GRAFICOS = PROJETO / "graficos"

AZUL = "#2a78d6"
LARANJA = "#eb6834"

plt.rcParams.update({
    "figure.figsize": (10, 4.2), "axes.grid": True, "axes.grid.axis": "y", "grid.color": "#e4e4e1",
    "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titleweight": "bold", "axes.titlelocation": "left",
})


def baixar_json(url, nome_arquivo):
    """Baixa um JSON e guarda uma cópia em dados/brutos. Se a cópia já existe, usa a cópia."""
    arquivo = BRUTOS / nome_arquivo
    if arquivo.exists():
        return json.loads(arquivo.read_text(encoding="utf-8"))
    resposta = requests.get(url, timeout=120)
    resposta.raise_for_status()          # para com erro se a fonte não respondeu direito
    dados = resposta.json()
    arquivo.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
    return dados


def ler_banco_central(codigo, nome_arquivo):
    """Lê uma série mensal do Banco Central (SGS). Devolve as colunas data e valor, ainda como texto."""
    url = (f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
           "?formato=json&dataInicial=01/01/2002&dataFinal=31/12/2025")
    return pd.DataFrame(baixar_json(url, nome_arquivo))


def ler_sidra(caminho, nome_arquivo):
    """Lê uma tabela do IBGE (Sidra). A primeira linha da resposta traz os nomes das colunas."""
    dados = baixar_json("https://apisidra.ibge.gov.br/values/" + caminho, nome_arquivo)
    tabela = pd.DataFrame(dados[1:])
    return tabela.rename(columns=dados[0])


def fundo_governos(eixo, inicio=2002):
    """Pinta o fundo do gráfico com os governos. O eixo x precisa estar em anos (2003.5 = meio de 2003)."""
    governos = pd.read_csv(TRATADOS / "governos.csv")
    for i, g in governos.iterrows():
        if g["fim_calendario"] <= inicio:
            continue
        esquerda = max(g["inicio_calendario"], inicio)
        eixo.axvspan(esquerda, g["fim_calendario"], color="#f0f0ec" if i % 2 == 0 else "white", zorder=0)
        meio = (esquerda + g["fim_calendario"]) / 2
        nome = g["governo"].replace(" ", "\n") if g["fim_calendario"] - esquerda < 3 else g["governo"]
        eixo.text(meio, 1.01, nome, transform=eixo.get_xaxis_transform(), ha="center", va="bottom", fontsize=8, color="#6b6b6b")
    eixo.set_xlim(inicio, 2026)


def comparar_governos(serie, tipo):
    """Compara o último ano antes de cada governo com o último ano completo dele.

    serie: valores com o ANO no índice.
    tipo:  "percentual" (preços, salários) ou "pontos" (taxas que já estão em %).
    """
    governos = pd.read_csv(TRATADOS / "governos.csv")
    linhas = []
    for _, g in governos.iterrows():
        antes = serie.get(g["ano_base"], np.nan)
        depois = serie.get(g["ano_final"], np.nan)
        variacao = (depois / antes - 1) * 100 if tipo == "percentual" else depois - antes
        linhas.append({"governo": g["governo"], "ano_base": g["ano_base"], "ano_final": g["ano_final"],
                       "antes": antes, "depois": depois, "variacao": variacao})
    return pd.DataFrame(linhas).round(2)


def salvar(tabela, nome, fonte, descricoes):
    """Salva a tabela limpa em CSV e registra cada coluna no dicionário de dados."""
    faltando = set(tabela.columns) - set(descricoes)
    if faltando:
        raise ValueError(f"Descreva estas colunas antes de salvar: {faltando}")
    tabela.to_csv(TRATADOS / f"{nome}.csv", index=False, encoding="utf-8")
    novo = pd.DataFrame([{"dataset": nome, "coluna": col, "tipo": str(tabela[col].dtype),
                          "descricao": descricoes[col], "fonte": fonte} for col in tabela.columns])
    arquivo = TRATADOS / "dicionario_dados.csv"
    if arquivo.exists():
        antigo = pd.read_csv(arquivo)
        novo = pd.concat([antigo[antigo["dataset"] != nome], novo])
    novo.to_csv(arquivo, index=False, encoding="utf-8")
    print(f"Salvo: {nome}.csv com {len(tabela):,} linhas e {len(tabela.columns)} colunas")
