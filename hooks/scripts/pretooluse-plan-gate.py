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
SOURCE_PATTERN = re.compile(r'\.(py|js|ts|jsx|tsx|html|css)$', re.IGNORECASE)
if not SOURCE_PATTERN.search(file_path):
    sys.exit(0)

# Check for plan-approved marker file
data_dir = os.environ.get("CLAUDE_PLUGIN_DATA", "/tmp")
marker_path = os.path.join(data_dir, "plan-approved")

if os.path.exists(marker_path):
    sys.exit(0)

output = {
    "hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "additionalContext": (
            "Plan Gate: You are editing source code. If you are in code-creation-workflow, "
            "ensure the implementation plan has been approved (Phase 4 gate) before writing "
            "production code. Skip this warning for fast-path changes."
        )
    }
}
print(json.dumps(output))
