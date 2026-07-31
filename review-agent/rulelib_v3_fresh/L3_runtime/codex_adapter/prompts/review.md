# Review Prompt

Goal: review a Lean diff against the frozen mathlib rules MCP server.

Procedure:

1. Inspect the diff and identify 2-5 likely relevant angles.
2. For each angle, call `search_rules` with concrete query terms from the diff.
3. For each likely finding, call `get_rule` and then `get_source_excerpt` for supporting provenance.
4. Emit comments only when the diff appears to violate or risk violating a retrieved rule.

Comment format:

- `rule_id`: ...
- `severity`: ...
- `statement`: ...
- `why_it_applies`: ...
- `source_excerpt`: ...
