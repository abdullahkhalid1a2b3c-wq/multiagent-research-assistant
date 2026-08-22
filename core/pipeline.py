import os
import sys
import time
from datetime import datetime
from core.agents import search_agent, reader_agent, writer_chain, critic_chain

# Force UTF-8 encoding for standard output on Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def _extract_text(message_content) -> str:
    """Helper to extract text content safely regardless of structure."""
    if isinstance(message_content, str):
        return message_content
    elif isinstance(message_content, list):
        parts = []
        for block in message_content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
            elif isinstance(block, str):
                parts.append(block)
        return "".join(parts)
    return str(message_content)


def run_research_pipeline(query: str) -> dict:
    """
    Run the complete research pipeline with all 4 agents.
    
    Args:
        query (str): The research question or topic
        
    Returns:
        dict: Dictionary containing all results from each step
    """
    start_time = time.time()
    
    # Initialize shared state
    state = {
        "query": query,
        "timestamp": datetime.now().isoformat(),
        "search_results": None,
        "reader_analysis": None,
        "report": None,
        "critique": None,
        "elapsed_seconds": 0
    }
    
    print("\n" + "="*80, flush=True)
    print(f"🔬 RESEARCH PIPELINE STARTED", flush=True)
    print(f"📝 Query: {query}", flush=True)
    print(f"⏰ Started at: {state['timestamp']}", flush=True)
    print("="*80 + "\n", flush=True)
    
    # Step 1: Search Agent
    print("🔍 STEP 1: SEARCH AGENT - Gathering information...", flush=True)
    print("-" * 60, flush=True)
    try:
        search_input = {"messages": [("user", f"Search for comprehensive information about: {query}")]}
        search_result = search_agent.invoke(search_input)
        state["search_results"] = _extract_text(search_result["messages"][-1].content)
        print(state["search_results"], flush=True)
    except Exception as e:
        print(f"❌ Error in Search Agent: {str(e)}", flush=True)
        state["search_results"] = f"ERROR: {str(e)}"
    print("\n" + "="*80 + "\n", flush=True)
    
    # Step 2: Reader Agent
    print("📖 STEP 2: READER AGENT - Analyzing content...", flush=True)
    print("-" * 60, flush=True)
    try:
        reader_input = {
            "messages": [
                ("user", f"Analyze the following research findings for: {query}\n\nSearch Results:\n{state['search_results']}")
            ]
        }
        reader_result = reader_agent.invoke(reader_input)
        state["reader_analysis"] = _extract_text(reader_result["messages"][-1].content)
        print(state["reader_analysis"], flush=True)
    except Exception as e:
        print(f"❌ Error in Reader Agent: {str(e)}", flush=True)
        state["reader_analysis"] = f"ERROR: {str(e)}"
    print("\n" + "="*80 + "\n", flush=True)
    
    # Step 3: Writer Chain
    print("✍️ STEP 3: WRITER CHAIN - Creating report...", flush=True)
    print("-" * 60, flush=True)
    try:
        writer_input = {
            "research_data": f"Query: {query}\n\nSearch Findings: {state['search_results']}\n\nDetailed Analysis: {state['reader_analysis']}"
        }
        state["report"] = _extract_text(writer_chain.invoke(writer_input))
        print(state["report"], flush=True)
    except Exception as e:
        print(f"❌ Error in Writer Chain: {str(e)}", flush=True)
        state["report"] = f"ERROR: {str(e)}"
    print("\n" + "="*80 + "\n", flush=True)
    
    # Step 4: Critic Chain
    print("📊 STEP 4: CRITIC CHAIN - Evaluating report...", flush=True)
    print("-" * 60, flush=True)
    try:
        critic_input = {"report": state["report"]}
        state["critique"] = _extract_text(critic_chain.invoke(critic_input))
        print(state["critique"], flush=True)
    except Exception as e:
        print(f"❌ Error in Critic Chain: {str(e)}", flush=True)
        state["critique"] = f"ERROR: {str(e)}"
    print("\n" + "="*80 + "\n", flush=True)
    
    # Final Summary & Execution Time Tracking
    elapsed = round(time.time() - start_time, 2)
    state["elapsed_seconds"] = elapsed
    report_len = len(state['report']) if state['report'] else 0
    print("✅ RESEARCH PIPELINE COMPLETED!", flush=True)
    print(f"📊 Report Length: {report_len} characters", flush=True)
    print(f"⏱️  Total Execution Time: {elapsed} seconds", flush=True)
    print(f"⏰ Completed at: {datetime.now().isoformat()}", flush=True)
    print("="*80 + "\n", flush=True)
    
    return state


