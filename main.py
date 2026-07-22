# %% [markdown]
# # Análise de Incêndios no Brasil (1997–2017)
# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import plotly.express as px
import warnings

warnings.filterwarnings("ignore")

# Tema visual único para todo o notebook (evita misturar estilos)
sns.set_theme(style="whitegrid", font_scale=1.05)
COR_PRINCIPAL = "#e63946"
PALETA_SEQUENCIAL = "rocket"

ORDEM_MESES = [
    "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
    "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
]

# %% [markdown]
# ## 1. Carga e inspeção dos dados

# %%
def carregar_dados(caminho: str) -> pd.DataFrame:
    """Carrega o CSV e faz checagens básicas de sanidade."""
    df = pd.read_csv(caminho, encoding="latin-1")
    df.columns = [c.strip() for c in df.columns]
    return df


Base_Dados = carregar_dados("Dados_Indendio.csv")

print("Formato:", Base_Dados.shape)
print(Base_Dados.head())

# %%
print(Base_Dados.info())

# %%
print(Base_Dados.describe())

# %%
print(Base_Dados.nunique())

# %% [markdown]
# ## 2. Qualidade dos dados (valores nulos)

# %%
def plot_percentual_nulos(df: pd.DataFrame):
    nulos = (df.isnull().mean() * 100).sort_values(ascending=False)
    nulos = nulos[nulos > 0]

    if nulos.empty:
        print("Nenhum valor nulo encontrado na base.")
        return

    plt.figure(figsize=(10, 4))
    plt.bar(nulos.index, nulos.values, color=COR_PRINCIPAL)
    plt.title("Percentual de valores nulos por coluna", loc="left", fontsize=14, fontweight="bold")
    plt.ylabel("% de nulos")
    plt.xticks(rotation=45, ha="right")
    sns.despine()
    plt.tight_layout()
    plt.show()


plot_percentual_nulos(Base_Dados)

# %% [markdown]
# ## 3. Evolução anual de incêndios

# %%
def plot_total_por_ano(df: pd.DataFrame):
    dados = df.groupby("year")["number"].sum().reset_index()

    plt.figure(figsize=(12, 5))
    ax = sns.lineplot(data=dados, x="year", y="number", marker="o",
                       lw=2.5, color=COR_PRINCIPAL)
    plt.fill_between(dados["year"], dados["number"], alpha=0.15, color=COR_PRINCIPAL)

    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))

    plt.title("Total de incêndios no Brasil (1997–2017)", loc="left", fontsize=14, fontweight="bold")
    plt.xlabel("Ano")
    plt.ylabel("Quantidade de incêndios")
    sns.despine()
    plt.tight_layout()
    plt.show()

    return dados


Queimadas_Por_Ano = plot_total_por_ano(Base_Dados)

# %% [markdown]
# ## 4. Sazonalidade mensal

# %%
def plot_distribuicao_mensal(df: pd.DataFrame):
    dados = df.groupby(["year", "month"])["number"].sum().reset_index()

    plt.figure(figsize=(12, 5))
    sns.boxplot(
        data=dados, x="month", y="number", hue="month",
        order=ORDEM_MESES, palette=PALETA_SEQUENCIAL,
        saturation=1, width=0.85, linewidth=1.5, legend=False
    )
    plt.title("Distribuição de incêndios por mês (1997–2017)", loc="left", fontsize=14, fontweight="bold")
    plt.xlabel("Mês")
    plt.ylabel("Número de incêndios")
    plt.xticks(rotation=45, ha="right")
    sns.despine()
    plt.tight_layout()
    plt.show()

    return dados


Queimadas_Por_Ano_Mes = plot_distribuicao_mensal(Base_Dados)

# %% [markdown]
# ## 5. Ranking de estados

# %%
def plot_ranking_estados(df: pd.DataFrame, destaque_top: int = 5):
    dados = (
        df.groupby("state")["number"].sum()
        .reset_index()
        .sort_values("number", ascending=False)
        .reset_index(drop=True)
    )

    cores = [COR_PRINCIPAL if i < destaque_top else "#f4a09c" for i in range(len(dados))]

    plt.figure(figsize=(10, 10))
    plt.barh(dados["state"], dados["number"], color=cores)
    plt.gca().invert_yaxis()  # maior valor no topo
    plt.title("Estados com maior número de incêndios", loc="left", fontsize=14, fontweight="bold")
    plt.xlabel("Quantidade de incêndios")
    sns.despine()
    plt.tight_layout()
    plt.show()

    return dados


