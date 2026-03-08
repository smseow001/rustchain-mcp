"""
RustChain MCP Server
Query the RustChain blockchain from Claude Code

Install: claude mcp add rustchain-mcp python /path/to/rustchain_mcp/server.py
"""

import asyncio
from typing import Any
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
import urllib.request
import json

# Node endpoints
NODES = [
    "https://50.28.86.131",  # Primary
    "https://50.28.86.132",  # Backup 1
    "https://50.28.86.133",  # Backup 2
]

app = Server("rustchain-mcp")


def call_api(endpoint: str) -> dict:
    """Make API call with fallback to backup nodes"""
    for node in NODES:
        try:
            url = f"{node}{endpoint}"
            with urllib.request.urlopen(url, timeout=5) as response:
                return json.loads(response.read().decode())
        except Exception:
            continue
    return {"error": "All nodes failed"}


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools"""
    return [
        Tool(
            name="rustchain_health",
            description="Check RustChain node health across all attestation nodes",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="rustchain_balance",
            description="Check RTC balance for any wallet address",
            inputSchema={
                "type": "object",
                "properties": {
                    "wallet": {"type": "string", "description": "Wallet address or miner_id"}
                },
                "required": ["wallet"]
            }
        ),
        Tool(
            name="rustchain_miners",
            description="List active miners and their architectures",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="rustchain_epoch",
            description="Get current epoch info (slot, height, rewards)",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="rustchain_transfer",
            description="Send RTC to another wallet (requires private key)",
            inputSchema={
                "type": "object",
                "properties": {
                    "to": {"type": "string", "description": "Recipient wallet address"},
                    "amount": {"type": "number", "description": "Amount of RTC to send"}
                },
                "required": ["to", "amount"]
            }
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls"""
    
    if name == "rustchain_health":
        result = call_api("/health")
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    
    elif name == "rustchain_balance":
        wallet = arguments.get("wallet")
        result = call_api(f"/wallet/balance?miner_id={wallet}")
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    
    elif name == "rustchain_miners":
        result = call_api("/api/miners")
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    
    elif name == "rustchain_epoch":
        result = call_api("/epoch")
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    
    elif name == "rustchain_transfer":
        # Note: This requires wallet integration - placeholder for now
        return [TextContent(type="text", text="Transfer requires wallet integration. See README for details.")]
    
    return [TextContent(type="text", text="Unknown tool")]


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
