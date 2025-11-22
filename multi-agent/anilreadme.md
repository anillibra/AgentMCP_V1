1. Activated the virtual environment from the root directory:
```bash
# macOS/Linux:
source ../.venv/bin/activate
# Windows CMD:
..\.venv\Scripts\activate.bat
# Windows PowerShell:
..\.venv\Scripts\Activate.ps1

## Running the Example

To run the multi-agent example:

1. Navigate to the 6-multi-agent directory containing your agent folders.

2. Start the interactive web UI:
```bash
adk web

what is the news
==================================================
Test MCP Server
1. Run MCP Server
2. Run MCP client to test MCP Server - Math server


 -------------------------------------------------------------------------------------------------
 - To ****Run MCP server's(Math, Sqlite, SearchIndex)**** just execute single main.py file & will spinup all servers
 (base) (multi-agent) PS D:\AgenticAI\anil_sc\multi-agent>uv run 2-streamable-http-mcp-server-multi-agent\main.py
 will spin 3 servers
 
 - Spin up ****Mcp Client*** - Agent
  (base) (multi-agent) PS D:\AgenticAI\anil_sc\multi-agent> adk web  mcp_client
     For local testing, access at http://127.0.0.1:8000
 
 
 *** To kill Process Port
 for /f "tokens=5" %a in ('netstat -ano ^| findstr :8000') do taskkill /F /PID %a
 