Queimadas_Por_Estado = plot_ranking_estados(Base_Dados)

# %% [markdown]
# ## 6. Evolução temporal do Top 10

# %%
def plot_top_estados_evolucao(df: pd.DataFrame, ranking: pd.DataFrame, top_n: int = 10):
    top_estados = ranking["state"].head(top_n).values
    palette = sns.color_palette(PALETA_SEQUENCIAL, n_colors=top_n)

    plt.figure(figsize=(12, 6))
    for cor, estado in zip(palette, top_estados):
        filtro = df.loc[df["state"] == estado]
        serie = filtro.groupby("year")["number"].sum().reset_index()
        sns.lineplot(data=serie, x="year", y="number", lw=2, color=cor, label=estado)

    plt.title(f"Top {top_n} estados com mais incêndios — evolução anual", loc="left", fontsize=14, fontweight="bold")
    plt.xlabel("Ano")
    plt.ylabel("Número de incêndios")
    plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left", title="Estado")
    sns.despine()
    plt.tight_layout()
    plt.show()

    return top_estados


Lista_Top_10 = plot_top_estados_evolucao(Base_Dados, Queimadas_Por_Estado)

# %% [markdown]
# ## 7. Mapa de densidade geográfica
#
# **Atenção:** as coordenadas abaixo foram inseridas manualmente e precisam
# bater exatamente com a ordem alfabética dos estados vindos do groupby.
# Se a base tiver estados diferentes dos originais, essas listas quebram
# silenciosamente (deslocamento entre estado e coordenada). O ideal é
# usar um dicionário nome→(lat, lon) explícito, como abaixo.

# %%
COORDENADAS_ESTADOS = {
    "Acre": (-8.77, -70.55),
    "Alagoas": (-9.71, -35.73),
    "Amapa": (1.41, -51.77),
    "Amazonas": (-3.07, -61.66),
    "Bahia": (-12.96, -38.51),
    "Ceara": (-3.71, -38.54),
    "Distrito Federal": (-15.83, -47.86),
    "Espirito Santo": (-19.19, -40.34),
    "Goias": (-16.64, -49.31),
    "Maranhao": (-2.55, -44.30),
    "Mato Grosso": (-12.64, -55.42),
    "Minas Gerais": (-18.10, -44.38),
    "Paraiba": (-7.06, -35.55),
    "Para": (-5.53, -52.29),
    "Pernambuco": (-8.28, -35.07),
    "Piau": (-8.28, -43.68),
    "Rio de Janeiro": (-22.84, -43.15),
    "Rondonia": (-11.22, -62.80),
    "Roraima": (1.89, -61.22),
    "Santa Catarina": (-27.33, -49.44),
    "Sao Paulo": (-23.55, -46.64),
    "Sergipe": (-10.90, -37.07),
    "Tocantins": (-10.25, -48.25),
}


def montar_dataframe_geografico(ranking: pd.DataFrame, coordenadas: dict) -> pd.DataFrame:
    dados = ranking.copy()
    dados["Latitude"] = dados["state"].map(lambda s: coordenadas.get(s, (None, None))[0])
    dados["Longitude"] = dados["state"].map(lambda s: coordenadas.get(s, (None, None))[1])

    sem_coordenada = dados[dados["Latitude"].isnull()]["state"].tolist()
    if sem_coordenada:
        print(f"Aviso: estados sem coordenada cadastrada (removidos do mapa): {sem_coordenada}")

    return dados.dropna(subset=["Latitude", "Longitude"])


Analise_Geografica = montar_dataframe_geografico(Queimadas_Por_Estado, COORDENADAS_ESTADOS)
Analise_Geografica = Analise_Geografica.rename(columns={"state": "Estados", "number": "Incêndios"})

# %%
def plot_mapa_densidade(df: pd.DataFrame):
    fig = px.density_mapbox(
        df,
        lat="Latitude",
        lon="Longitude",
        z="Incêndios",
        hover_name="Estados",
        radius=35,
        center=dict(lat=-14.2, lon=-51.9),
        zoom=3.3,
        mapbox_style="open-street-map",
        color_continuous_scale="YlOrRd",
        title="Densidade de incêndios por estado (Brasil)"
    )
    fig.update_layout(margin=dict(l=0, r=0, t=40, b=0))
    fig.show()


plot_mapa_densidade(Analise_Geografica)