def save_results(state: dict, filename: str = None) -> str:
    """
    Save the research results to a markdown file with timestamped filename in outputs/ directory.
    """
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    if not filename:
        timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"research_report_{timestamp_str}.md"

    filepath = os.path.join(output_dir, os.path.basename(filename))

    report_text = state.get('report') or "No report generated."
    critique_text = state.get('critique') or "No critique generated."
    search_text = (state.get('search_results') or "None")[:500]
    reader_text = (state.get('reader_analysis') or "None")[:500]
    elapsed = state.get('elapsed_seconds', 0)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# Research Report\n\n")
        f.write(f"**Query:** {state['query']}\n\n")
        f.write(f"**Date:** {state['timestamp']}\n\n")
        f.write(f"**Execution Time:** {elapsed} seconds\n\n")
        f.write(f"## Report\n\n{report_text}\n\n")
        f.write(f"## Critique\n\n{critique_text}\n\n")
        f.write(f"## Appendix: Search Results\n\n{search_text}...\n\n")
        f.write(f"## Appendix: Analysis\n\n{reader_text}...\n")
    print(f"💾 Results saved to {filepath}", flush=True)
    return filepath


def get_user_query() -> str | None:
    """
    Prompt the user for a research query with validation, exit keywords, and confirmation.
    """
    while True:
        try:
            user_input = input("🔍 Enter your research question (or 'q'/'exit' to quit): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n👋 Exiting research prompt.", flush=True)
            return None

        if not user_input:
            print("⚠️ Query cannot be empty. Please enter a valid question.\n", flush=True)
            continue

        if user_input.lower() in ["exit", "quit", "q"]:
            return None

        if len(user_input) < 5:
            print("⚠️ Research question is too short (minimum 5 characters). Please be more specific.\n", flush=True)
            continue

        print(f"\n📝 Proposed Query: \"{user_input}\"", flush=True)
        try:
            confirm = input("Confirm and proceed with this query? (y/n): ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            return None

        if confirm in ["y", "yes", ""]:
            return user_input
        else:
            print("Query cancelled. Enter a new question.\n", flush=True)


def main():
    """
    Main supervisor loop allowing multiple user research queries with error handling.
    """
    print("\n" + "="*80, flush=True)
    print("🔬 RESEARCH ASSISTANT - Multi-Agent System", flush=True)
    print("="*80, flush=True)

    # Verify all agents are loaded properly
    print("Checking agent initialization...", flush=True)
    if not (search_agent and reader_agent and writer_chain and critic_chain):
        print("❌ Error: One or more agents failed to load. Aborting.", flush=True)
        return
    print("✅ All 4 Agents/Chains successfully loaded and ready!\n", flush=True)

    while True:
        try:
            query = get_user_query()
            if not query:
                print("\n👋 Thank you for using Research Assistant. Goodbye!", flush=True)
                break

            results = run_research_pipeline(query)

            # Ask if user wants to save results
            save_choice = input("💾 Would you like to save these research results to a file? (y/n): ").strip().lower()
            if save_choice in ["y", "yes"]:
                filename = save_results(results)

            # Ask if user wants to run another query
            again_choice = input("\n🔄 Would you like to run another research query? (y/n): ").strip().lower()
            if again_choice not in ["y", "yes"]:
                print("\n👋 Thank you for using Research Assistant. Goodbye!", flush=True)
                break

        except KeyboardInterrupt:
            print("\n\n⚠️ Execution interrupted by user (Ctrl+C). Exiting cleanly...", flush=True)
            break
        except Exception as e:
            print(f"\n❌ Unexpected error in pipeline: {str(e)}", flush=True)
            retry = input("Would you like to try another query? (y/n): ").strip().lower()
            if retry not in ["y", "yes"]:
                break


if __name__ == "__main__":
    main()
