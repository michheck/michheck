# HiringSignal Agent

Initial public job-board collector. Reads a user-selected Greenhouse board token and exports titles, links and update timestamps as JSON. No AI ranking, funding data, automated outreach or historical change detection yet.

Run: python signals.py BOARD_TOKEN

An update timestamp is not necessarily a posting date. Verify openings and business relevance manually. Respect provider terms and rate limits. Live endpoint testing pending.
