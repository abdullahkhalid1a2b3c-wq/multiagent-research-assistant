# 🤖 Multi-Agent AI Research Assistant

> An intelligent multi-agent research system built with **Python, LangChain, LangGraph, Mistral AI, Tavily, BeautifulSoup, and Streamlit** that automatically researches a topic, collects information from multiple sources, analyzes findings, evaluates the quality of the research, and generates a structured research report.

---

## 📌 Overview

The **Multi-Agent AI Research Assistant** is an AI-powered research automation system designed to reduce the manual effort required to perform online research.

Instead of asking a single LLM to directly answer a research question, the system divides the research process into multiple specialized agents.

The user provides a research topic such as:

> **"What is the impact of social media on the new generation?"**

The system then:

1. Accepts the research topic.
2. Generates relevant research areas.
3. Searches the web for relevant information.
4. Collects and processes articles and webpages.
5. Extracts useful information from sources.
6. Performs analysis from different research perspectives.
7. Evaluates the quality and credibility of the gathered information.
8. Synthesizes the findings.
9. Generates a structured research report.
10. Produces an overall critique/evaluation of the generated report.
11. Saves the final research output as a Markdown file.

The goal is to create a **research workflow rather than a single chatbot response**.

---

# 🎯 Project Objectives

The main objectives of this project are:

* Automate the research process using AI agents.
* Divide complex research tasks among specialized agents.
* Use real web data instead of relying only on the LLM's internal knowledge.
* Retrieve relevant articles and information from the internet.
* Analyze information from multiple perspectives.
* Generate structured research reports automatically.
* Evaluate the quality and limitations of the generated research.
* Demonstrate practical usage of **LangChain and LangGraph**.
* Provide an easy-to-use interface through **Streamlit**.

---

# 🧠 Why Multi-Agent AI?

A traditional LLM workflow can look like this:

```text
User Question
      ↓
     LLM
      ↓
   Answer
```

This approach is useful for simple questions, but complex research requires multiple steps.

This project instead uses a multi-stage workflow:

```text
                    ┌─────────────────┐
                    │   User Topic    │
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Topic Generator │
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Research Agent  │
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Search / Scrape │
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Analysis Agents │
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Synthesis Agent │
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Report Generator│
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Critique Agent  │
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Final Report    │
                    └─────────────────┘
```

Each stage has a specific responsibility.

---

# 🏗️ System Architecture

The project consists of several major components:

### 1. User Interface

Built with **Streamlit**.

The user enters a research question and starts the research process.

### 2. Agent Layer

Contains specialized AI agents responsible for different research tasks.

### 3. Research Tools

The agents use tools such as:

* Tavily Search
* Web scraping
* BeautifulSoup
* Article extraction

to obtain external information.

### 4. Workflow / Orchestration

**LangGraph** is used to organize the multi-step agent workflow and control how information moves between different stages.

### 5. LLM

The project uses **Mistral AI** models for reasoning, analysis, and generation.

### 6. Output System

The final research report is generated in Markdown format and stored inside the `outputs/` directory.

---

# 🔄 Complete Research Workflow

The complete workflow can be represented as:

```text
User Input
   │
   ▼
Research Topic
   │
   ▼
Topic Generation
   │
   ├───────────────┐
   ▼               ▼
Research Area 1   Research Area 2
   │               │
   └───────┬───────┘
           ▼
      Web Search
           │
           ▼
     Article Retrieval
           │
           ▼
       Web Scraping
           │
           ▼
     Information Extraction
           │
           ▼
     Multi-Agent Analysis
           │
           ▼
       Source Analysis
           │
           ▼
        Synthesis
           │
           ▼
      Report Generation
           │
           ▼
       Report Critique
           │
           ▼
       Final Research
           │
           ▼
       Markdown File
```

---

# 🤖 Agents

The system uses specialized agents instead of assigning every task to one model.

## 1. Topic / Research Planner

The first stage analyzes the user's question and determines what areas should be investigated.

For example:

```text
Question:

"What is the impact of social media on the new generation?"
```

The system can break this into areas such as:

