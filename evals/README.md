# Story Writer evals

Two kinds of tests.

## Script tests (automatic)

```bash
python3 -m unittest discover -s evals/script_tests
```

They check that `check_draft.py` flags what it should and passes a clean draft.

## Writing cases (run in Claude Code)

Each folder in `cases/` has a `prompt.md` and a `checks.md`.

1. Open this repo in Claude Code (`claude`), or install the plugin.
2. Start a fresh session for each case and paste the prompt.
3. Answer follow-up questions as the case describes, or say "just write it".
4. Score each line of `checks.md` as pass or fail.

A change to a skill should not make any case worse. Note your results in the pull request.

None of the cases use real people. Keep it that way when you add one.
