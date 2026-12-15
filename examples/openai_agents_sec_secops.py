"""Connect OpenAI Agents SDK to live SEC 8-K, Form 4, and CISA KEV MCP tools.

pip install openai-agents
export OPENAI_API_KEY="sk-..."
export APIFY_TOKEN="apify_api_..."
python examples/openai_agents_sec_secops.py
"""

import asyncio
import os
from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

ACTORS = ",".join([
    "vimplement/sec-form-8k-material-events-api",
    "vimplement/sec-form-4-insider-trading-api",
    "vimplement/cisa-kev-nvd-cve-vulnerabilities-api",
])
MCP_URL = f"https://mcp.apify.com/?actors={ACTORS}"


async def main() -> None:
    apify_token = os.environ["APIFY_TOKEN"]
    async with MCPServerStreamableHttp(
        name="vimplement-sec-secops",
        params={
            "url": MCP_URL,
            "headers": {"Authorization": f"Bearer {apify_token}"},
            "timeout": 60,
        },
        cache_tools_list=True,
    ) as mcp_server:
        agent = Agent(
            name="SecOps and SEC Filing Analyst",
            instructions=(
                "Use the connected vimplement MCP tools to fetch live SEC Form 8-K "
                "Item 1.05 cyber disclosures, Form 4 insider buys, and CISA KEV "
                "ransomware-linked vulnerabilities. Cite filing dates and CVE IDs."
            ),
            mcp_servers=[mcp_server],
        )
        result = await Runner.run(
            agent,
            "List the 5 most recent CISA KEV ransomware-confirmed vulnerabilities "
            "and any SEC Form 8-K Item 1.05 cyber filings from the last 14 days.",
        )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
