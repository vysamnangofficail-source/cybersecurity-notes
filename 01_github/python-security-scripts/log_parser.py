"""Failed-login log parser (STARTER — you complete the TODOs).

Idea: read an auth log (use a SAMPLE file you create), find lines with
"Failed password", extract the source IP, and count attempts per IP.
"""
import re
import sys
from collections import Counter

# TODO 1: write a regex that captures the IP address after "from "
IP_PATTERN = re.compile(r"")


def parse(path: str) -> Counter:
    counts = Counter()
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            # TODO 2: if "Failed password" is in line, find the IP and count it
            pass
    return counts


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 log_parser.py <logfile>")
        sys.exit(1)
    counts = parse(sys.argv[1])
    # TODO 3: print top 10 IPs with counts, highest first
    # TODO 4 (stretch): flag IPs with more than N attempts


if __name__ == "__main__":
    main()
