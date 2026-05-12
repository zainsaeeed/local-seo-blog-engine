# Tools

Python utilities the multi-agent pipeline calls via Bash. Each tool is a CLI script with a stable JSON output contract. None of these tools have side effects beyond writing the output file.

## Tool list

| Tool | Purpose | Required env vars |
|------|---------|-------------------|
| `ai_heuristic.py` | Local AI-tells detection (run before Originality.ai) | none |
| `citation_check.py` | Verify cited URLs resolve | none |
| `flesch_score.py` | Flesch reading ease scoring | none |
| `schema_validate.py` | JSON-LD structural validation | none |
| `serp_fetch.py` | Live Google SERP via SerpAPI or DataForSEO | `SERPAPI_KEY` or `DATAFORSEO_LOGIN`+`DATAFORSEO_PASSWORD` |
| `web_fetch_clean.py` | Fetch URL + extract structure | none |
| `review_pull.py` | Pull Google reviews via SerpAPI Local | `SERPAPI_KEY` |
| `benchmark.py` | Engine vs vanilla scoring runner | none (delegates to other tools) |

## Usage from agents

Agents invoke tools via Bash. Example from the ai-detector agent:

```bash
python tools/ai_heuristic.py --input output/<slug>/04_amplified.md --output output/<slug>/05a_ai_heuristic_report.json
```

Tools follow a consistent CLI shape:
- `--input` (or `--query`, `--url`, `--place-id`)
- `--output`
- Other flags as documented in each tool's docstring

## Stability contract

The JSON output schemas of these tools are versioned. If you change an output schema, bump the version in `tools/__init__.py` and update every agent that reads it.

## Adding a new tool

1. Create `tools/<tool_name>.py` with the same CLI shape.
2. Add a one-line docstring at the top describing purpose.
3. Add the entry to this README and the table above.
4. Add a corresponding agent or update an existing agent to call it.
5. Add a smoke test in `tests/`.

## Smoke testing

```bash
python -c "from tools import ai_heuristic, schema_validate, flesch_score, citation_check, benchmark, serp_fetch, web_fetch_clean, review_pull; print('OK')"
```

If any tool fails to import, the pipeline cannot run. CI should run this on every commit.
