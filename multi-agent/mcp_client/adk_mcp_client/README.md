# ADK Web Client

This directory contains a client that can be run with the `adk web` command.

## Running the Client

1.  **Start the Streamable HTTP Servers:** Before running the web client, you must start the two streamable HTTP servers. Open two separate terminals and run the commands as described in their readme file.

2.  **Run the ADK Web Client:** Once the servers are running, you can start the web client. Run the following command from the root of the `mcp_streamable_http` project directory:

    ```bash
    adk web ./universal_client 
    adk web  mcp_client 
    ```

    Choose the 2-adk-web-client agent in the adk web UI
    -----------------------------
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
