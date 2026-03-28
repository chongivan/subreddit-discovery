# Subreddit Discovery

<p align="center">
  <img src="mascot.jpeg" alt="Subreddit Discovery mascot" width="600">
</p>

A simple Python CLI tool to find relevant subreddits before posting. Search by keyword, read community rules, and understand each subreddit's culture — so you post in the right place.

## Why

Reddit has thousands of active communities. When sharing a new project or asking a question, it's hard to know which subreddits are the best fit. Posting to the wrong community wastes everyone's time and often gets removed.

This tool helps you:

- **Search** for subreddits by keyword (e.g., "zsh", "terminal", "open source")
- **Read** each community's description and rules
- **Decide** where your post actually belongs before posting

Everything runs locally in your terminal. No data is stored, exported, or shared.

## What It Does (and Doesn't Do)

| ✅ Does | ❌ Does NOT |
|---------|------------|
| Search subreddits by keyword | Post, comment, or vote |
| Read public subreddit descriptions | Send messages or DMs |
| Display community rules | Scrape or store any data |
| Show subscriber counts | Run unattended or on a schedule |

This is a **read-only, interactive** tool for personal use.

## Installation

Requires Python 3.10+ and [PRAW](https://praw.readthedocs.io/).

```bash
# Clone the repository
git clone https://github.com/chongivan/subreddit-discovery.git
cd subreddit-discovery

# Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Configuration

1. Create a Reddit script application at [reddit.com/prefs/apps](https://www.reddit.com/prefs/apps)
2. Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

```env
REDDIT_CLIENT_ID=your_client_id
REDDIT_CLIENT_SECRET=your_client_secret
REDDIT_USERNAME=your_username
```

## Usage

```bash
# Search for subreddits related to a topic
python discover.py search "zsh plugins"

# View rules for a specific subreddit
python discover.py rules commandline

# Get a summary of a subreddit (description, subscribers, rules)
python discover.py info opensource
```

### Example Output

```
$ python discover.py search "terminal tools"

Found 5 subreddits:

  r/commandline (423K subscribers)
  "For anything regarding the command line, in any OS"
  Rules: No memes, no piracy, use descriptive titles

  r/terminal (12K subscribers)
  "Terminal emulators, shells, and CLI tools"
  Rules: Stay on topic, no low-effort posts

  ...
```

## Rate Limiting

This tool respects Reddit's API guidelines:

- Uses PRAW's built-in rate limiter (no custom overrides)
- Expected volume: **under 10 requests per minute**
- Intended for manual, interactive use — a few times per week at most
- Includes a descriptive `User-Agent` string identifying the app and author

## Project Structure

```
subreddit-discovery/
├── discover.py          # Main CLI entry point
├── requirements.txt     # Python dependencies (PRAW)
├── .env.example         # Template for Reddit API credentials
├── .gitignore           # Ignores .env, .venv, __pycache__
└── README.md            # This file
```

## License

[MIT](LICENSE)
