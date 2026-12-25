#!/usr/bin/env python3
"""Download all RAPID games for a chess.com user into one PGN file.

Usage:
    python chesscom_rapid_pgn.py <username> [--out rapid.pgn] [--class rapid]

Uses only the Python standard library. Uses chess.com's public API.
"""
import argparse
import json
import sys
import time
import urllib.request
import urllib.error

API = "https://api.chess.com/pub/player/{user}/games/archives"


def get_json(url, retries=4):
    # chess.com asks for a real User-Agent; set one with your contact info
    req = urllib.request.Request(
        url, headers={"User-Agent": "pgn-downloader/1.0 (personal use)"}
    )
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:  # rate limited
                time.sleep(2 ** (attempt + 1))
                continue
            raise
        except urllib.error.URLError:
            time.sleep(2 ** attempt)
    raise RuntimeError(f"Failed to fetch {url}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("username")
    ap.add_argument("--out", default=None)
    ap.add_argument("--class", dest="time_class", default="rapid",
                    help="rapid, blitz, bullet, daily (default: rapid)")
    args = ap.parse_args()

    user = args.username.lower()
    out = args.out or f"{user}_{args.time_class}.pgn"

    archives = get_json(API.format(user=user))["archives"]
    print(f"{len(archives)} monthly archives found", file=sys.stderr)

    total = 0
    with open(out, "w", encoding="utf-8") as f:
        for i, url in enumerate(archives, 1):
            games = get_json(url).get("games", [])
            kept = 0
            for g in games:
                if g.get("time_class") == args.time_class and g.get("pgn"):
                    f.write(g["pgn"].strip() + "\n\n")
                    kept += 1
            total += kept
            print(f"[{i}/{len(archives)}] {url[-7:]}: {kept} games",
                  file=sys.stderr)
            time.sleep(0.3)  # be polite to the API

    print(f"Done. {total} {args.time_class} games -> {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
