"""Tool definitions for the RAG chatbot agent."""

from langchain.tools import tool


@tool
def web_search(query: str) -> str:
    """Search the web for current information on a topic.
    Use this when the user asks about recent events or data not in the knowledge base."""
    # Placeholder — would integrate with search API
    return f"Search results for: {query}"


@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression.
    Use this for calculations like returns, ratios, or percentage changes."""
    try:
        result = eval(expression)  # noqa: S307
        return str(result)
    except Exception as e:
        return f"Error: {e}"


@tool
def lookup_fund_data(fund_name: str) -> str:
    """Look up performance data for a specific fund.
    Returns NAV, AUM, YTD return, and inception date."""
    # Placeholder — would query fund database
    return f"Fund data for {fund_name}: NAV $100.52, AUM $2.3B, YTD +7.8%"


@tool
def get_market_data(ticker: str) -> str:
    """Get current market data for a stock or index ticker.
    Returns price, daily change, and volume."""
    # Placeholder — would query market data API
    return f"Market data for {ticker}: $150.23, +1.2%, Vol 45.2M"
