"""IBM SpaceX capstone dashboard.

Implements the four tasks in Yan Luo's IBM Skills Network dashboard lab.
Data: the supplied, historical 56-row spacex_launch_dash.csv course snapshot.
"""
from pathlib import Path

import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import plotly.graph_objects as go

df = pd.read_csv(Path(__file__).parent / "data" / "spacex_launch_dash.csv")
site_col = "Launch Site"
payload_col = "Payload Mass (kg)"
sites = sorted(df[site_col].unique())
booster_colors = {
    "v1.0": "#636EFA", "v1.1": "#EF553B", "FT": "#00A681",
    "B4": "#AB63FA", "B5": "#FFA15A",
}

app = Dash(__name__)
app.title = "SpaceX Launch Records Dashboard"
app.layout = html.Div(
    [
        html.H1("SpaceX Launch Records Dashboard"),
        html.P("Historical course snapshot: 56 launches at four sites. Outcomes describe first-stage landings."),
        html.Label("Launch site", htmlFor="site-dropdown"),
        dcc.Dropdown(
            id="site-dropdown",
            options=[{"label": "All Sites", "value": "ALL"}]
            + [{"label": site, "value": site} for site in sites],
            value="ALL",
            placeholder="Select a Launch Site here",
            searchable=True,
            clearable=False,
        ),
        dcc.Graph(id="success-pie-chart"),
        html.P("Payload range (kg) - filters the scatter plot below"),
        dcc.RangeSlider(
            id="payload-slider", min=0, max=10000, step=1000,
            value=[0, 10000], marks={i: f"{i:,}" for i in range(0, 10001, 2000)},
            allowCross=False, tooltip={"placement": "bottom", "always_visible": True},
        ),
        dcc.Graph(id="success-payload-scatter-chart"),
        html.P(
            "Class 0 includes unsuccessful or unattempted landings. "
            "Zero payload values are retained as supplied; they may represent unspecified masses. "
            "These historical associations do not establish cause and effect.",
            style={"color": "#555", "fontSize": "14px"},
        ),
    ],
    style={"maxWidth": "1200px", "margin": "auto", "padding": "24px", "fontFamily": "Arial"},
)


def empty_figure(title, message):
    """Show a readable state when a valid filter has no observations."""
    fig = go.Figure()
    fig.add_annotation(text=message, x=0.5, y=0.5, xref="paper", yref="paper", showarrow=False)
    fig.update_layout(title=title, template="plotly_white", font={"size": 14})
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return fig


@app.callback(Output("success-pie-chart", "figure"), Input("site-dropdown", "value"))
def success_pie(site):
    if site == "ALL":
        grouped = df.groupby(site_col, as_index=False)["class"].sum()
        fig = px.pie(
            grouped, names=site_col, values="class",
            title=f"Share of {int(grouped['class'].sum())} successful landings by site",
        )
        fig.update_traces(hovertemplate="%{label}<br>Successful landings: %{value}<br>Share of all successes: %{percent}<extra></extra>")
    else:
        filtered = df.loc[df[site_col] == site]
        if filtered.empty:
            return empty_figure("Landing outcomes", "No launches match this site.")
        counts = filtered["class"].value_counts().reindex([1, 0], fill_value=0)
        outcomes = pd.DataFrame({"Landing outcome": ["Success", "Failure / no attempt"], "Launches": counts.values})
        fig = px.pie(
            outcomes, names="Landing outcome", values="Launches", color="Landing outcome",
            color_discrete_map={"Success": "#179C68", "Failure / no attempt": "#D9534F"},
            title=f"Landing outcomes at {site} ({len(filtered)} launches)",
        )
        fig.update_traces(hovertemplate="%{label}<br>Launches: %{value}<br>Share of this site's launches: %{percent}<extra></extra>")
    fig.update_traces(textinfo="label+value+percent", textposition="auto")
    fig.update_layout(template="plotly_white", font={"size": 14}, showlegend=False, height=470)
    return fig


@app.callback(
    Output("success-payload-scatter-chart", "figure"),
    Input("site-dropdown", "value"), Input("payload-slider", "value"),
)
def payload_scatter(site, payload_range):
    low, high = payload_range if payload_range is not None else (0, 10000)
    filtered = df.loc[df[payload_col].between(low, high, inclusive="both")]
    if site != "ALL":
        filtered = filtered.loc[filtered[site_col] == site]
    site_label = "All sites" if site == "ALL" else site
    title = f"Payload vs landing outcome: {site_label}<br><sup>{low:,.0f}-{high:,.0f} kg | {len(filtered)} launches</sup>"
    if filtered.empty:
        return empty_figure(title, "No launches match this payload range and site.")
    fig = px.scatter(
        filtered, x=payload_col, y="class", color="Booster Version Category",
        color_discrete_map=booster_colors, category_orders={"Booster Version Category": list(booster_colors)},
        hover_data=[site_col, "Flight Number"], title=title,
        labels={"class": "Recorded landing outcome"},
    )
    fig.update_traces(marker={"size": 11, "opacity": 0.8})
    fig.update_yaxes(tickmode="array", tickvals=[0, 1], ticktext=["Failure / no attempt (0)", "Success (1)"], range=[-0.15, 1.15])
    fig.update_xaxes(range=[0, 10000])
    fig.update_layout(template="plotly_white", font={"size": 14}, height=470, legend_title="Booster version")
    return fig


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8050, debug=False)
