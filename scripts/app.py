import pandas as pd
from dash import Dash, dcc, html
import plotly.express as px

# Load exported data
df = pd.read_csv("/home/ahamed/weather_export.csv", parse_dates=["timestamp"])

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Weather Data Dashboard", style={"text-align": "center"}),

    dcc.Graph(
        id="temp-graph",
        figure=px.line(df, x="timestamp", y="temperature", title="Temperature Over Time")
    ),

    dcc.Graph(
        id="humidity-graph",
        figure=px.line(df, x="timestamp", y="humidity", title="Humidity Over Time")
    ),

    dcc.Graph(
        id="dewpoint-graph",
        figure=px.line(df, x="timestamp", y="dewpoint", title="Dewpoint Over Time")
    )
])

if __name__ == "__main__":
    app.run(debug=True)
