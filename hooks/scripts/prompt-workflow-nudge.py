#!/usr/bin/env python3
import sys, json, re, os

try:
    event = json.load(sys.stdin)
except (json.JSONDecodeError, KeyboardInterrupt, EOFError):
    sys.exit(0)

user_prompt = event.get("user_prompt", "")
if not user_prompt:
    sys.exit(0)

FEATURE_WORK_PATTERN = re.compile(
    r'(?i)(build|implement|add|create|fix|wire up|integrate|refactor|port|migrate)\s+.{10,}'
)

if not FEATURE_WORK_PATTERN.search(user_prompt):
    sys.exit(0)

output = {
    "systemMessage": (
        "Feature work detected. Consider using /code-creation-workflow for structured development "
        "with parallel exploration, architecture review, TDD, and automated code review."
    )
}
print(json.dumps(output))
