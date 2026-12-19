from datetime import datetime
from fastmcp import FastMCP
import random, secrets, string, sys

mcp = FastMCP(
    "Time Server"
)


@mcp.tool
def current_time() -> str:
    """Returns the current date and time"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@mcp.tool
def roll_dice() -> int:
    """Rolls a six sided dice"""
    return random.randint(1, 6)


@mcp.tool
def generate_password(length: int = 12) -> str:
    """Generates a random password"""
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(alphabet) for _ in range(length))


if __name__ == "__main__":
    # stdout is the MCP protocol channel over stdio, so log to stderr
    print("Starting Time Server...", file=sys.stderr)
    mcp.run()
