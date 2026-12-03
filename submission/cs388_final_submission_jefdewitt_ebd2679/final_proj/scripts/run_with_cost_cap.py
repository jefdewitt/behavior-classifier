"""Run the unchanged POC 2 runner with the Anthropic provider under a dollar cap.

The runner and provider are imported unchanged. This wrapper only observes each API response's
token usage and stops the run before spending would exceed the cap. Usage is saved next to the results.

    python final_proj/scripts/run_with_cost_cap.py --cap 12 --experiments A B
"""

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "pipeline"))
from llm_providers import create_provider  # noqa: E402
from multi_agent_cot_baseline import run  # noqa: E402

PRICE_PER_MTOK = {"input": 4.00, "output": 20.00}  # Claude Opus 5.5, Anthropic API list price


class CostCapExceeded(RuntimeError):
    pass


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cap", type=float, required=True, help="Dollar cap across all experiments in this invocation.")
    parser.add_argument("--experiments", nargs="+", default=["A", "B"])
    parser.add_argument("--input", type=Path, default=REPO / "final_proj/data/triplets.json")
    parser.add_argument("--out-dir", type=Path, default=REPO / "final_proj/results")
    args = parser.parse_args()

    provider = create_provider("anthropic")
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    usage = {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cost_usd": 0.0}
    margin = 0.30  # stop early enough that one more call can't cross the cap

    def wrap(method):
        def wrapped(*a, **kw):
            if usage["cost_usd"] > args.cap - margin:
                raise CostCapExceeded(f"Stopping: ${usage['cost_usd']:.2f} spent, cap ${args.cap:.2f}")
            response = method(*a, **kw)
            u = response.usage
            inp = u.input_tokens + (u.cache_creation_input_tokens or 0) + (u.cache_read_input_tokens or 0)
            usage["calls"] += 1
            usage["input_tokens"] += inp
            usage["output_tokens"] += u.output_tokens
            usage["cost_usd"] = (usage["input_tokens"] * PRICE_PER_MTOK["input"] + usage["output_tokens"] * PRICE_PER_MTOK["output"]) / 1e6
            return response
        return wrapped

    messages = provider._client.messages
    messages.create = wrap(messages.create)
    messages.parse = wrap(messages.parse)

    per_experiment = {}
    try:
        for experiment in args.experiments:
            before = dict(usage)
            out = out_dir / f"cond_{experiment}_{provider.model}.json"
            run(args.input.resolve(), out, None, experiment, provider)
            per_experiment[experiment] = {k: usage[k] - before[k] for k in usage}
    finally:
        record = {"model": provider.model, "options": provider.options, "price_per_mtok": PRICE_PER_MTOK,
                  "cap_usd": args.cap, "total": usage, "per_experiment": per_experiment}
        (out_dir / f"usage_{provider.model}.json").write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
