import pandas as pd
import plotly.express as px
from statsforecast.models import AutoARIMA

df = pd.read_csv("../data/coffes_sales.csv")
df["data"] = pd.to_datetime(df['data'])
df = df.sort_values("data")
print(df.head)

dias = 7
treino = df.iloc[:-dias]
teste = df.iloc[-dias:].copy()
print("Dias no treino:", len(treino))
print("Dias no teste:", len(teste))


modelo = AutoARIMA(season_length=7)
modelo.fit(treino["vendas"].to_numpy(dtype=float))


previsao = modelo.predict(h=dias)
teste["previsao"] = previsao["mean"]
print(teste.round(1))


fig = px.line(
    teste, x="data",
    y=["vendas", "previsao"],
    markers=True,
    title="Últimos 7 dias: vendas reais e previsão",
    labels={"data": "Data", "value": "Unidades vendidas", "variable":"Série"},
)
fig,show()


futuro = pd.DataFrame({
    "data": pd.date_range(df["data"].max() + pd.Timedelta(days=1), periods=7),
    "previsao": modelo.predict(h=7)["mean"],
})



fig_final = px.line(
    df, x="data", y="vendas",
    title="Vendas da cafeteria e previsão dos próximos 7 dias",
    labels={"data": "Data", "vendas": "Unidades vendidas"},
)
fig_final.update_traces(name="Vendas reais", showlegend=True, line_color="royalblue")
fig_final.add_scatter(
    x=futuro["data"], y=futuro["previsao"],
    mode="lines+markers", name="Previsão Auto ARIMA",
    line=dict(color="darkorange"),
)
fig_final.show()



'''
ORIGINAL

# Aula 3 — Nossa primeira previsão com Auto ARIMA
# Execute em ordem, usando a pasta desta aula como diretório de trabalho.

# %% 1. Importar as ferramentas
import pandas as pd
import plotly.express as px
from statsforecast.models import AutoARIMA

# %% 2. Ler as vendas da cafeteria
df = pd.read_csv("vendas_cafeteria.csv") # coffee_sales.csv
df["data"] = pd.to_datetime(df["data"])
df = df.sort_values("data")
print(df.head())

# %% 3. Esconder os últimos 7 dias para conferir a previsão
# Treino = passado que o modelo pode ver.
# Teste = dias que escondemos para conferir se ele prevê bem.
# Não sorteamos as linhas: a ordem do tempo importa!
dias = 7
treino = df.iloc[:-dias]
teste = df.iloc[-dias:].copy()
print("Dias no treino:", len(treino))
print("Dias no teste:", len(teste))

# %% 4. Treinar o Auto ARIMA
# Ele procura automaticamente uma configuração de ARIMA.
# season_length=7: o padrão pode se repetir a cada 7 dias (uma semana).
# Usamos vendas originais: o modelo cuida das diferenças necessárias.
modelo = AutoARIMA(season_length=7)
modelo.fit(treino["vendas"]) # .to_numpy(dtype=float)

# %% 5. Prever os dias que escondemos
# h = quantidade de próximos dias a prever.
# "mean" contém as previsões do modelo.
previsao = modelo.predict(h=dias)
teste["previsao"] = previsao["mean"]
print(teste.round(1))

# %% 6. Comparar previsão e vendas reais
fig = px.line(
    teste, x="data", 
    y=["vendas", "previsao"], 
    markers=True,
    title="Últimos 7 dias: vendas reais e previsão",
    labels={"data": "Data", "value": "Unidades vendidas", "variable": "Série"},
)
fig.show()

# %% 7. Medir o erro em unidades vendidas
# abs() deixa as diferenças positivas; mean() calcula a média.
# Esse erro médio absoluto é chamado de MAE.
erro = (teste["vendas"] - teste["previsao"]).abs().mean()
print(f"O erro médio foi de {erro:.1f} unidades vendidas por dia.")

# Para conversar:
# 1. Em quais dias a previsão ficou acima das vendas reais?
# 2. Esse erro seria aceitável para a cafeteria? Por quê?
# 3. Por que escondemos os últimos dias antes de treinar?
# Auto não significa perfeito: precisamos conferir o resultado!

# %% 8. Extra opcional: prever uma semana realmente futura
# Depois da avaliação, usamos todo o histórico disponível.
# modelo_futuro = AutoARIMA(season_length=7)
modelo.fit(df["vendas"])
futuro = pd.DataFrame({
    "data": pd.date_range(df["data"].max() + pd.Timedelta(days=1), periods=7),
    "previsao": modelo.predict(h=7)["mean"],
})
print(futuro.round(1))
# Ainda não temos as vendas desses dias: não podemos calcular seu erro agora.

# %% 9. Mostrar a série original e a previsão futura no mesmo gráfico
# Azul = vendas observadas. Laranja = previsão dos próximos 7 dias.
fig_final = px.line(
    df, x="data", y="vendas",
    title="Vendas da cafeteria e previsão dos próximos 7 dias",
    labels={"data": "Data", "vendas": "Unidades vendidas"},
)
fig_final.update_traces(name="Vendas reais", showlegend=True, line_color="royalblue")
fig_final.add_scatter(
    x=futuro["data"], y=futuro["previsao"],
    mode="lines+markers", name="Previsão Auto ARIMA",
    line=dict(color="darkorange"),
)
fig_final.show()


'''