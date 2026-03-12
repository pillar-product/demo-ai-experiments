from langchain.tools import tool


@tool
def web_search(query: str) -> str:
    """Search the web for current information on a topic.
    Use this when the user asks about recent events or data not in the knowledge base."""
    # TODO: hook up to SerpAPI or similar
    raise NotImplementedError("web search not wired up yet")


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
    # TODO: connect to fund DB — need to get read-only creds from ops
    raise NotImplementedError("fund data lookup not connected")


@tool
def get_market_data(ticker: str) -> str:
    """Get current market data for a stock or index ticker."""
    # TODO: Bloomberg API? or maybe just use yfinance for now
    raise NotImplementedError("market data not connected")
