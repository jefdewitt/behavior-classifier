"""Run the unchanged POC 2 runner with a local Ollama model, thinking mode fixed off.

The POC 2 Ollama provider is reused unchanged except that `think=False` is passed, so hybrid
reasoning models (e.g. Qwen3) run in one fixed, non-thinking mode like llama3.2.

    python final_proj/scripts/run_local.py --model qwen3:8b --no-think --experiments A B
    python final_proj/scripts/run_local.py --model llama3.2 --input final_proj/data/triplets_eval.json --out-dir final_proj/results/eval

Without --no-think the POC 2 Ollama provider is used exactly as-is (how llama3.2 was run).
"""

import argparse
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "pipeline"))
from llm_providers import OllamaProvider  # noqa: E402
from multi_agent_cot_baseline import run  # noqa: E402


class NoThinkOllama(OllamaProvider):
    def chat(self, system, user, response_model=None):
        response = self._client.chat(
            model=self.model,
            options={k: v for k, v in self.options.items() if k != "think"},
            think=False,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            format=response_model.model_json_schema() if response_model else None,
        )
        return response["message"]["content"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--experiments", nargs="+", default=["A", "B"])
    parser.add_argument("--input", type=Path, default=REPO / "final_proj/data/triplets.json")
    parser.add_argument("--out-dir", type=Path, default=REPO / "final_proj/results")
    parser.add_argument("--no-think", action="store_true", help="Fix hybrid reasoning models (Qwen3) to non-thinking mode.")
    args = parser.parse_args()

    if args.no_think:
        provider = NoThinkOllama(args.model)
        provider.options = {**provider.options, "think": False}  # recorded in the results file
    else:
        provider = OllamaProvider(args.model)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for experiment in args.experiments:
        out = args.out_dir.resolve() / f"cond_{experiment}_{args.model.replace(':', '-')}.json"
        run(args.input.resolve(), out, None, experiment, provider)


if __name__ == "__main__":
    main()
