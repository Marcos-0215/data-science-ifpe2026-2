<<<<<<< HEAD
import yfinance as yf
import plotly.express as px

def plot_price(ticker):
    """
    A function to plot the close price given a ticker.
    """

    data = yf.download(
        ticker,
        multi_level_index = False
    )

    fig = px.line(
        data.reset_index(),
        x = 'Date', y = ['Close']
    )

    return fig
=======
import plotly.express as px
from plotly.graph_objects import Figure
from functions.download_data import download_data

def plot_history(ticker:str) -> Figure:

    """
    Plot historical data from Yahoo Finance

    Args:
        ticker(str): ticker    
    """

    df = download_data(ticker)
    fig = px.line(
        df,
        x = 'Date',
        y = 'Close',
        title = f'{ticker} Stock Price'
        )

    return fig

>>>>>>> 18361a1651d06493a749c752feab84f456cc6d2c
