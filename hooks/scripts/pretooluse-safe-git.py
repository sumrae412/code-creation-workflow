#!/usr/bin/env python3
import sys, json, re, os

try:
    event = json.load(sys.stdin)
except (json.JSONDecodeError, KeyboardInterrupt, EOFError):
    sys.exit(0)

tool_name = event.get("tool_name", "")
if tool_name != "Bash":
    sys.exit(0)

tool_input = event.get("tool_input", {})
command = tool_input.get("command", "")

# Destructive git patterns to block
DESTRUCTIVE_PATTERN = re.compile(
    r'git\s+('
    r'push\s+.*--force(?!-with-lease)'  # git push --force (but not --force-with-lease)
    r'|reset\s+.*--hard'                # git reset --hard
    r'|checkout\s+\.'                   # git checkout .
    r')',
    re.IGNORECASE
)

if not DESTRUCTIVE_PATTERN.search(command):
    sys.exit(0)

output = {
    "hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": (
            "Destructive git operation blocked. "
            "Use safer alternatives: git push --force-with-lease, git stash, git restore <file>."
        )
    }
}
print(json.dumps(output))
