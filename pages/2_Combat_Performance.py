
import streamlit as st
from dashboard_theme import page_header, show_chart, BLUE_SCALE, SERIES
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Combat Performance",
    page_icon="🎯",
    layout="wide"
)

df = pd.read_csv(
    Path(__file__).resolve().parent.parent
    / "csgo_players_cleaned.csv"
)

page_header("🎯 Combat Performance Analysis", "Historical CS:GO professional player statistics")

# Country filter
countries = st.sidebar.multiselect(
    "Select Countries",
    sorted(df["country"].unique())
)

if countries:
    df = df[df["country"].isin(countries)]

# Minimum maps filter
min_maps = st.sidebar.slider(
    "Minimum Maps Played",
    0,
    int(df["maps_played"].max()) if not df.empty else 0,
    100
    if not df.empty and df["maps_played"].max() >= 100
    else 0
)

df = df[df["maps_played"] >= min_maps]

if df.empty:
    st.warning("No players match the filters.")
    st.stop()

# KPI cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Players", len(df))
c2.metric("Average K/D", f"{df['kills_per_death'].mean():.2f}")
c3.metric("Average Damage/Round", f"{df['damage_per_round'].mean():.1f}")
c4.metric("Average Headshot %", f"{df['headshot_percentage'].mean():.1f}%")

st.divider()

# Row 1
left, right = st.columns(2)

with left:
    fig1 = px.scatter(
        df,
        color_discrete_sequence=SERIES,
        x="total_kills",
        y="total_deaths",
        hover_name="nickname",
        hover_data=["rating", "maps_played"],
        title="Total Kills vs Total Deaths"
    )
    show_chart(fig1)

with right:
    fig2 = px.histogram(
        df,
        x="kills_per_death",
        title="K/D Ratio Distribution",
        labels={
            "kills_per_death": "K/D Ratio"
        },
        color_discrete_sequence=["#38BDF8"]
    )

    fig2.update_traces(
        xbins=dict(start=0.65, end=1.56, size=0.05),
        marker_line_color="#0B1120",
        marker_line_width=1
    )

    fig2.update_layout(
        bargap=0.08,
        yaxis_title="Number of Players",
        xaxis_title="K/D Ratio"
    )

    show_chart(fig2)

# Row 2
left2, right2 = st.columns(2)

with left2:
    fig3 = px.scatter(
        df,
        color_discrete_sequence=SERIES,
        x="damage_per_round",
        y="rating",
        hover_name="nickname",
        title="Damage per Round vs Rating"
    )
    show_chart(fig3)

with right2:
    top_kd = df.nlargest(10, "kills_per_death")

    fig4 = px.bar(
        top_kd,
        x="nickname",
        y="kills_per_death",
        color="kills_per_death",
        color_continuous_scale=BLUE_SCALE,
        title="Top 10 Players by K/D Ratio"
    )
    fig4.update_layout(
        coloraxis_showscale=False
    )
    show_chart(fig4)

# Row 3
left3, right3 = st.columns(2)

with left3:
    fig5 = px.histogram(
        df,
        x="headshot_percentage",
        title="Headshot Percentage Distribution",
        color_discrete_sequence=["#38BDF8"]
    )

    fig5.update_traces(
        xbins=dict(start=0, end=101, size=5),
        marker_line_color="#0B1120",
        marker_line_width=1
    )

    fig5.update_layout(
        bargap=0.08,
        xaxis_title="Headshot Percentage (%)",
        yaxis_title="Number of Players"
    )

    show_chart(fig5)

with right3:
    fig6 = px.scatter(
        df,
        color_discrete_sequence=SERIES,
        x="opening_kill_ratio",
        y="rating",
        hover_name="nickname",
        title="Opening Kill Ratio vs Rating"
    )
    show_chart(fig6)
