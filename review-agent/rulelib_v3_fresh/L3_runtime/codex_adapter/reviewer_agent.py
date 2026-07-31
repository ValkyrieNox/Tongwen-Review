from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parent
RUNTIME_ROOT = SCRIPT_ROOT.parent
if str(RUNTIME_ROOT) not in sys.path:
    sys.path.insert(0, str(RUNTIME_ROOT))

from reviewer_mcp_server.reviewer_core import cli_main


if __name__ == "__main__":
    cli_main()
