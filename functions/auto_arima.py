import pandas as pd
import plotly.express as px
from statsforecast.models import AutoARIMA

df = pd.read_csv("coffes_sales.csv")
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




