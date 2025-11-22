MCP sc
D:\AgenticAI\development\adk\udemy_mcp_samples_main_original\mcp_streamable_http-main

delete 2-steam.... folder and make mcp server there

-------------------------------------------------------------------------
Steps:
1. Run MCP servers in http://ssss - TODO
2. Add these servers to one of the agent in multi-agent - integgrate 
-----------------------------------------------------------------

--------------------------------
## Running the MCP Client

1.  **Start the Streamable HTTP Servers:** Before running the web client, you must start the streamable HTTP server.
*** TO Run MCP server***
(multi-agent) PS D:\AgenticAI\anil_sc\multi-agent> uv run python 2-streamable-http-mcp-server-multi-agent/main.py> uv run python 2-streamable-http-mcp-server-multi-agent/main.py
-------------------------
Test MCP Server
1. Run MCP Server
2. Run MCP client to test MCP Server - Math server

******** Run MCP Server*****************Runs Both MCP SErver Math and Sqlite
STart the MCP server - Just run as Python file ->http://localhost:6000/mcp
(base) (multi-agent) PS D:\AgenticAI\anil_sc\multi-agent> uv run .\2-stre-streamable-htamable-http-mcp-server-multi-agent\main.py
---> http://localhost:6000/mcp

*********Run MCP Client as ADK Web__
 Run MCP CLient to test(within Agent) -> Runs 3 mcp server - Greeting, Math and Sql
 Open new terminal 
 (base) (multi-agent) PS D:\AgenticAI\anil_sc\multi-agent> adk web  mcp_client
 ----> For local testing, access at http://127.0.0.1:8000





