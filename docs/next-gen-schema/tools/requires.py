"""Make NetworkX importable for the scripts that read the merged graph.

foundation.py builds the graph with NetworkX. When the running interpreter lacks it, the
calling script is re-run once under `uv` with NetworkX supplied, so `python3 <script>` keeps
working on a machine that has uv.
"""
import os
import sys

SPEC = "networkx>=3.4,<4"


def networkx():
    try:
        import networkx  # noqa: F401
    except ImportError:
        if os.environ.get("CDE_NETWORKX_REEXEC"):
            raise
        os.environ["CDE_NETWORKX_REEXEC"] = "1"
        os.execvp("uv", ["uv", "run", "--quiet", "--no-project", "--with", SPEC, "python", sys.argv[0], *sys.argv[1:]])
