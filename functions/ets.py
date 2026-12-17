import pandas as pd
import plotly.express as px
from statsforecast.models import AutoETS


# Lendo as vendas da cafeteria
df = pd.read_csv("../data/coffes_sales.csv")
df["data"] = pd.to_datetime(df['data'])
df = df.sort_values("data")
print(df.head)


dias = 7
treino = df.iloc[:-dias]
teste = df.iloc[-dias:].copy()
print("Dias no treino:", len(treino))
print("Dias no treino:", len(teste))

modelo = AutoETS(season_length=7)
modelo.fit(treino["vendas"])

previsao = modelo.predict(h=dias)
teste["previsao"] = previsao["mean"]
print(teste.round(1))


fig = px.line(
    teste,
    x="data",
    y=["vendas", "previsao"],
    markers=True,
    title="Ultimos 7 dias: vendas reais e previsao",
    labels={
        "data": "Data",
        "value": "Unidades vendidas",
        "variable":"Série"
    },
)
#fig.show()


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
    df, 
    x="data", 
    y="vendas",
    title="Vendas da cafeteria e previsão dos próximos 7 dias",
    labels={"data": "Data", 
            "vendas": "Unidades vendidas"
    },
)
fig_final.update_traces(name="Vendas reais", showlegend=True, line_color="royalblue")
fig_final.add_scatter(
    x=futuro["data"], y=futuro["previsao"],
    mode="lines+markers", name="Previsão Auto ETS",
    line=dict(color="darkorange"),
)
fig_final.show()