```text
- Mental health
- Education
- Social relationships
- Addiction
- Attention and behavior
- Positive effects
- Negative effects
- Generational differences
- Recommendations
```

This allows the later research stages to focus on specific aspects of the problem.

---

## 2. Research Agent

The research agent searches for relevant information related to the generated research topics.

It uses external search tools to find:

* Articles
* Research papers
* Reports
* Websites
* Academic information
* Relevant statistics

The purpose is to provide the LLM with **fresh external information**.

---

## 3. Web Search Agent

The web search component uses **Tavily** to search the internet.

A simplified workflow is:

```text
Research Question
       ↓
Generate Search Query
       ↓
Tavily Search
       ↓
Search Results
       ↓
Relevant URLs
       ↓
Article Extraction
```

This prevents the system from relying exclusively on information stored in the language model.

---

## 4. Web Scraping / Extraction

After relevant webpages are discovered, the project can use **BeautifulSoup** to process webpage content.

The basic process is:

```text
URL
 ↓
HTTP Request
 ↓
HTML
 ↓
BeautifulSoup
 ↓
Extract Text
 ↓
Clean Content
 ↓
Send to AI Agent
```

The extracted information can then be analyzed by the research agents.

---

## 5. Analysis Agent

The analysis stage processes the collected research.

It can identify:

* Important findings
* Supporting evidence
* Contradictory evidence
* Patterns
* Risks
* Benefits
* Limitations
* Trends

This stage transforms raw web information into meaningful research findings.

---

## 6. Synthesis / Report Agent

After the different research stages finish, the system combines their findings.

The synthesis stage organizes the information into a coherent research structure.

For example:

```text
Introduction
      ↓
Background
      ↓
Research Findings
      ↓
Positive Effects
      ↓
Negative Effects
      ↓
Analysis
      ↓
Recommendations
      ↓
Conclusion
```

---

## 7. Critique / Evaluation Agent

One of the important features of this project is that the system does not simply generate a report and stop.

A separate evaluation stage reviews the generated research.

It evaluates areas such as:

* Comprehensiveness
* Evidence quality
* Analysis depth
* Organization
* Actionability
* Strengths
* Weaknesses
* Missing perspectives
* Research limitations
* Possible improvements

For example, the generated report may receive an evaluation such as:

```text
Comprehensiveness: 9/10
Evidence Quality: 8.5/10
Analysis Depth: 8/10
Organization: 9.5/10
Actionability: 8.5/10

Overall Score: 8.6/10
```

This creates a second level of quality control.

---

# 🔗 LangChain

**LangChain** provides the framework used to build the AI components of the application.

In this project, LangChain is useful for:

* Connecting the LLM with prompts.
* Creating agent logic.
* Managing tool interactions.
* Building processing chains.
* Structuring inputs and outputs.
* Connecting the model with external tools.

The overall concept is:

```text
Prompt
   ↓
LLM
   ↓
Agent
   ↓
Tools
   ↓
Research
   ↓
Analysis
```

---

# 🔀 LangGraph

**LangGraph** is used for orchestrating the multi-agent workflow.

Instead of manually calling every function one after another, the workflow can be represented as a graph.

Conceptually:

```text
START
  │
  ▼
Planner
  │
  ▼
Research
  │
  ▼
Analysis
  │
  ▼
Synthesis
  │
  ▼
Report
  │
  ▼
Critique
  │
  ▼
END
```

Each step can be represented as a node in the workflow.

The advantage is that the workflow becomes easier to:

* Organize
* Extend
* Debug
* Maintain
* Control
* Scale

---

# 🛠️ Tools Used

## Tavily

Tavily provides web search capabilities to retrieve relevant online information.

It allows the research agents to search for current information instead of depending entirely on the LLM's training data.

---

## BeautifulSoup

BeautifulSoup is used for processing HTML content.

It can extract useful text from webpages after they are retrieved.

---

## Streamlit

Streamlit provides the graphical interface for the application.

The user can:

```text
Open Application
      ↓
Enter Research Topic
      ↓
Start Research
      ↓
Wait for Agents
      ↓
View Results
      ↓
Read Generated Report
```

---

# 📁 Project Structure

