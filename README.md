# Weather MCP

A Model Context Protocol (MCP) server that provides weather information for any location.

## Features

- Get current weather for any city or location
- Uses [wttr.in](https://wttr.in) as the weather data source
- Built with [FastMCP](https://github.com/modelcontextprotocol/python-sdk)

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager

## Installation

```bash
uv sync
```

## Usage

### Run the MCP server

```bash
uv run main.py
```

### Claude Desktop Configuration

Add this to your Claude Desktop config:

```json
{
  "mcpServers": {
    "weather": {
      "command": "uv",
      "args": ["run", "main.py"],
      "cwd": "/path/to/weather-mcp"
    }
  }
}
```

### Tool

**`weather(location)`** - Returns current weather for the given location.

```
Example: weather("London") → "London: ⛅ +12°C"
```
