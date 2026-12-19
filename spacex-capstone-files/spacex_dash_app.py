# SpaceX Launch Records Dashboard (IBM Capstone)
# Install: pip install dash plotly pandas
# Download spacex_launch_dash.csv from the IBM Skills Network lab and place beside this file.
import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

DATA = pd.read_csv("spacex_launch_dash.csv")
app = Dash(__name__)
sites = sorted(DATA["Launch Site"].dropna().unique())
app.layout = html.Div([
    html.H1("SpaceX Launch Records Dashboard"),
    html.Label("Launch site"),
    dcc.Dropdown(id="site", options=[{"label":"All Sites","value":"ALL"}]+[{"label":s,"value":s} for s in sites], value="ALL", clearable=False),
    dcc.Graph(id="success-pie"),
    html.Label("Payload range (kg)"),
    dcc.RangeSlider(id="payload", min=0, max=int(DATA["Payload Mass (kg)"].max()), step=500,
                    value=[0,int(DATA["Payload Mass (kg)"].max())], marks=None, tooltip={"placement":"bottom","always_visible":True}),
    dcc.Graph(id="payload-scatter")
], style={"maxWidth":"1100px","margin":"auto","fontFamily":"Arial"})

@app.callback(Output("success-pie","figure"), Output("payload-scatter","figure"),
              Input("site","value"), Input("payload","value"))
def update(site, payload_range):
    d=DATA.copy()
    if site != "ALL": d=d[d["Launch Site"]==site]
    pie=px.pie(d,names="class",title="Landing outcome distribution",color="class",
               color_discrete_map={0:"#ef6a62",1:"#16b7a5"})
    d=d[d["Payload Mass (kg)"].between(payload_range[0],payload_range[1])]
    scatter=px.scatter(d,x="Payload Mass (kg)",y="class",color="Booster Version Category",
                       hover_data=["Launch Site"],title="Payload mass vs landing outcome")
    return pie,scatter

if __name__ == "__main__":
    app.run(debug=True)
