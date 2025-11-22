import sys
import threading

from math_mcp_server import main as math_server_main
from sqllite_mcp_server import main as sql_server_main
from searchindex_mcp_server import main as searchindex_server_main

def main():
    args = ["--log-level", "DEBUG"]
    
    # # Start math server in a thread
    math_thread = threading.Thread(target=math_server_main, args=(args,), kwargs={'standalone_mode': False})
    math_thread.start()
    
    # # Start SQL server in a thread
    sql_thread = threading.Thread(target=sql_server_main, args=(args,), kwargs={'standalone_mode': False})
    sql_thread.start()
    
    # Start SQL server in a thread
    searchindex_thread = threading.Thread(target=searchindex_server_main, args=(args,), kwargs={'standalone_mode': False})
    searchindex_thread.start()
    
    # Wait for both threads to finish (they won't, as servers run indefinitely)
    math_thread.join()
    sql_thread.join()
    searchindex_thread.join()
    
if __name__ == "__main__":
    main()  # type: ignore