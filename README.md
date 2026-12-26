# Economia e governos no Brasil, 2002 a 2025

Estudo de ciência de dados para um curso de graduação. Pergunta central: o que mudou no emprego, na renda, nos preços e na pobreza em cada governo?

## Preparar o ambiente no VS Code
1. Instale o [Python](https://www.python.org/downloads/) 3.10 ou mais novo e as extensões **Python** e **Jupyter** do VS Code.
2. Abra esta pasta no VS Code (*Arquivo > Abrir Pasta*).
3. No terminal do VS Code, crie o ambiente e instale as bibliotecas:

   Windows:
   ```
   python -m venv .venv
   .venv\Scripts\python -m pip install -r requirements.txt
   ```
   Mac ou Linux:
   ```
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   ```
4. Abra `notebooks/00_comece_aqui.ipynb`, clique em *Selecionar Kernel* e escolha `.venv`.
5. Rode os notebooks **na ordem dos números**. Alguns usam o resultado dos anteriores.

## Pastas
| Pasta | O que guarda |
| --- | --- |
| `notebooks` | Um notebook por base, mais o arquivo `apoio.py` |
| `dados/brutos` | Dados exatamente como vieram da fonte. Nunca edite |
| `dados/tratados` | Dados limpos, prontos para análise, e o dicionário de dados |
| `graficos` | Imagens geradas |

## Notebooks prontos
| Notebook | Fonte |
| --- | --- |
| 00 Comece aqui | Governos e regra de comparação |
| 01 Inflação | IBGE |
| 02 Salário mínimo | Banco Central |
| 03 Cesta básica | Dieese, pelo Banco Central |
| 04 Desemprego e renda | IBGE |
| 05 Pobreza e desigualdade | Banco Mundial e IBGE |
| 06 Juros, câmbio e dívida | Banco Central |
| 07 População | IBGE |
| 08 PIB dos municípios | IBGE |

Na segunda execução, os notebooks usam os arquivos de `dados/brutos` e não acessam a internet. Para atualizar uma base, apague o arquivo bruto dela.
