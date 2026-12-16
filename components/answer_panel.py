"""Ask a question through the API and show what comes back. No database or model here."""
import streamlit as st

from components import api_client


def _plain(text):
    """Model and document text is shown as text, never as markdown or HTML."""
    st.code(text, language=None, wrap_lines=True)


def render_llm_mode():
    """Sidebar: which language model the API is using."""
    st.sidebar.markdown("---")
    st.sidebar.subheader("Answer API")
    try:
        health = api_client.health()
    except api_client.ApiError as error:
        st.sidebar.error(error.message)
        return
    st.sidebar.write(f"LLM mode: **{health['llm']}**")
    st.sidebar.caption(api_client.mode_label(health["llm"]))
    if health.get("database") != "ok":
        st.sidebar.warning("The API cannot use its database.")


def render_result(result):
    st.subheader("Status")
    st.write(f"**{result['status']}** (route: {result['route']}, LLM: {result['llm']}"
             f"{', from cache' if result.get('cached') else ''})")
    if result["llm"] == "mock":
        st.warning(api_client.mode_label("mock"))

    st.subheader("Answer")
    _plain(result["answer"])
    for name, part in result.get("parts", {}).items():
        st.caption(f"{name} part: {part['status']}")
    for problem in result.get("problems", []):
        st.error(f"Check failed: {problem}")
    for reason in result.get("declines", []):
        st.info(reason)

    st.subheader("Citations")
    cited = list(dict.fromkeys(c for s in result.get("sentences", []) for c in s["citations"]))
    if cited:
        _plain("\n".join(cited))
    else:
        st.write("None.")

    st.subheader("Data result")
    data = result.get("data")
    if data is None:
        st.write("No data query was run.")
    else:
        st.write(f"Result status: {data['status']}; profiles used: {data['n_profiles']}")
        if data["value"] is not None:
            _plain(f"{data['value']} {data['unit'] or ''}".strip())
        if data.get("message"):
            st.info(data["message"])

    st.subheader("Evidence")
    if not result.get("evidence"):
        st.write("No documents were retrieved.")
    for item in result.get("evidence", []):
        with st.expander(f"{item['id']} ({item['kind']}, {item['part']} part, score {item['score']:.2f})"):
            _plain(item["text"])


def render_answer_section():
    st.header("🌊 FloatChat RAG Assistant")
    st.caption("Answers from the Argo manuals and the float database, through the FloatChat API.")
    question = st.text_area("Ask an Oceanographic Question", height=100, max_chars=1000)
    if st.button("🚀 Ask FloatChat", width="stretch"):
        if not question.strip():
            st.warning("Please enter a question.")
            return
        with st.spinner("Asking the API..."):
            try:
                result = api_client.ask(question)
            except api_client.ApiError as error:
                st.error(error.message)
                return
        render_result(result)
