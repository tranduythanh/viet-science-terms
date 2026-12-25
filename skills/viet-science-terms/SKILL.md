---
name: viet-science-terms
description: Look up and audit Vietnamese scientific terminology for translations, video narration, subtitles, papers, and software while preserving scientific meaning and review status.
---

1. Read `docs/terms.json` in the Viet Science Terms repository or call its read-only `lookup_term` / `search_terms` MCP tools.
2. Select by meaning and field, not string matching alone. Use the English term in parentheses on first use when appropriate.
3. `proposed` entries are suggestions, not established standards. Preserve a legitimate alternate if context warrants it and report ambiguity. Never convert a quantile value to its probability level or alter scientific claims merely to standardize words.
4. Use `check_terminology` or offline CLI for advisory review of a draft. Avoid automatic global replacement. Return proposed edits, reasons and source links.
5. For mathematical terms, prioritize individual reference checks against the 1976 Vietnamese–English mathematics dictionary named in `SOURCES.md` when the user has authorized local access; never bundle the PDF or extracted dictionary. Check modern usage too. Cite edition/page only when actually consulted.
6. Add missing concepts as proposals via human-reviewed PR. Never invent sources or bulk-import a copyrighted glossary. Only use independently licensed data with verified provenance.
