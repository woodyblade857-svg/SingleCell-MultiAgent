# Single-Cell Multi-Agent Automation System

This project implements an automated bioinformatics pipeline using LLM agents to coordinate complex single-cell transcriptomics tasks.

## System Roles
- **Lead Architect**: Plans the workflow.
- **Execution Engineer**: Interacts with the local R environment.
- **Insight Specialist**: Provides biological interpretation.

## Requirements
- **Python 3.10+**
- **R 4.0+** with `Seurat`, `CellChat`, `clusterProfiler` installed.

## Getting Started
1. Install Python dependencies: `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in environment variables.
3. Place your data in `data/input.rds`.
4. Run: `python main_agent_system.py`