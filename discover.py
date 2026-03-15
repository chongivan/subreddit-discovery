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


def cmd_rules(reddit: praw.Reddit, subreddit_name: str) -> None:
    """Display the rules for a subreddit."""
    try:
        sub = reddit.subreddit(subreddit_name)
        rules = sub.rules()["rules"] if isinstance(sub.rules(), dict) else list(sub.rules)
    except Exception as e:
        print(f"Error fetching rules for r/{subreddit_name}: {e}")
        return

    if not rules:
        print(f"r/{subreddit_name} has no published rules.")
        return

    print(f"\nRules for r/{subreddit_name}:\n")
    for i, rule in enumerate(rules, 1):
        name = rule.get("short_name", rule) if isinstance(rule, dict) else str(rule)
        print(f"  {i}. {name}")
    print()


def cmd_info(reddit: praw.Reddit, subreddit_name: str) -> None:
    """Show a summary of a subreddit."""
    try:
        sub = reddit.subreddit(subreddit_name)
        # Force fetch
        _ = sub.subscribers
    except Exception as e:
        print(f"Error fetching r/{subreddit_name}: {e}")
        return

    print(f"\nr/{sub.display_name}")
    print(f"  Subscribers: {sub.subscribers:,}")
    print(f"  Created: {sub.created_utc}")
    print(f"  Type: {sub.subreddit_type}")
    if sub.public_description:
        print(f"  Description: {sub.public_description.strip()[:120]}")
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

    # rules
    sp_rules = subparsers.add_parser("rules", help="Show rules for a subreddit")
    sp_rules.add_argument("subreddit", help="Subreddit name (without r/)")

    # info
    sp_info = subparsers.add_parser("info", help="Show subreddit summary")
    sp_info.add_argument("subreddit", help="Subreddit name (without r/)")

    args = parser.parse_args()
    reddit = get_reddit()

    if args.command == "search":
        cmd_search(reddit, args.query, args.limit)
    elif args.command == "rules":
        cmd_rules(reddit, args.subreddit)
    elif args.command == "info":
        cmd_info(reddit, args.subreddit)


if __name__ == "__main__":
    main()
