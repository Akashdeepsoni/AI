import sys
from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient


client = MultiServerMCPClient(
    {
        "time_server": {
            "transport": "stdio",
            "command": sys.executable,
            "args": [
                str(Path(__file__).with_name("server.py"))
            ]
        }
    }
)
