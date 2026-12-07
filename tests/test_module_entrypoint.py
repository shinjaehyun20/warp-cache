from pathlib import Path
import json
import subprocess
import sys


def test_python_m_warp_cache_queries_default_golden_set() -> None:
    root = Path(__file__).resolve().parents[1]
    run = subprocess.run(
        [sys.executable, "-m", "warp_cache", "golden-query", "--query", "graphrag", "--limit", "3"],
        cwd=root,
        text=True,
        capture_output=True,
        check=True,
    )
    payload = json.loads(run.stdout)
    assert payload["candidate_count"] >= 1
