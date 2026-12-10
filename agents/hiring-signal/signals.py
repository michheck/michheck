"""Summarize public job openings from a Greenhouse board."""
import json
import re
import urllib.request

def openings(board):
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,100}",board):
        raise ValueError("Invalid board token")
    url=f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs"
    with urllib.request.urlopen(url,timeout=15) as response:
        jobs=json.load(response)["jobs"]
    return [{"title":j["title"],"url":j["absolute_url"],"updated_at":j.get("updated_at")} for j in jobs]

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("board")
    args=p.parse_args()
    print(json.dumps(openings(args.board),indent=2))
