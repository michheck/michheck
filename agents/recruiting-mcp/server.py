from mcp.server.fastmcp import FastMCP
from math import ceil
mcp=FastMCP("Recruiting Utilities")

@mcp.tool()
def hiring_funnel(hires:int, acceptance:float, final_to_offer:float, screen_to_final:float, prospect_to_screen:float)->dict:
    """Calculate required pipeline counts. Rates are fractions between 0 and 1."""
    if hires<1 or any(not 0<r<=1 for r in (acceptance,final_to_offer,screen_to_final,prospect_to_screen)):
        raise ValueError("Positive hires and rates in (0,1] required")
    result={"hires":hires}
    n=hires
    for label,rate in zip(("offers","final_interviews","screens","prospects"),(acceptance,final_to_offer,screen_to_final,prospect_to_screen)):
        n=ceil(n/rate)
        result[label]=n
    return result

@mcp.tool()
def boolean_group(terms:list[str])->str:
    """Create an OR group from alternative job titles or skills."""
    clean=[t.replace('"','').strip() for t in terms if t.strip()]
    return "("+" OR ".join('"'+t+'"' for t in clean)+")" if clean else ""

if __name__=="__main__":
    mcp.run(transport="stdio")
