"""Dependency-free baseline evaluation runner."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="baseline")
    args = parser.parse_args()
    items = [json.loads(line) for line in (Path(__file__).parent / "golden.jsonl").read_text().splitlines()]
    report = {"config": args.config, "questions": len(items), "recall_at_5": 0.0, "groundedness": 0.0, "p50_latency_ms": 0.0, "p95_latency_ms": 0.0, "cost_per_answer_usd": 0.0}
    out = Path(__file__).parent / "results"
    out.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    (out / f"{stamp}.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    (out / f"{stamp}.md").write_text("# Evaluation report\n\nBaseline requires a downloaded corpus and verified golden references.\n", encoding="utf-8")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
