#!/usr/bin/env python3
"""Minimal placeholder for social posting.
Currently prints the message. Wire up SDKs if you add API keys.
"""
import argparse, os, sys

def main():
    p = argparse.ArgumentParser()
    p.add_argument("message", help="Post content")
    p.add_argument("--platform", choices=["linkedin","twitter"], default="linkedin")
    args = p.parse_args()
    token = os.getenv("LINKEDIN_TOKEN") if args.platform=="linkedin" else os.getenv("TWITTER_API_KEY")
    if not token:
        print(f"[dry-run] Would post to {args.platform}: {args.message}")
        sys.exit(0)
    # TODO: integrate platform SDKs here
    print(f"[placeholder] Posted to {args.platform}: {args.message}")

if __name__ == "__main__":
    main()
