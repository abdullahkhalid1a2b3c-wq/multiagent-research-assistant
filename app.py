import sys
import time
from datetime import datetime
import os
import streamlit as st

# Reconfigure encoding for Windows environment if needed
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Import pipeline functions and agents
from core.pipeline import run_research_pipeline, save_results
from core.agents import search_agent, reader_agent, writer_chain, critic_chain

# -----------------------------------------------------------------------------
# 1. Page Configuration
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styling for modern UI
st.markdown("""
<style>
    /* Global Container Adjustments */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }
    
    /* Header Styling */
    .app-header {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        color: #ffffff;
        padding: 1.8rem 2.2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        border: 1px solid #334155;
    }
    .app-header h1 {
        color: #f8fafc !important;
        margin: 0;
        font-size: 2.2rem;
        font-weight: 700;
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }
    .app-header p {
        color: #94a3b8 !important;
        margin-top: 0.5rem;
        margin-bottom: 0;
        font-size: 1.05rem;
    }
    
    /* Agent Status Cards */
    .agent-card {
        background-color: #1e293b;
        border-left: 4px solid #10b981;
        padding: 0.75rem 1rem;
        border-radius: 6px;
        margin-bottom: 0.6rem;
        color: #e2e8f0;
        font-size: 0.95rem;
    }

    /* Metric Cards */
    .metric-card {
        background: #1e293b;
        border: 1px solid #334155;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
    }
    .metric-card h3 {
        margin: 0;
        color: #38bdf8;
        font-size: 1.4rem;
    }
    .metric-card p {
        margin: 0;
        color: #94a3b8;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. Session State Initialization
# -----------------------------------------------------------------------------
if "results" not in st.session_state:
    st.session_state.results = None

if "history" not in st.session_state:
    st.session_state.history = []

if "query_input" not in st.session_state:
    st.session_state.query_input = ""

if "show_debug" not in st.session_state:
    st.session_state.show_debug = False

# -----------------------------------------------------------------------------
# 3. Sidebar UI
# -----------------------------------------------------------------------------
with st.sidebar:
    st.title("🔬 Research Center")
    st.markdown("Multi-agent AI team powered by **LangChain**, **Mistral AI**, **Tavily**, & **BeautifulSoup**.")

    st.markdown("---")
    st.subheader("🤖 Agent Status")

    # Agent health indicators
    st.markdown("""
    <div class="agent-card"><b>✅ Search Agent</b><br><small>Tavily Web Search Tool</small></div>
    <div class="agent-card"><b>✅ Reader Agent</b><br><small>BeautifulSoup HTML Scraper</small></div>
    <div class="agent-card"><b>✅ Writer Chain</b><br><small>Mistral LCEL Report Writer</small></div>
    <div class="agent-card"><b>✅ Critic Chain</b><br><small>Quality Assessor & Scoring</small></div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("📈 Session Stats")
    col_stat1, col_stat2 = st.columns(2)
    with col_stat1:
        st.metric("Total Runs", len(st.session_state.history))
    with col_stat2:
        last_runtime = f"{st.session_state.results['elapsed_seconds']}s" if st.session_state.results else "N/A"
        st.metric("Last Runtime", last_runtime)

    st.markdown("---")
    st.subheader("⚙️ Controls & Export")

    # Debug mode toggle
    st.session_state.show_debug = st.toggle("🐞 Show Debug Info", value=st.session_state.show_debug)

    # Download report button if results exist
    if st.session_state.results and st.session_state.results.get("report"):
        report_data = f"# Research Report\n\n**Query:** {st.session_state.results['query']}\n\n" \
                      f"**Date:** {st.session_state.results['timestamp']}\n\n" \
                      f"## Report\n\n{st.session_state.results['report']}\n\n" \
                      f"## Critique\n\n{st.session_state.results['critique']}\n"
        
        timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        st.download_button(
            label="📥 Download Report (.md)",
            data=report_data,
            file_name=f"research_report_{timestamp_str}.md",
            mime="text/markdown",
            use_container_width=True
        )

    # Clear results button
    if st.button("🗑️ Clear Results", use_container_width=True):
        st.session_state.results = None
        st.rerun()

    st.markdown("---")
    st.caption("Made with ❤️ using LangChain & Streamlit")

# -----------------------------------------------------------------------------
# 4. Main Workspace Header
# -----------------------------------------------------------------------------
st.markdown("""
<div class="app-header">
    <h1>🔬 Multi-Agent Research Assistant</h1>
    <p>Submit your research question. Our 4 specialized AI agents will search the web, analyze sources, write a comprehensive report, and critique the output in real time.</p>
</div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 5. Input Section & Preset Suggestions
# -----------------------------------------------------------------------------
st.subheader("📝 Enter Research Question")

# Preset suggestions
st.markdown("**💡 Sample Queries (Click to fill):**")
col_sug1, col_sug2, col_sug3 = st.columns(3)

if col_sug1.button("🏥 AI in Healthcare Diagnostics", use_container_width=True):
    st.session_state.query_input = "What are the latest trends in AI-powered healthcare diagnostics?"
    st.rerun()

if col_sug2.button("⚛️ Quantum Computing Breakthroughs", use_container_width=True):
    st.session_state.query_input = "Recent breakthroughs and commercial applications in quantum computing"
    st.rerun()

if col_sug3.button("🏏 Pakistan Cricket Match Impact", use_container_width=True):
    st.session_state.query_input = "What is the impact of recent loss of Pakistan against England for Pakistan cricket?"
    st.rerun()

# Text Area Input
user_query = st.text_area(
    "Research Question / Topic",
    value=st.session_state.query_input,
    height=110,
    placeholder="Enter any research question or topic (e.g. What is the impact of AI on software development in 2026?)...",
    key="user_query_input"
)

# Character count & Action Button
col_count, col_btn = st.columns([3, 1])
with col_count:
    char_len = len(user_query.strip())
    st.caption(f"Character count: **{char_len}** (Minimum 5 characters required)")

with col_btn:
    start_btn = st.button("🔍 Start Research", type="primary", use_container_width=True)

# -----------------------------------------------------------------------------
# 6. Pipeline Execution & Real-time Progress Tracking
# -----------------------------------------------------------------------------
if start_btn:
    clean_q = user_query.strip()
    if not clean_q:
        st.error("⚠️ Query cannot be empty! Please enter a research question.")
    elif len(clean_q) < 5:
        st.warning("⚠️ Question is too short (minimum 5 characters). Please provide more detail.")
    else:
        st.markdown("---")
        st.markdown("### ⚙️ Live Multi-Agent Workflow Execution")
        
        status_box = st.status("🚀 Initializing AI agents...", expanded=True)
        
        progress_bar = st.progress(0)
        
        status_box.write("🔍 **Step 1: Search Agent** — Executing live Tavily web search...")
        progress_bar.progress(15)

        try:
            pipeline_result = run_research_pipeline(clean_q)

            status_box.write("📖 **Step 2: Reader Agent** — Analyzed scraped web pages.")
            progress_bar.progress(50)
            
            status_box.write("✍️ **Step 3: Writer Chain** — Synthesized research report.")
            progress_bar.progress(80)

            status_box.write("📊 **Step 4: Critic Chain** — Evaluated report quality and scores.")
            progress_bar.progress(100)

            status_box.update(label="🎉 Research Workflow Completed Successfully!", state="complete", expanded=False)

            # Store in session state
            st.session_state.results = pipeline_result
            st.session_state.history.append({
                "query": clean_q,
                "timestamp": pipeline_result["timestamp"],
                "elapsed": pipeline_result["elapsed_seconds"]
            })

            # Save report to file
            saved_filename = save_results(pipeline_result)
            st.success(f"✅ Research completed in **{pipeline_result['elapsed_seconds']} seconds**! Saved to `{saved_filename}`.")

        except Exception as e:
            status_box.update(label="❌ Pipeline Execution Failed!", state="error", expanded=True)
            st.error(f"An error occurred during research pipeline execution: {str(e)}")

# -----------------------------------------------------------------------------
# 7. Results Display Area (4 Tabs)
# -----------------------------------------------------------------------------
if st.session_state.results:
    res = st.session_state.results
    st.markdown("---")
    st.markdown("## 📊 Research Results & Output")

    # Metric summary row
    m_col1, m_col2, m_col3, m_col4 = st.columns(4)
    with m_col1:
        st.markdown(f'<div class="metric-card"><p>Query Topic</p><h3>{res["query"][:18]}...</h3></div>', unsafe_allow_html=True)
    with m_col2:
        st.markdown(f'<div class="metric-card"><p>Report Length</p><h3>{len(res.get("report", "")):,} chars</h3></div>', unsafe_allow_html=True)
    with m_col3:
        st.markdown(f'<div class="metric-card"><p>Execution Time</p><h3>{res.get("elapsed_seconds", 0)}s</h3></div>', unsafe_allow_html=True)
    with m_col4:
        st.markdown(f'<div class="metric-card"><p>Date</p><h3>{res.get("timestamp", "")[:10]}</h3></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 4 Main Tabs
    tab_report, tab_critic, tab_search, tab_reader = st.tabs([
        "📄 Full Report",
        "📊 Critique & Analysis",
        "🔍 Search Results",
        "📖 Detailed Analysis"
    ])

    with tab_report:
        st.markdown("### 📄 Comprehensive Research Report")
        if res.get("report"):
            st.markdown(res["report"])
        else:
            st.warning("No report content generated.")

    with tab_critic:
        st.markdown("### 📊 Critic Evaluation & Quality Scores")
        if res.get("critique"):
            st.markdown(res["critique"])
        else:
            st.warning("No critique content generated.")

    with tab_search:
        st.markdown("### 🔍 Search Findings (Search Agent)")
        if res.get("search_results"):
            st.text_area("Raw Search Results Output", value=res["search_results"], height=400)
        else:
            st.warning("No search results generated.")

    with tab_reader:
        st.markdown("### 📖 Reader Agent Content Analysis")
        if res.get("reader_analysis"):
            st.markdown(res["reader_analysis"])
        else:
            st.warning("No reader analysis generated.")

    # Optional debug section
    if st.session_state.show_debug:
        with st.expander("🐞 Raw Session & Pipeline State"):
            st.json(res)

# Footer
st.markdown("<br><hr><center><small>🔬 Multi-Agent System | Powered by LangChain, Mistral AI, Tavily, & Streamlit</small></center>", unsafe_allow_html=True)
