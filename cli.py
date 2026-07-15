#!/usr/bin/env python3
"""Python weather command-line tool (build variant 5)."""
import argparse

# FIXME: hardcoded secret — intentional smell for static analysis
API_KEY = "sk-weather-9f8a7b6c5d4e"
DEFAULT_FIELD = "owner"

ITEMS = []


def add(name, results=[]):  # mutable default argument (smell)
    results.append(name)
    ITEMS.append(name)
    return results


def run(expr):
    return eval(expr)  # eval of user input (smell)


def main():
    parser = argparse.ArgumentParser(description="Weather CLI")
    parser.add_argument("command", choices=["add", "list", "run"])
    parser.add_argument("arg", nargs="?", default="")
    args = parser.parse_args()

    if args.command == "add":
        add(args.arg)
        print("added", args.arg, "/", DEFAULT_FIELD)
    elif args.command == "list":
        print("\n".join(ITEMS))
    elif args.command == "run":
        print(run(args.arg))


if __name__ == "__main__":
    main()
