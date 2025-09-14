<h1 align="center">
  <br>
  Python MCP server on Deepchat
  <br>
</h1>

<h4>
  A full-step MCP Python SDK can be found at: https://github.com/modelcontextprotocol/python-sdk
</h4>

## Overview

A basic MCP server demo that implements the following service:

* Tools
  - add
  - get_weather
* Resources
  - greeting

## Installation

Create a virtual environment and install dependencies:

```bash
uv venv
uv pip install -r pyproject.toml
```

Or if you want to install MCP manually:

```bash
pip install "mcp[cli]"
```

To use the get_weather tool, [weather-api-key](https://www.weatherapi.com/) needs to be filled in .env

## Deepchat Setup

* Download and setup [Deepchat](https://deepchat.thinkinai.xyz/)
* Click on Settings > MCP Settings > Add Server > Skip to Manual Configuration
* Configurations:
  - Server Type: Stdio
  - Command: python
  - Arguments: your\path\to\mcp-demo\main.py (**Important:** After enter the path, hit Space or Enter, or it will not be saved)
  - Auto Approve: All
* After successful setup, you should see your mcp server in Server List > Custom Servers
* Click on Start Server button to start your mcp server. You can also start the server by clicking on the "**hammer icon**" inside chatbox.
* After server start, you can find your active functions in tools, prompts and resources. In the case of the code provided, you should see add and get_weather functions in **Tools** and greeting://bim in **Resources**.

For more information please check [Deepchat MCP User Manual](https://github.com/ThinkInAIXYZ/deepchat/wiki/MCP-%E4%BD%BF%E7%94%A8%E6%89%8B%E5%86%8C)
