# Agentic AI Advanced

This repository provides an advanced agentic AI framework powered by modular agents and tool integrations.

## Features
- Main and sub agents, memory management, and learning modules
- Web dashboard powered by Streamlit
- Extensible tools for AI workflows

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the dashboard:
   ```bash
   streamlit run app.py
   ```

## Directory Structure

- app.py                 - Web dashboard entrypoint
- agents/
    - main_agent.py       - Main agent logic
    - sub_agent.py        - Secondary agent logic
    - memory.py           - Memory management
    - learning.py         - Agent learning algorithms
- tools/
    - search_tool.py      - Example tool integration
- requirements.txt       - Python package requirements
