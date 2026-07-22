# Análise de Incêndios Florestais no Brasil (1998–2017)

Análise exploratória de dados sobre a ocorrência de incêndios florestais no Brasil, com base em registros mensais por estado. O projeto cobre carregamento e checagem de qualidade dos dados, evolução temporal, sazonalidade, ranking por estado e visualização geográfica da densidade de ocorrências.

## Objetivo

Entender como os incêndios florestais evoluíram no Brasil ao longo de duas décadas, identificando:

- Tendência anual do número de incêndios
- Padrão de sazonalidade (meses mais críticos)
- Estados mais afetados e sua evolução no tempo
- Distribuição geográfica das ocorrências

## Dados

O dataset (`Dados_Indendio.csv`) contém registros mensais de incêndios por estado brasileiro, com as colunas:

| Coluna   | Descrição                          |
|----------|-------------------------------------|
| `year`   | Ano do registro                    |
| `state`  | Estado brasileiro                  |
| `month`  | Mês (em português)                 |
| `number` | Número de incêndios registrados    |
| `date`   | Data de referência                 |

## Tecnologias

- **Python 3**
- [pandas](https://pandas.pydata.org/) — manipulação de dados
- [numpy](https://numpy.org/) — suporte numérico
- [matplotlib](https://matplotlib.org/) e [seaborn](https://seaborn.pydata.org/) — gráficos estáticos
- [plotly](https://plotly.com/python/) — mapa de densidade interativo

## Como executar

```bash
# criar e ativar um ambiente virtual (opcional, recomendado)
python3 -m venv .venv
source .venv/bin/activate

# instalar dependências
pip install pandas numpy matplotlib seaborn plotly

# rodar a análise
python main.py
```

> O script está estruturado em células (`# %%`), compatível com Jupyter/VS Code Interactive Window, permitindo rodar cada etapa da análise isoladamente.

## Estrutura da análise

1. **Carga e inspeção dos dados** — leitura do CSV e checagens básicas (shape, tipos, estatísticas descritivas)
2. **Qualidade dos dados** — percentual de valores nulos por coluna
3. **Evolução anual** — total de incêndios no Brasil ao longo do tempo
4. **Sazonalidade mensal** — distribuição de incêndios por mês (boxplot)
5. **Ranking de estados** — estados com maior número de incêndios acumulado
6. **Evolução do Top 10** — série temporal dos 10 estados mais afetados
7. **Mapa de densidade geográfica** — visualização interativa por estado

## Resultados

### Evolução anual de incêndios (1997–2017)
![Evolução anual](images/evolucao-anual.png)

### Sazonalidade mensal
![Distribuição por mês](images/por-mes.png)

### Ranking de estados
![Estados com mais incêndios](images/estados.png)

### Evolução do Top 10 estados
![Top 10 estados](images/top-10-estados.png)

### Densidade geográfica
![Mapa de densidade](images/densidade.png)

## Estrutura do projeto

```
incendios_florestais/
├── Dados_Indendio.csv   # base de dados
├── main.py              # script de análise
├── images/               # gráficos gerados pela análise
└── README.md
```

## Autor

Pedro Casseb