```text
multi-agent-ai-research-assistant/
│
├── core/
│   ├── __init__.py
│   ├── agents.py
│   ├── pipeline.py
│   └── tools.py
│
├── outputs/
│   ├── research_report.md
│   ├── research_report_20260822_153552.md
│   ├── research_report_20260822_222814.md
│   └── ...
│
├── tests/
│   ├── __init__.py
│   ├── test_agents.py
│   └── test_tools.py
│
├── .env
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

---

# 📂 Directory Explanation

## `core/`

Contains the main AI and application logic.

### `agents.py`

Contains the definitions and configurations of the different AI agents.

Responsibilities include:

* Agent creation
* Agent prompts
* Model configuration
* Agent roles
* Agent behavior

---

### `pipeline.py`

Contains the workflow connecting different stages of the research system.

It manages how information moves through the research process.

Conceptually:

```text
Input
 ↓
Planner
 ↓
Researcher
 ↓
Analyzer
 ↓
Synthesizer
 ↓
Reporter
 ↓
Critic
 ↓
Output
```

---

### `tools.py`

Contains external tools used by the agents.

Examples include:

```text
Tavily Search
BeautifulSoup
Web Scraping
Content Extraction
```

Keeping tools separate makes the project easier to maintain.

---

# 📂 `outputs/`

Stores generated research results.

For example:

```text
research_report.md
research_report_20260822_153552.md
research_report_20260822_222814.md
research_report_20260822_230032.md
```

Timestamped filenames allow multiple research runs to be preserved.

---

# 📂 `tests/`

Contains automated tests.

### `test_agents.py`

Tests the behavior and configuration of agent-related functionality.

### `test_tools.py`

Tests external research tools and utility functions.

Testing helps ensure that changes to the project do not break existing functionality.

---

# 🖥️ `app.py`

`app.py` is the main application entry point.

It launches the Streamlit interface.

The general flow is:

```text
app.py
  ↓
User enters topic
  ↓
Pipeline starts
  ↓
Agents execute
  ↓
Research collected
  ↓
Report generated
  ↓
Result displayed
```

---

# 🔐 Environment Variables

API keys should never be hard-coded into the source code.

Create a `.env` file in the project root.

Example:

```env
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Use your actual API keys locally.

**Do not commit `.env` to GitHub.**

The `.gitignore` file should contain:

```gitignore
.env
__pycache__/
*.pyc
.venv/
venv/
```

---

# ⚙️ Installation

## Step 1 — Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/multi-agent-ai-research-assistant.git
```

Move into the project:

```bash
cd multi-agent-ai-research-assistant
```

---

# Step 2 — Create a Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate it:

### PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### CMD

```cmd
venv\Scripts\activate
```

---

# Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Step 4 — Configure API Keys

Create:

```text
.env
```

Then add:

```env
MISTRAL_API_KEY=your_key
TAVILY_API_KEY=your_key
```

---

# ▶️ Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Streamlit will provide a local URL similar to:

```text
http://localhost:8501
```

Open that URL in your browser.

---

# 🧪 Running Tests

Run the test suite using:

```bash
pytest
```

Or:

```bash
python -m pytest
```

The tests cover the project's agent and tool functionality.

---

# 📝 Example Research

### Input

```text
What is the impact of social media on the new generation?
```

### Processing

The system analyzes the question and generates research areas.

For example:

```text
Mental Health
Education
Social Development
Addiction
Attention
Cyberbullying
Positive Effects
Negative Effects
Policy
Recommendations
```

The research agents then search for relevant information.

---

# 📊 Generated Output

The final output can contain sections such as:

```text
Executive Summary

1. Introduction

2. Impact on Generation Z

3. Impact on Generation Alpha

4. General Trends and Concerns

5. Summary Table

6. Key Statistics

7. Evaluation of Sources

8. Analysis and Discussion

9. Challenges and Limitations

10. Recommendations

11. Conclusion

