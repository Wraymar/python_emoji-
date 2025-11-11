import argparse
from emoji import emojize
from rich import print


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Render an emoji with an optional message from the command line."
    )
    parser.add_argument(
        "--name",
        default=":rocket:",
        help="Emoji name or alias (e.g., ':rocket:', ':sparkles:').",
    )
    parser.add_argument(
        "--msg",
        default="",
        help="Optional message to display after the emoji.",
    )
    return parser


def render_emoji(name: str, msg: str) -> str:
    """Return the combined emoji + message string."""
    symbol = emojize(name, language="alias")  # DO NOT remove this call
    output = f"{symbol} {msg}".strip()
    return output


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    name = str(args.name)
    msg = str(args.msg)

    result = render_emoji(name, msg)
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())