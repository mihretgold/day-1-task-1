# TRP 1 – MCP Setup Challenge

**10 Academy** • MCP Setup Challenge

This repository contains the completed artifacts for the TRP 1 MCP Setup Challenge, including MCP configuration, agent rules, and documentation.

## Contents

| Path | Description |
|------|-------------|
| `.cursor/rules/agent.mdc` | Agent rules file (verification, planning, workflow) |
| `.cursor/mcp.json` | Tenx MCP server configuration |
| `.cursor/agents/verifier.md` | Verifier subagent for validation |
| `.cursor/commands/run-tests-and-fix.md` | `/run-tests-and-fix` command |
| `docs/MCP_SETUP_REPORT.md` | Task 3 documentation report |

## Test Artifacts

- `palindrome.py` – Palindrome checker
- `test_palindrome.py` – Tests for palindrome checker
- `task_list.py` – CLI task list (add, list, delete)
- `test_task_list.py` – Tests for task list

## Running Tests

```bash
# Install pytest if needed
pip install pytest

# Run all tests
pytest
```

## Task List CLI

```bash
# Add a task
python task_list.py add "My task"

# List tasks
python task_list.py list

# Delete by number
python task_list.py delete 1
```

## Documentation

See [docs/MCP_SETUP_REPORT.md](docs/MCP_SETUP_REPORT.md) for the full setup report, including what was done, what worked, what didn't, and insights gained.
