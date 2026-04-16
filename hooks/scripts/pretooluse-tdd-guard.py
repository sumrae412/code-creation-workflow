#!/usr/bin/env python3
import sys, json, re, os

try:
    event = json.load(sys.stdin)
except (json.JSONDecodeError, KeyboardInterrupt, EOFError):
    sys.exit(0)

tool_name = event.get("tool_name", "")
if tool_name not in ("Write", "Edit"):
    sys.exit(0)

tool_input = event.get("tool_input", {})
file_path = tool_input.get("file_path", "")

# Only care about source file extensions
SOURCE_PATTERN = re.compile(r'\.(py|js|ts|jsx|tsx)$', re.IGNORECASE)
if not SOURCE_PATTERN.search(file_path):
    sys.exit(0)

# Test file patterns — do NOT warn for these
TEST_PATTERN = re.compile(
    r'(^|[/\\])(test_[^/\\]+|[^/\\]+_test|[^/\\]+\.test|[^/\\]+\.spec)\.(py|js|ts|jsx|tsx)$',
    re.IGNORECASE
)
if TEST_PATTERN.search(file_path):
    sys.exit(0)

# Also skip files under test/tests directories
if re.search(r'[/\\]tests?[/\\]', file_path, re.IGNORECASE):
    sys.exit(0)

output = {
    "hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "additionalContext": (
            "TDD Reminder: Consider writing the test first before implementing production code. "
            "The test-driven-development skill requires: test \u2192 implement \u2192 verify green."
        )
    }
}
print(json.dumps(output))
