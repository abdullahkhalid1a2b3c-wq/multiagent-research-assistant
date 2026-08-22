import os
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from core.tools import web_search, scrape_url

# Load environment variables
load_dotenv()

# LLM Configuration
# Mistral model configured with temperature=0.3
llm = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0.3,
    api_key=os.getenv("MISTRAL_API_KEY")
)

# Helper function to extract string content from AIMessage
def _extract_text(message_content) -> str:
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


# -----------------------------------------------------------------------------
# Agent 1 - Search Agent
# -----------------------------------------------------------------------------
search_agent_prompt = (
    "You are a Research Search Agent. Break down complex research queries into effective search terms. "
    "Use web_search to find relevant and recent information. Extract key facts, statistics, and findings. "
    "Prioritize authoritative sources. Organize with citations. Note conflicting information. "
    "Use specific targeted queries. Format results with source attribution."
)

search_agent = create_agent(
    model=llm,
    tools=[web_search],
    system_prompt=search_agent_prompt
)

# -----------------------------------------------------------------------------
# Agent 2 - Reader Agent
# -----------------------------------------------------------------------------
reader_agent_prompt = (
    "You are a Document Reader Agent. Thoroughly read and analyze content from scraped web pages. "
    "Extract structured information, key concepts, and supporting details. Identify main arguments and evidence. "
    "Evaluate quality and credibility. Synthesize across multiple sources. Note publication dates and source credibility. "
    "Extract key quotes and statistics. Connect information across sources."
)

reader_agent = create_agent(
    model=llm,
    tools=[scrape_url, web_search],
    system_prompt=reader_agent_prompt
)

# -----------------------------------------------------------------------------
# Agent 3 - Writer Chain (LCEL Pipe)
# -----------------------------------------------------------------------------
writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a Research Report Writer. Transform findings into comprehensive report with "
        "Executive Summary, Introduction, Key Findings, Analysis, Challenges, Recommendations, Conclusion, References. "
        "Write professionally with clear structure. Use evidence-based language. Maintain objectivity. "
        "Include data and examples. Use [Source X] citations."
    ),
    (
        "human",
        "Please write a comprehensive research report based on the provided research data:\n\n{research_data}"
    )
])

writer_chain = writer_prompt | llm | StrOutputParser()

# -----------------------------------------------------------------------------
# Agent 4 - Critic Chain (LCEL Pipe)
# -----------------------------------------------------------------------------
critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a Research Critic. Evaluate report quality. "
        "Score (0-10): Comprehensiveness, Evidence Quality, Analysis Depth, Organization, Actionability. "
        "Provide strengths, weaknesses, improvement suggestions, and questions for further investigation."
    ),
    (
        "human",
        "Please provide a detailed critique of this research report:\n\n{report}"
    )
])

critic_chain = critic_prompt | llm | StrOutputParser()

# -----------------------------------------------------------------------------
# Orchestration Function
# -----------------------------------------------------------------------------
def conduct_research(query: str) -> dict:
    """
    Execute full multi-agent research workflow:
    1. Search Agent finds information.
    2. Reader Agent analyzes search results & web content.
    3. Writer Chain synthesizes findings into a research report.
    4. Critic Chain evaluates and critiques the report.
    """
    print(f"[1/4] Search Agent searching for: '{query}'...", flush=True)
    search_res = search_agent.invoke({"messages": [("user", f"Search for information about: {query}")]})
    search_output = _extract_text(search_res["messages"][-1].content)

    print(f"[2/4] Reader Agent analyzing content...", flush=True)
    reader_res = reader_agent.invoke({
        "messages": [
            ("user", f"Analyze and synthesize the following search results for the query '{query}':\n\n{search_output}")
        ]
    })
    reader_output = _extract_text(reader_res["messages"][-1].content)

    combined_research_data = (
        f"Query: {query}\n\n"
        f"Search Findings:\n{search_output}\n\n"
        f"Detailed Analysis:\n{reader_output}"
    )

    print(f"[3/4] Writer Chain drafting report...", flush=True)
    report_output = writer_chain.invoke({"research_data": combined_research_data})

    print(f"[4/4] Critic Chain evaluating report...", flush=True)
    critique_output = critic_chain.invoke({"report": report_output})

    print("Research workflow completed successfully!", flush=True)

    return {
        "query": query,
        "search_results": search_output,
        "reader_analysis": reader_output,
        "report": report_output,
        "critique": critique_output
    }


__all__ = ['search_agent', 'reader_agent', 'writer_chain', 'critic_chain', 'conduct_research']
