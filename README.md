# RustChain MCP Server 🤖⛓️

MCP Server for querying RustChain blockchain directly from Claude Code.

## Installation

```bash
# Install dependencies
pip install mcp

# Add to Claude Code
claude mcp add rustchain-mcp python /path/to/rustchain_mcp/server.py
```

## Available Tools

### rustchain_health
Check node health across all attestation nodes.

### rustchain_balance
Check RTC balance for any wallet address.

```python
# Example
rustchain_balance(wallet="your_wallet_address")
```

### rustchain_miners
List active miners and their architectures.

### rustchain_epoch
Get current epoch info (slot, height, rewards).

### rustchain_transfer
Send RTC to another wallet (requires private key configuration).

## Configuration

The server connects to these nodes:
- Primary: https://50.28.86.131
- Backup 1: https://50.28.86.132
- Backup 2: https://50.28.86.133

## Development

```bash
# Test locally
python server.py
```

## License

MIT
