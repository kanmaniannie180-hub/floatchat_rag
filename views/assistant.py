import streamlit as st
import pandas as pd

from components.answer_panel import render_answer_section
from components.query_panel import (
    render_query_input,
    render_query_output
)

from core.query_engine import parse_query


def render_assistant_page(
    profiles: pd.DataFrame,
    measurements: pd.DataFrame,
    selected_float: str,
    selected_parameter: str,
):
    st.title("🤖 FloatChat Assistant")
    st.caption("Query ocean data using natural language.")
    # ==========================================
    # QUERY HISTORY
    # ==========================================

    if "history" not in st.session_state:
        st.session_state.history = []

    st.markdown(
        """
        Try queries like:

        - Show all trajectories
        - Show float 1900122
        - Show latest temperature profile
        - Compare cycle 1 and 5
        - Show salinity for cycle 3
        """
    )

    st.markdown("---")

    # ==================================================
    # EXISTING QUERY ASSISTANT
    # ==================================================
    st.subheader("📊 Query-Based Assistant")

    query = render_query_input(selected_float)

    if query and query.strip():

        float_ids = profiles["float_id"].unique().tolist()

        parsed = parse_query(
            query=query,
            float_ids=float_ids,
            profiles=profiles,
            selected_float=selected_float,
        )

        render_query_output(
            parsed=parsed,
            profiles=profiles,
            measurements=measurements,
            selected_float=selected_float,
            selected_parameter=selected_parameter,
        )

    else:
        st.info(
            "Enter a query or use one of the sample prompts above."
        )

    st.markdown("---")

    # ==================================================
    # RAG ASSISTANT (through the API)
    # ==================================================
    render_answer_section()
