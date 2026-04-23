# research-summary

Pretty-print a Hermes research findings JSON file in the terminal.

## Usage

    python3 summarize_findings.py [path-to-findings.json]

Defaults to `~/hermes-shared/research_human_facing_tools_findings.json`.

Expected schema:

    {
      "topic": "...",
      "summary": "...",
      "key_findings": ["..."],
      "recommended_approach": "...",
      "sources": ["https://..."]
    }

Exit codes: 0 ok, 1 file not found, 2 invalid JSON.
