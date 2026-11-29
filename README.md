# Deep Agents Research Assistant

An AI-powered research assistant built using Deep Agents, LangGraph, Ollama and Streamlit.

## Features

- Local AI inference using Ollama
- Deep Agents framework
- Research report generation
- Streamlit web interface
- Download reports in Markdown format
- No paid API key required

## Technology Stack

- Python
- Deep Agents
- LangGraph
- LangChain Ollama
- Qwen 2.5
- Streamlit

## Installation

1. Clone the repository.
2. Create a virtual environment:

   python -m venv venv

3. Activate:

   .\venv\Scripts\Activate.ps1

4. Install packages:

   pip install -r requirements.txt

5. Make sure Ollama is running and download the model:

   ollama pull qwen2.5:1.5b-instruct

6. Start the application:

   streamlit run app.py

## Usage

Enter a research topic and click Generate Research Report.
Download the generated Markdown report.

## Security

Never upload API keys, .env files, or virtual environments.

## Project

Personal AI Engineering Portfolio Project.
