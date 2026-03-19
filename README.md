# MCP Workshop: Model Context Protocol

A 1-hour guided workshop for ML engineers on the Model Context Protocol (MCP) — the open standard for connecting LLM applications to external tools and data sources.

## What You'll Learn

- What MCP is and the problem it solves (the M×N integration problem)
- Tool use / function calling fundamentals
- MCP architecture: hosts, clients, servers, and transports
- The three MCP primitives: tools, resources, and prompts
- How to build an MCP server with the Python SDK (`FastMCP`)
- How to build an MCP client that connects and discovers capabilities
- How to wire MCP into an LLM (Ollama) with a complete agentic loop
- The real-world MCP ecosystem (Claude Desktop, VS Code, community servers)

## Prerequisites

- Python 3.11+
- Ollama installed locally with `llama3.2` model pulled
- Familiarity with LLM APIs

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Pull the Ollama model if you don't have it
ollama pull llama3.2
```

## Running the Workshop

```bash
jupyter notebook mcp_workshop.ipynb
```

## Files

| File | Description |
|------|-------------|
| `mcp_workshop.ipynb` | Main workshop notebook (guided walkthrough) |
| `server_basic.py` | Minimal MCP server (created by notebook) |
| `server_full.py` | Complete MCP server with tools, resources, prompts (created by notebook) |
| `requirements.txt` | Python dependencies |
