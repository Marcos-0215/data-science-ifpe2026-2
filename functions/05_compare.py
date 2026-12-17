import pandas as pd
import plotly.express as px
from statsforecast.models import AutoARIMA, AutoETS


# Lendo as vendas da cafeteria
df = pd.read_csv("../data/coffes_sales.csv")
df["data"] = pd.to_datetime(df['data'])
df = df.sort_values("data")
#print(df.head)


vendas = df["vendas"]
arima = AutoARIMA(season_length=7)
ets = AutoETS(season_length=7)
arima.fit(vendas)
ets.fit(vendas)



# %% 4. Prever os próximos 7 dias com cada modelo
futuro = pd.DataFrame({
    "data": pd.date_range(df["data"].max() + pd.Timedelta(days=1), periods=7),
    "auto_arima": arima.predict(h=7)["mean"],
    "auto_ets": ets.predict(h=7)["mean"],
})

# %% 5. Mostrar as vendas e as duas previsões no mesmo gráfico
fig = px.line(
    df, x="data", y="vendas",
    title="Vendas da cafeteria e previsões dos próximos 7 dias",
    labels={"data": "Data", "vendas": "Unidades vendidas"},
)
fig.update_traces(name="Vendas reais", showlegend=True, line_color="royalblue")
fig.add_scatter(
    x=futuro["data"], y=futuro["auto_arima"],
    mode="lines+markers", name="Previsão Auto ARIMA",
    line=dict(color="darkorange"),
)
fig.add_scatter(
    x=futuro["data"], y=futuro["auto_ets"],
    mode="lines+markers", name="Previsão Auto ETS",
    line=dict(color="seagreen"),
)

fig.show()
#fig.write_html("previsao.html")