12. References
```

The system can additionally produce a critique of the generated research.

---

# 🔍 Example Output Analysis

For the example social-media research question, the system can identify several major themes:

### Mental Health

Potential areas investigated include:

* Anxiety
* Depression
* Self-esteem
* Social comparison
* Cyberbullying
* Sleep

### Education

The research can investigate:

* Attention
* Digital learning
* Multitasking
* Academic performance
* Educational content

### Social Development

The system can examine:

* Online communication
* Community building
* Social interaction
* Self-expression
* Digital relationships

### Positive Effects

The system also considers:

* Education
* Creativity
* Community support
* Access to information
* Communication

The system therefore attempts to produce a **balanced research report rather than automatically treating the subject as entirely positive or negative**.

---

# 🧩 Important Design Principle

A major principle of this project is:

> **Different tasks should be handled by specialized agents instead of forcing one agent to perform the entire research process.**

For example:

```text
Planner
   ↓
"What should we research?"

Researcher
   ↓
"What information exists?"

Analyzer
   ↓
"What does the information mean?"

Synthesizer
   ↓
"How can we combine the findings?"

Report Generator
   ↓
"How should we present the findings?"

Critic
   ↓
"How good is the final report?"
```

This separation makes the system easier to understand and extend.

---

# 🚀 Key Features

* 🤖 Multi-agent AI architecture
* 🔗 LangChain integration
* 🔀 LangGraph workflow orchestration
* 🧠 Mistral AI integration
* 🌐 Real-time web research
* 🔎 Tavily web search
* 🕷️ BeautifulSoup web scraping
* 📑 Automated report generation
* 📝 Markdown output
* 📊 Research quality evaluation
* 🔍 Source analysis
* ⚖️ Positive and negative perspective analysis
* 🧪 Automated testing
* 🖥️ Streamlit interface
* 🔐 Environment-based API key management
* 📂 Timestamped research outputs

---

# 📈 Advantages

## Automated Research

The system reduces the amount of manual searching required from the user.

## Specialized Agents

Each agent focuses on a particular responsibility.

## External Information

The system can retrieve information from online sources instead of relying exclusively on model knowledge.

## Structured Results

The final information is organized into a research-report format.

## Self-Evaluation

The critique stage provides an additional quality-control layer.

## Extensible Architecture

Additional agents and tools can be added without redesigning the entire application.

---

# ⚠️ Limitations

Although the system automates a significant portion of the research workflow, the generated output should still be reviewed by a human.

Potential limitations include:

* Search results may contain unreliable sources.
* Webpages can contain outdated information.
* AI-generated analysis can contain factual errors.
* Web scraping may fail when websites change their structure.
* Some websites block automated requests.
* Search engines may return incomplete information.
* LLMs can misinterpret research findings.
* Correlation can sometimes be incorrectly presented as causation.
* Generated citations and statistics should be independently verified before academic or professional use.

Therefore:

> **The system should be treated as a research assistant, not as a replacement for human verification.**

---

# 🔒 Security

API keys are stored in environment variables.

Never write API keys directly inside Python files.

Bad:

```python
api_key = "my-secret-api-key"
```

Better:

```python
import os

api_key = os.getenv("MISTRAL_API_KEY")
```

The `.env` file should remain local and should not be pushed to GitHub.

---

# 🧪 Testing Strategy

The project contains tests for major components.

```text
tests/
│
├── test_agents.py
└── test_tools.py
```

Testing focuses on:

### Agent Tests

* Agent initialization
* Agent configuration
* Expected responses
* Agent workflow behavior

### Tool Tests

* Search functionality
* Tool execution
* Web extraction
* Error handling

---

# 🔮 Future Improvements

The project can be extended with several features.

## 1. More Specialized Agents

Additional agents could handle:

```text
Fact Checker
Citation Verifier
Academic Paper Researcher
News Researcher
Data Analyst
Bias Detector
Plagiarism Checker
```

---

## 2. Better Source Verification

A future version could automatically verify:

* Source credibility
* Publication date
* Author information
* Citation accuracy
* Cross-source agreement

---

## 3. PDF Report Generation

The Markdown report could be converted into:

```text
PDF
DOCX
HTML
```

---

## 4. Citation Management

The system could automatically generate:

```text
APA
MLA
Chicago
IEEE
```

references.

---

## 5. Human-in-the-Loop Research

A future version could allow the user to review research findings before the final report is generated.

```text
Research
   ↓
