import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.agents import search_agent, reader_agent, writer_chain, critic_chain, conduct_research

def test_imports_and_definitions():
    print("=" * 60, flush=True)
    print("TEST 1: Verifying Agent Imports & Exported Symbols...", flush=True)
    print("=" * 60, flush=True)
    
    assert search_agent is not None, "Search Agent is None"
    assert reader_agent is not None, "Reader Agent is None"
    assert writer_chain is not None, "Writer Chain is None"
    assert critic_chain is not None, "Critic Chain is None"
    assert callable(conduct_research), "conduct_research is not callable"
    
    print("All 4 agents/chains and conduct_research successfully imported!", flush=True)

def test_full_pipeline():
    print("\n" + "=" * 60, flush=True)
    print("TEST 2: Running full conduct_research pipeline test...", flush=True)
    print("=" * 60, flush=True)
    
    test_query = "Impact of Generative AI on Software Development"
    results = conduct_research(test_query)
    
    print("\n" + "-" * 40, flush=True)
    print("1. QUERY:", results["query"], flush=True)
    print("\n" + "-" * 40, flush=True)
    print("2. SEARCH RESULTS (Snippet):", results["search_results"][:300], "...", flush=True)
    print("\n" + "-" * 40, flush=True)
    print("3. READER ANALYSIS (Snippet):", results["reader_analysis"][:300], "...", flush=True)
    print("\n" + "-" * 40, flush=True)
    print("4. REPORT (Snippet):", results["report"][:400], "...", flush=True)
    print("\n" + "-" * 40, flush=True)
    print("5. CRITIQUE (Snippet):", results["critique"][:400], "...", flush=True)
    print("\n" + "=" * 60, flush=True)
    print("Full Multi-Agent Pipeline Verification Succeeded!", flush=True)
    print("=" * 60, flush=True)

if __name__ == "__main__":
    test_imports_and_definitions()
    test_full_pipeline()
