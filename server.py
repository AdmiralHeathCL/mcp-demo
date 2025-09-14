# server.py
import os
import httpx
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv() 
mcp = FastMCP("Demo")

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
if not WEATHER_API_KEY:
    raise RuntimeError("Please set WEATHER_API_KEY in your environment")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
async def get_weather(city: str) -> dict:
    """
    tool name: "get_weather"
    args: {"city": "London"}
    returns: {"location": {...}, "current": {...}}
    """
    api_url = f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={city}&aqi=n"
    
    resp = httpx.get(api_url, timeout=5.0)
    resp.raise_for_status()
    data = resp.json()

    return {
        "city": city,
        "temperature": data["current"]["temp_c"],
        "condition": data["current"]["condition"]["text"],
        "humidity": data["current"]["humidity"],
        "cloud": data["current"]["cloud"],
        "localtime": data["location"]["localtime"]
    }

@mcp.resource("greeting://bim")
def get_greeting() -> str :
    """Return greetings to Bim."""
    return f"Hey Bim!"