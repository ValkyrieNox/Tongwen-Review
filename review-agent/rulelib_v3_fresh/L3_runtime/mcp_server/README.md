# MCP Server

Runtime server for querying frozen mathlib review rules over stdio MCP.

## Launch

```bash
python server.py
```

## Validation

```bash
python test_mcp.py
```

The runtime data store lives in `data/rules.sqlite` and is rebuilt by `python build/build_l3.py`.
