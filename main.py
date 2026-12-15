"""tojog: compact log utility for ip subnet (python)"""
import sys

def run(args: list[str]) -> int:
    print("tojog: ip-subnet ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
