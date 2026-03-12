#!/usr/bin/env python3
"""Subreddit Discovery — find the right communities before posting."""

import argparse
import os
import sys

import praw
from dotenv import load_dotenv

load_dotenv()

APP_VERSION = "0.1.0"


def get_reddit() -> praw.Reddit:
    """Create an authenticated Reddit instance."""
    client_id = os.getenv("REDDIT_CLIENT_ID")
    client_secret = os.getenv("REDDIT_CLIENT_SECRET")
    username = os.getenv("REDDIT_USERNAME", "unknown")

    if not client_id or not client_secret:
        print("Error: REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET must be set.")
        print("Copy .env.example to .env and fill in your credentials.")
        sys.exit(1)

    return praw.Reddit(
        client_id=client_id,
        client_secret=client_secret,
        user_agent=f"python:subreddit-discovery:v{APP_VERSION} (by /u/{username})",
    )


def cmd_search(reddit: praw.Reddit, query: str, limit: int = 10) -> None:
    """Search for subreddits matching a keyword."""
    results = list(reddit.subreddits.search(query, limit=limit))

    if not results:
        print(f'No subreddits found for "{query}".')
        return

    print(f"\nFound {len(results)} subreddits:\n")
    for sub in results:
        subscribers = f"{sub.subscribers:,}" if sub.subscribers else "?"
        print(f"  r/{sub.display_name} ({subscribers} subscribers)")
        if sub.public_description:
            desc = sub.public_description.strip().split("\n")[0][:80]
            print(f"  \"{desc}\"")
        print()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Find the right subreddits before posting.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # search
    sp_search = subparsers.add_parser("search", help="Search subreddits by keyword")
    sp_search.add_argument("query", help="Search query (e.g., 'zsh plugins')")
    sp_search.add_argument("-n", "--limit", type=int, default=10, help="Max results")

    args = parser.parse_args()
    reddit = get_reddit()

    if args.command == "search":
        cmd_search(reddit, args.query, args.limit)


if __name__ == "__main__":
    main()
