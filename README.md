# Economia e governos no Brasil, 2002 a 2025

Estudo de ciência de dados, feito para um curso de graduação, sobre o que mudou nos preços, na renda, no emprego e na pobreza durante cada governo federal.

> **Leia antes de concluir qualquer coisa.** Os números mostram o que mudou *durante* cada governo. Eles não provam que a mudança aconteceu *por causa* do governo. Crises externas, pandemia, juros, Congresso e decisões anteriores também pesam.

![Pobreza e extrema pobreza no Brasil](graficos/05_pobreza.png)

## Sumário

- [Perguntas do estudo](#perguntas-do-estudo)
- [Como rodar](#como-rodar)
- [Estrutura de pastas](#estrutura-de-pastas)
- [Notebooks e fontes](#notebooks-e-fontes)
- [Como comparamos os governos](#como-comparamos-os-governos)
- [Dicionário de dados](#dicionário-de-dados)
- [Limites dos dados](#limites-dos-dados)
- [Etapas do projeto](#etapas-do-projeto)
- [Uso em aula](#uso-em-aula)
- [Licença e uso dos dados](#licença-e-uso-dos-dados)

## Perguntas do estudo

1. Quais indicadores melhoraram e quais pioraram em cada governo?
2. O salário mínimo e a renda subiram mais ou menos que os preços?
3. Qual era o percentual de pobreza no início e no fim de cada governo?
4. Quantas admissões, demissões e vagas houve, por setor, cidade, estado e região?
5. Quantas empresas abriram e fecharam, e de que tipo?
6. Quais regiões ganharam e quais ficaram para trás?

As perguntas 4 e 5 dependem de bases que ainda serão incluídas. Veja [Etapas do projeto](#etapas-do-projeto).

## Como rodar

Você precisa de Python 3.10 ou mais novo, do VS Code com as extensões **Python** e **Jupyter**, e de internet na primeira execução.

**1. Baixe o projeto** em *Code > Download ZIP*, descompacte e abra a pasta inteira no VS Code.

**2. Crie o ambiente e instale as bibliotecas** no terminal do VS Code.

Linux ou Mac:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

No Ubuntu e no Lubuntu, se o primeiro comando falhar, rode antes `sudo apt install python3-venv`.

Windows:

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

**3. Escolha o kernel.** Abra `notebooks/00_comece_aqui.ipynb`, clique em *Selecionar Kernel* e escolha `.venv`.

**4. Rode os notebooks na ordem dos números.** Alguns usam o resultado dos anteriores.

Na segunda execução, os notebooks usam as cópias em `dados/brutos` e não acessam a internet. Para atualizar uma base, apague o arquivo bruto dela.

### Problemas comuns

| Mensagem ou sintoma | Solução |
| --- | --- |
| `requires the ipykernel package` | O VS Code está usando o Python do sistema. Troque o kernel para `.venv` |
| `No module named 'apoio'` | Abra o notebook pela pasta `notebooks`, sem mover o arquivo de lugar |
| `FileNotFoundError: governos.csv` | Rode primeiro o notebook 00 |
| Erro ao gravar em `dados/brutos` | Confira se a pasta existe; se não, crie |
| Erro de conexão ou tempo esgotado | O site da fonte pode estar fora do ar. Tente mais tarde |

## Estrutura de pastas

```
economia-governos-brasil/
├── README.md
├── requirements.txt        bibliotecas usadas
├── notebooks/
│   ├── apoio.py            funções comuns a todos os notebooks
│   ├── 00_comece_aqui.ipynb
│   ├── 01 a 08             um notebook por base
│   └── 90                  inventário e análise preliminar
├── dados/
│   ├── brutos/             dados como vieram da fonte (não vão para o GitHub)
│   └── tratados/           tabelas limpas e dicionario_dados.csv
└── graficos/               imagens geradas pelos notebooks
```

## Notebooks e fontes

Todos seguem o mesmo roteiro: **capturar, conhecer, limpar, conferir, visualizar, comparar governos** (quando se aplica) **e salvar**.

| Notebook | Fonte | Período | Arquivo gerado |
| --- | --- | --- | --- |
| 00 Comece aqui | Elaboração própria | 2003 a 2025 | `governos.csv` |
| 01 Inflação | IBGE, Sidra 1736 e 1737 | 2001 a 2025, mensal | `inflacao.csv` |
| 02 Salário mínimo | Banco Central, SGS 1619 | 2002 a 2025, mensal | `salario_minimo.csv` |
| 03 Cesta básica | Dieese, pelo Banco Central, SGS 7493 | 2002 a 2025, mensal, só São Paulo | `cesta_basica_sp.csv` |
| 04 Desemprego e renda | IBGE, Sidra 4099, 5436 e 6390 | 2012 a 2025, trimestral | `desemprego_renda.csv` |
| 05 Pobreza e desigualdade | Banco Mundial e IBGE | 2002 a 2025, anual | `pobreza.csv` |
| 06 Juros, câmbio e dívida | Banco Central, SGS 4189, 3698 e 13762 | 2002 a 2025, mensal | `juros_cambio_divida.csv` |
| 07 População | IBGE, Sidra 6579 | 2002 a 2025, anual, por município | `populacao_municipios.csv` |
| 08 PIB dos municípios | IBGE, Sidra 5938 | 2002 a 2023, anual, por município | `pib_municipios.csv` |
| 90 Inventário e análise preliminar | Resultados dos notebooks 01 a 05 | 2002 a 2025 | `placar_preliminar.csv` |

O notebook 90 reúne os resultados dos anteriores. Rode-o por último.

## Como comparamos os governos

A regra é a mesma para todos: o **último ano antes** do governo contra o **último ano completo** dele.

| Governo | Período | Ano-base | Ano final |
| --- | --- | --- | --- |
| Lula 1 | 2003 a 2006 | 2002 | 2006 |
| Lula 2 | 2007 a 2010 | 2006 | 2010 |
| Dilma 1 | 2011 a 2014 | 2010 | 2014 |
| Dilma 2 | 2015 a maio de 2016 | 2014 | 2015 |
| Temer | maio de 2016 a 2018 | 2015 | 2018 |
| Bolsonaro | 2019 a 2022 | 2018 | 2022 |
| Lula 3 | 2023 em diante | 2022 | 2025 |

- **2016 teve dois presidentes.** Usar 2016 como ano-base de Temer muda alguns resultados, e vale testar.
- **Taxas** (desemprego, pobreza) são comparadas em pontos percentuais. **Valores** (salário, renda), em variação percentual.
- **Não há nota única por presidente.** Escolher o peso de cada indicador já seria uma opinião.

## Dicionário de dados

O arquivo `dados/tratados/dicionario_dados.csv` é gerado pelos notebooks e traz o tipo e a fonte de cada coluna. As tabelas se ligam por `ano`, `mes`, `uf` e `id_municipio` (código do IBGE com 7 dígitos).

<details>
<summary>Ver todas as colunas</summary>

**governos.csv**

| Coluna | Descrição |
| --- | --- |
| `governo` | Nome do período de governo |
| `inicio_calendario`, `fim_calendario` | Início e fim em ano decimal, usados nos gráficos |
| `ano_base` | Último ano antes do governo |
| `ano_final` | Último ano completo do governo dentro do estudo |

**inflacao.csv**

| Coluna | Descrição |
| --- | --- |
| `ano`, `mes` | Ano e mês |
| `inpc_indice`, `ipca_indice` | Números-índice do INPC e do IPCA |
| `inpc_12m`, `ipca_12m` | Inflação acumulada em 12 meses, em % |

**salario_minimo.csv**

| Coluna | Descrição |
| --- | --- |
| `ano`, `mes` | Ano e mês |
| `salario_nominal` | Valor da época, em R$ |
| `salario_real` | Valor em R$ de dezembro de 2025, corrigido pelo INPC |

**cesta_basica_sp.csv**

| Coluna | Descrição |
| --- | --- |
| `ano`, `mes` | Ano e mês |
| `preco_cesta` | Preço da cesta em São Paulo, em R$ da época |
| `cestas_por_salario` | Quantas cestas um salário mínimo compra |
| `origem` | `publicado` (veio na série) ou `calculado` (obtido de boletim do Dieese) |

**desemprego_renda.csv**

| Coluna | Descrição |
| --- | --- |
| `local` | Brasil ou nome do estado |
| `ano`, `trimestre` | Ano e trimestre |
| `taxa_desemprego` | % da força de trabalho sem emprego |
| `renda_real` | Renda média mensal real do trabalho principal, em R$ |
| `renda_todos_trabalhos` | Renda média mensal real de todos os trabalhos, em R$ (só Brasil) |

**pobreza.csv**

| Coluna | Descrição |
| --- | --- |
| `ano` | Ano |
| `pobreza_bm`, `pobreza_ibge` | % da população com menos de US$ 8,30 por dia |
| `extrema_pobreza_bm`, `extrema_pobreza_ibge` | % da população com menos de US$ 3,00 por dia |
| `gini_bm` | Índice de Gini, de 0 a 100 (maior = mais desigual) |

O final `_bm` indica Banco Mundial. As linhas em dólar usam paridade de poder de compra.

**juros_cambio_divida.csv**

| Coluna | Descrição |
| --- | --- |
| `ano`, `mes` | Ano e mês |
| `selic` | Taxa Selic, em % ao ano |
| `dolar` | Preço médio do dólar no mês, em R$ |
| `divida_bruta_pib` | Dívida bruta do governo geral, em % do PIB |

**populacao_municipios.csv**

| Coluna | Descrição |
| --- | --- |
| `id_municipio`, `municipio`, `uf`, `regiao` | Identificação do município |
| `ano` | Ano |
| `populacao` | Número de moradores |
| `situacao` | `estimativa IBGE` (publicado) ou `interpolado` (calculado neste projeto) |

**pib_municipios.csv**

| Coluna | Descrição |
| --- | --- |
| `id_municipio`, `municipio`, `uf`, `regiao`, `ano`, `populacao` | Iguais às da tabela de população |
| `pib_nominal` | PIB em R$ da época |
| `pib_real` | PIB em R$ de 2023, corrigido pelo IPCA médio (aproximação) |
| `pib_real_por_habitante` | `pib_real` dividido pela população |

**placar_preliminar.csv**

| Coluna | Descrição |
| --- | --- |
| `indicador`, `governo` | Indicador e período de governo |
| `resultado` | Situação (melhorou, piorou, estável ou sem dado) e variação |

</details>

## Limites dos dados

- **Pobreza, duas fontes:** Banco Mundial e IBGE têm níveis diferentes. Compare tendências e nunca misture as séries.
- **Pobreza em 2020 e 2021:** a pesquisa registrou menos beneficiários do Auxílio Emergencial do que o programa atendeu. O Banco Mundial [corrigiu essa falha](https://documents1.worldbank.org/curated/en/099815204132219104/pdf/IDU0cdb267100a24104a010b1ab03dd511e0d135.pdf), e por isso mostra uma queda maior em 2020. Mostre sempre as duas séries.
- **Pobreza antes e depois de 2012:** a pesquisa de origem mudou. Também não há dado de 2010.
- **Pobreza do IBGE:** os valores foram digitados a partir do gráfico da [Síntese de Indicadores Sociais 2026](https://agenciadenoticias.ibge.gov.br/media/com_mediaibge/arquivos/adce879043286d782acad17f5b6c8266.pdf). Parte foi conferida; falta a conferência completa com a planilha oficial.
- **Desemprego e renda:** a série começa em 2012 e não cobre Lula 1, Lula 2 nem o ano-base de Dilma 1.
- **Renda na pandemia:** a tabela do trabalho principal não traz valores do 2º trimestre de 2020 ao 1º de 2022. Para o Brasil, usamos a renda de todos os trabalhos, em coluna separada.
- **Cesta básica:** vale só para a cidade de São Paulo. O valor de dezembro de 2025 pode ter sido calculado; veja a coluna `origem`.
- **População:** 2007, 2010, 2022 e 2023 foram calculados entre os anos vizinhos. A queda depois de 2021 vem da correção feita com o Censo 2022, não de saída de moradores.
- **PIB real dos municípios:** é uma aproximação para comparar cidades, não o crescimento oficial do PIB.

## Etapas do projeto

- [x] Planejamento: perguntas, período, bases e método
- [x] Escrita dos notebooks das bases leves (00 a 08)
- [ ] Execução e revisão dos notebooks 00 a 08 com dados reais
- [ ] Emprego formal: RAIS, Caged antigo e Novo Caged
- [ ] Empresas: CNPJ, da Receita Federal
- [ ] Bolsa Família e Auxílio Brasil
- [ ] Pobreza e renda por estado, com microdados da PNAD
- [ ] PIB nacional e preços de commodities
- [ ] Dataset único, com nomes e códigos padronizados
- [ ] Estudo completo, respondendo às seis perguntas
- [ ] Publicação no Kaggle
- [ ] Dashboards

Governadores e prefeitos ficam para uma segunda fase.

## Uso em aula

Cada notebook termina com perguntas para discussão. O código usa pandas, numpy e matplotlib, com comentários em português. As funções repetidas ficam em `notebooks/apoio.py`.

Um roteiro possível:

| Tema da aula | Notebooks |
| --- | --- |
| Valor nominal e valor real | 01 e 02 |
| Um mesmo fato, duas medidas | 02 e 03 |
| Quando a média engana | 04 |
| Fontes que discordam | 05 |
| Dados que faltam e como completar | 07 |

## Licença e uso dos dados

Este repositório ainda não tem uma licença definida. Os dados pertencem às instituições que os produzem: IBGE, Banco Central, Banco Mundial e Dieese. Cite a fonte original ao usar qualquer tabela e consulte as regras de cada instituição antes de republicar.
