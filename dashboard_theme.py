"""Shared page headings, metric cards and Plotly charts."""
import streamlit as st

BLUE_SCALE = ["#3675C9", "#38BDF8", "#8BE9F9"]
SERIES = ["#38BDF8", "#FBBF24", "#A78BFA", "#34D399", "#FB7185", "#94A3B8"]


def page_header(title, description, filters=True):
    # Streamlit handles the overall theme in .streamlit/config.toml.
    st.markdown("""
    <style>
    [data-testid="stMetric"] {
        background: #172033;
        color: #F8FAFC;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 14px;
        height: 100%;
    }
    [data-testid="stMetricValue"] {
        color: #38BDF8;
        font-size: clamp(1.25rem, 2vw, 1.9rem);
        font-weight: 600;
    }
    </style>
    """, unsafe_allow_html=True)
    st.sidebar.subheader("CS:GO Analytics")
    if filters:
        st.sidebar.caption("PLAYER FILTERS")
    else:
        st.sidebar.caption("Choose two players in the main panel.")
    st.title(title)
    st.caption(description)


def show_chart(fig):
    # Use the same canvas, typography and grid for every chart.
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#172033",
        font=dict(color="#F8FAFC", size=13),
        title=dict(font=dict(size=16), x=0.02, xanchor="left"),
        margin=dict(l=20, r=20, t=65, b=35),
        height=400,
        colorway=SERIES
    )
    fig.update_xaxes(gridcolor="#334155", automargin=True)
    fig.update_yaxes(gridcolor="#334155", automargin=True)
    st.plotly_chart(fig, theme=None, width="stretch")
