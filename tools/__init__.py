"""Self-Storage Blog Engine - Tools

Python utilities the multi-agent pipeline calls via Bash. Each tool is a CLI
script with a stable JSON output contract.

Tools:
    ai_heuristic        Local AI-tells detection (run before Originality.ai)
    citation_check      Verify cited URLs resolve and capture their freshness
    flesch_score        Flesch reading ease scoring
    schema_validate     JSON-LD validation (schema.org structural rules)
    serp_fetch          Live SERP via SerpAPI or DataForSEO
    web_fetch_clean     Fetch + readability extraction
    review_pull         Pull Google reviews via SerpAPI Local
    benchmark           Engine vs vanilla scoring runner
"""

__version__ = "1.0.0"
