import streamlit as st 

from agents.planner import planner_agent
from agents.researcher import research_agent

from utils.file_handler import save_uploaded_file
from utils.pdf_generator import create_pdf

# -------------------------------
# Session State
# -------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "selected_report" not in st.session_state:
    st.session_state.selected_report = None

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🤖",
    layout="wide"
)

# -------------------------------
# Sidebar
# -------------------------------

with st.sidebar:

    st.title("📚 Research History")

    if len(st.session_state.history) == 0:

        st.info("No reports generated yet.")

    else:

        for item in st.session_state.history:

            if st.button(
                item["topic"],
                use_container_width=True
            ):
                st.session_state.selected_report = item

# -------------------------------
# CSS
# -------------------------------

st.markdown(
    """
<style>

.hero-title{
    font-size:52px;
    font-weight:700;
    text-align:center;
    margin-bottom:10px;
}

.hero-subtitle{
    font-size:22px;
    color:gray;
    text-align:center;
    margin-bottom:40px;
}

</style>
""",
    unsafe_allow_html=True
)

# -------------------------------
# Layout
# -------------------------------

left, center, right = st.columns([1,3,1])

with center:

    st.markdown(
        """
<div class="hero-title">
🤖 Multi-Agent Research Assistant
</div>

<div class="hero-subtitle">
Research • Analyze • Generate Professional Reports
</div>
""",
        unsafe_allow_html=True
    )

    st.markdown("### 🔍 Enter Your Research Topic")

    topic = st.text_input(
        "",
        placeholder="🔍 Enter any research topic..."
    )

    uploaded_file = st.file_uploader(
        "📄 Upload a PDF (Optional)",
        type=["pdf"]
    )

    if st.button(
        "🚀 Generate Report",
        use_container_width=True
    ):

        if topic.strip() == "":

            st.warning("Please enter a topic.")

        else:

            pdf_path = None

            if uploaded_file:
                pdf_path = save_uploaded_file(uploaded_file)

            try:

                with st.spinner("🤖 Generating research report..."):

                    plan = planner_agent(topic)

                    report = research_agent(
                        topic,
                        plan,
                        pdf_path
                    )

                    # Remove duplicate topics
                    st.session_state.history = [
                        item
                        for item in st.session_state.history
                        if item["topic"] != topic
                    ]

                    report_item = {
                        "topic": topic,
                        "report": report, 
                    }

                    st.session_state.history.insert(
                        0,
                        report_item
                    )

                    st.session_state.history = (
                        st.session_state.history[:10]
                    )

                    st.session_state.selected_report = report_item

                    sources = []

                    if uploaded_file:
                        sources.append(
                            f"Uploaded PDF: {uploaded_file.name}"
                        )
                    else:
                        sources.append(
                            "Uploaded PDF: Not Used"
                        )

                    sources.append(
                        "Live Web Search: DuckDuckGo"
                    )

                    sources.append(
                        "Knowledge Strategy: Hybrid RAG (PDF + Web)"
                    )

                    st.session_state.sources = sources

                    st.session_state.pdf_data = create_pdf(
                        topic,
                        report,
                        sources
                    )

            except Exception as e:

                if "429" in str(e):

                    st.error(
                        "⚠️ Gemini API quota exceeded."
                    )

                else:

                    st.error(e)
                    
                    # -------------------------------
# Display Selected Report
# -------------------------------

if st.session_state.selected_report:

    report_data = st.session_state.selected_report

    st.divider()

    with st.container(border=True):

        st.header("📄 Research Report")

        st.markdown(report_data["report"])

        st.divider()

        st.subheader("📚 Sources Used")

        for source in st.session_state.sources:
            st.markdown(f"- {source}")

        st.download_button(
            label="📥 Download Report (.md)",
            data=report_data["report"],
            file_name=f"{report_data['topic']}_research_report.md",
            mime="text/markdown",
            use_container_width=True
        )

        if st.session_state.pdf_data:

            st.download_button(
                label="📄 Download Report (.pdf)",
                data=st.session_state.pdf_data,
                file_name=f"{report_data['topic']}_research_report.pdf",
                mime="application/pdf",
                use_container_width=True
            )
            
                    
