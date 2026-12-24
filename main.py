import argparse
from datetime import datetime
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.environ.get("PIXELA_USERNAME", "cr8tivedav")
TOKEN = os.environ.get("TOKEN")
DEFAULT_GRAPH_ID = "graph1"
PIXELA_ENDPOINT = "https://pixe.la/v1/users"


def require_token() -> str:
    if not TOKEN:
        print("Error: TOKEN is missing. Add TOKEN=... to your .env file.", file=sys.stderr)
        sys.exit(1)
    return TOKEN


def get_headers() -> dict:
    return {"X-USER-TOKEN": require_token()}


def resolve_date(date_str: str | None) -> str:
    """Return YYYYMMDD for today, or validate a user-provided YYYYMMDD date."""
    if not date_str:
        return datetime.now().strftime("%Y%m%d")
    try:
        datetime.strptime(date_str, "%Y%m%d")
    except ValueError:
        print("Error: --date must be in YYYYMMDD format (e.g. 20261224).", file=sys.stderr)
        sys.exit(1)
    return date_str


def cmd_init_user(_args: argparse.Namespace) -> None:
    payload = {
        "token": require_token(),
        "username": USERNAME,
        "agreeTermsOfService": "yes",
        "notMinor": "yes",
    }
    response = requests.post(url=PIXELA_ENDPOINT, json=payload, timeout=15)
    print(f"[{response.status_code}] {response.text}")


def cmd_init_graph(args: argparse.Namespace) -> None:
    url = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs"
    payload = {
        "id": args.id,
        "name": args.name,
        "unit": args.unit,
        "type": args.type,
        "color": args.color,
    }
    response = requests.post(url=url, json=payload, headers=get_headers(), timeout=15)
    print(f"[{response.status_code}] {response.text}")
    if response.ok:
        print(f"View graph: {PIXELA_ENDPOINT}/{USERNAME}/graphs/{args.id}.html")


def cmd_log(args: argparse.Namespace) -> None:
    url = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{args.graph}"
    payload = {
        "date": resolve_date(args.date),
        "quantity": str(args.quantity),
    }
    response = requests.post(url=url, json=payload, headers=get_headers(), timeout=15)
    print(f"[{response.status_code}] {response.text}")


def cmd_update(args: argparse.Namespace) -> None:
    date = resolve_date(args.date)
    url = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{args.graph}/{date}"
    payload = {"quantity": str(args.quantity)}
    response = requests.put(url=url, json=payload, headers=get_headers(), timeout=15)
    print(f"[{response.status_code}] {response.text}")


def cmd_delete(args: argparse.Namespace) -> None:
    date = resolve_date(args.date)
    url = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{args.graph}/{date}"
    response = requests.delete(url=url, headers=get_headers(), timeout=15)
    print(f"[{response.status_code}] {response.text}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="habit-tracker",
        description="Track daily habits via the Pixela API from your terminal.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # 1. init-user
    p_user = subparsers.add_parser("init-user", help="Create a new Pixela user (one-time)")
    p_user.set_defaults(func=cmd_init_user)

    # 2. init-graph
    p_graph = subparsers.add_parser("init-graph", help="Create a habit graph (one-time per habit)")
    p_graph.add_argument("--id", default=DEFAULT_GRAPH_ID, help="Graph ID (default: graph1)")
    p_graph.add_argument("--name", default="cycling", help="Habit name (default: cycling)")
    p_graph.add_argument("--unit", default="km", help="Unit of measurement (default: km)")
    p_graph.add_argument("--type", choices=["int", "float"], default="float", help="Value type")
    p_graph.add_argument(
        "--color",
        choices=["shibafu", "momiji", "sora", "ichou", "ajisai", "kuro"],
        default="shibafu",
        help="Graph color theme (default: shibafu)",
    )
    p_graph.set_defaults(func=cmd_init_graph)

    # 3. log
    p_log = subparsers.add_parser("log", help="Log a pixel for today or a specific date")
    p_log.add_argument("quantity", help="Quantity completed (e.g. 25)")
    p_log.add_argument("--date", help="Date in YYYYMMDD format (defaults to today)")
    p_log.add_argument("--graph", default=DEFAULT_GRAPH_ID, help="Target graph ID (default: graph1)")
    p_log.set_defaults(func=cmd_log)

    # 4. update
    p_update = subparsers.add_parser("update", help="Update an existing pixel's quantity")
    p_update.add_argument("quantity", help="New quantity value (e.g. 50)")
    p_update.add_argument("--date", help="Date in YYYYMMDD format (defaults to today)")
    p_update.add_argument("--graph", default=DEFAULT_GRAPH_ID, help="Target graph ID (default: graph1)")
    p_update.set_defaults(func=cmd_update)

    # 5. delete
    p_delete = subparsers.add_parser("delete", help="Delete a pixel for today or a specific date")
    p_delete.add_argument("--date", help="Date in YYYYMMDD format (defaults to today)")
    p_delete.add_argument("--graph", default=DEFAULT_GRAPH_ID, help="Target graph ID (default: graph1)")
    p_delete.set_defaults(func=cmd_delete)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
