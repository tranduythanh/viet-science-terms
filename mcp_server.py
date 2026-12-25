"""Optional local MCP server: the SDK is installed separately, no remote API."""
from mcp.server.fastmcp import FastMCP
from glossary import lookup, search, check

mcp = FastMCP('Viet Science Terms')

@mcp.tool()
def lookup_term(query: str) -> list[dict]:
    """Find exact English/Vietnamese term; results include review status."""
    return lookup(query)

@mcp.tool()
def search_terms(query: str) -> list[dict]:
    """Search short term labels or domains, not an official standards registry."""
    return search(query)

@mcp.tool()
def check_terminology(text: str) -> list[dict]:
    """Flag alternative spellings for human review, without automatic replacement."""
    return check(text)

if __name__ == '__main__':
    mcp.run(transport='stdio')
