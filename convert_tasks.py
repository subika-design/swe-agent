"""Convert task JSONL files to SWE-agent format."""

import argparse
import json
from pathlib import Path


def convert_tasks(src: Path, out: Path) -> None:
    with src.open() as f, out.open("w") as w:
        for line in f:
            row = json.loads(line)
            iid = row["instance_id"]
            w.write(
                json.dumps(
                    {
                        "instance_id": iid,
                        "problem_statement": row["problem_statement"],
                        "image_name": f"sweb.eval.x86_64.{iid}:latest",
                        "repo_name": "testbed",
                        "base_commit": row["base_commit"],
                    }
                )
                + "\n"
            )


def get_cli_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Path to the input JSONL file")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Path to the output JSONL file (default: <input_stem>_sweagent<suffix>)",
    )
    return parser


def main() -> None:
    args = get_cli_parser().parse_args()
    out = args.output or args.input.with_name(f"{args.input.stem}_sweagent{args.input.suffix}")
    convert_tasks(args.input, out)


if __name__ == "__main__":
    main()
