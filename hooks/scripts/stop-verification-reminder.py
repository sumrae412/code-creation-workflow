#!/usr/bin/env python3
import sys, json, re, os

try:
    event = json.load(sys.stdin)
except (json.JSONDecodeError, KeyboardInterrupt, EOFError):
    sys.exit(0)

output = {
    "systemMessage": (
        "Before finishing: Did you run verification-before-completion? "
        "Did all tests pass with actual output shown? "
        "If this was feature work, did you use finishing-a-development-branch?"
    )
}
print(json.dumps(output))