Human Review
   ↓
Approved Sources
   ↓
Analysis
   ↓
Final Report
```

---

## 6. Persistent Research History

Research sessions could be stored in a database so users can:

* View previous reports
* Compare research runs
* Search previous topics
* Re-run old research

---

# 🏆 What This Project Demonstrates

This project demonstrates practical knowledge of:

### Python

* Functions
* Modules
* Environment variables
* File handling
* Testing
* Application structure

### LangChain

* LLM integration
* Prompt engineering
* Agents
* Tools
* Chains

### LangGraph

* Graph-based workflows
* Agent orchestration
* Multi-step execution
* State-based workflows

### AI Engineering

* Multi-agent architecture
* Tool calling
* Web research
* Information extraction
* AI-generated synthesis
* AI evaluation

### Software Engineering

* Modular project structure
* Separation of responsibilities
* Testing
* Configuration management
* Environment security

### Streamlit

* Interactive user interface
* User input handling
* Application execution
* Displaying generated results

---

# 📚 Technologies Used

| Technology    | Purpose                            |
| ------------- | ---------------------------------- |
| Python        | Core programming language          |
| LangChain     | LLM and agent framework            |
| LangGraph     | Multi-agent workflow orchestration |
| Mistral AI    | Language model                     |
| Tavily        | Web search                         |
| BeautifulSoup | Web scraping and HTML parsing      |
| Streamlit     | User interface                     |
| Pytest        | Testing                            |
| Markdown      | Research report format             |
| python-dotenv | Environment variable management    |

---

# 🗺️ High-Level Architecture

```text
                         USER
                           │
                           ▼
                    ┌─────────────┐
                    │  Streamlit  │
                    │     UI      │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   Planner   │
                    │    Agent    │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │  Research   │
                    │    Agents   │
                    └──────┬──────┘
                           │
                 ┌─────────┴─────────┐
                 ▼                   ▼
          ┌─────────────┐     ┌─────────────┐
          │   Tavily    │     │ BeautifulSoup│
          │    Search   │     │  Scraping   │
          └──────┬──────┘     └──────┬──────┘
                 │                   │
                 └─────────┬─────────┘
                           ▼
                    ┌─────────────┐
                    │  Analysis   │
                    │    Agent    │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │  Synthesis  │
                    │    Agent    │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   Report    │
                    │  Generator  │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   Critique  │
                    │    Agent    │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   Final     │
                    │   Report    │
                    └─────────────┘
```

---

# 📌 Example Use Cases

The system can be used for research topics such as:

```text
Impact of artificial intelligence on education

Future of renewable energy

Impact of social media on young people

Cybersecurity threats in modern organizations

Effects of remote work on productivity

Applications of AI in healthcare

Future of autonomous vehicles

Impact of climate change on agriculture
```

The same architecture can be applied to many research domains.

---

# 🤝 Contributing

Contributions are welcome.

To contribute:

```bash
git clone <repository-url>
```

Create a new branch:

```bash
git checkout -b feature/new-feature
```

Make your changes and test them:

```bash
pytest
```

Commit:

```bash
git add .
git commit -m "Add new research feature"
```

Push:

```bash
git push origin feature/new-feature
```

Then open a Pull Request.

---

# 📄 License

This project is intended for educational and research purposes.

Add an appropriate license to the repository if you plan to distribute the project publicly.

---

# 👨‍💻 Author

**Muhammad Abdullah Khalid**

Computer Science Student
AI / Generative AI Developer

---

# ⭐ Project Summary

The **Multi-Agent AI Research Assistant** demonstrates how modern AI frameworks can be combined to create an automated research workflow.

Instead of:

```text
Question → LLM → Answer
```

the project implements:

```text
Question
   ↓
Planning
   ↓
Research
   ↓
Web Search
   ↓
Information Extraction
   ↓
Multi-Agent Analysis
   ↓
Synthesis
   ↓
Report Generation
   ↓
Critique
   ↓
Final Research Report
```

This architecture demonstrates the practical use of **LangChain, LangGraph, LLMs, external tools, web research, agent orchestration, and automated evaluation** in a single AI application.
