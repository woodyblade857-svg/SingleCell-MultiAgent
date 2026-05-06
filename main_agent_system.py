import os
import subprocess
from langchain.tools import tool
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI

# Configuration: Set your OpenAI API Key here or via environment variable
# os.environ["OPENAI_API_KEY"] = "your-api-key-here"

# Initialize LLM
llm = ChatOpenAI(model="gpt-4o", temperature=0.1)

# ==========================================
# 1. Defined Bioinformatics Tools
# ==========================================
@tool("Run_KEGG_Analysis")
def run_kegg_tool(rds_path: str, output_dir: str) -> str:
    """Performs KEGG pathway enrichment analysis on single-cell data (RDS format)."""
    try:
        os.makedirs(output_dir, exist_ok=True)
        # Execute R script
        result = subprocess.run(['Rscript', 'scripts/run_kegg.R', rds_path, output_dir], 
                               capture_output=True, text=True)
        if result.returncode != 0:
            return f"KEGG Error: {result.stderr}"
        return f"KEGG Execution Log: {result.stdout}"
    except Exception as e:
        return f"System Error during KEGG: {str(e)}"

@tool("Run_CellChat_Analysis")
def run_cellchat_tool(rds_path: str, output_dir: str) -> str:
    """Performs CellChat cell-cell communication analysis on single-cell data (RDS format)."""
    try:
        os.makedirs(output_dir, exist_ok=True)
        # Execute R script
        result = subprocess.run(['Rscript', 'scripts/run_cellchat.R', rds_path, output_dir], 
                               capture_output=True, text=True)
        if result.returncode != 0:
            return f"CellChat Error: {result.stderr}"
        return f"CellChat Execution Log: {result.stdout}"
    except Exception as e:
        return f"System Error during CellChat: {str(e)}"

# ==========================================
# 2. Define Specialist Agents
# ==========================================
bio_planner = Agent(
    role='Lead Bioinformatics Architect',
    goal='Analyze user requests and design a rigorous analytical pipeline.',
    backstory='Expert in single-cell genomics with deep knowledge of Seurat and pathway analysis logic.',
    verbose=True,
    allow_delegation=True,
    llm=llm
)

bio_executor = Agent(
    role='Bioinformatics Execution Engineer',
    goal='Execute local R/Python tools and process genomic data accurately.',
    backstory='Automation specialist who translates plans into tool calls and monitors execution logs.',
    tools=[run_kegg_tool, run_cellchat_tool],
    verbose=True,
    allow_delegation=False,
    llm=llm
)

bio_reviewer = Agent(
    role='Biological Insight Specialist',
    goal='Interpret analytical results and write comprehensive biological reports.',
    backstory='Translates computational outputs into meaningful biological insights for researchers.',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# ==========================================
# 3. Task Orchestration
# ==========================================
def run_sc_automation(query: str):
    plan_task = Task(
        description=f'User Request: "{query}". Create a step-by-step execution plan specifying tool inputs and outputs.',
        expected_output='A structured plan listing tool sequences and parameters.',
        agent=bio_planner
    )

    execute_task = Task(
        description='Follow the plan to invoke KEGG or CellChat tools. Monitor outputs in the ./results directory.',
        expected_output='Confirmation of successful execution and log summary.',
        agent=bio_executor
    )

    report_task = Task(
        description='Summarize the findings. Explain the KEGG pathways and CellChat networks found in the results.',
        expected_output='A final biological interpretation report in Chinese.',
        agent=bio_reviewer
    )

    sc_crew = Crew(
        agents=[bio_planner, bio_executor, bio_reviewer],
        tasks=[plan_task, execute_task, report_task],
        process=Process.sequential
    )
    
    return sc_crew.kickoff()

if __name__ == "__main__":
    user_query = "Please run KEGG and CellChat analysis for the data in ./data/input.rds and save to ./results."
    result = run_sc_automation(user_query)
    print("\n\n--- FINAL REPORT ---\n")
    print(result)