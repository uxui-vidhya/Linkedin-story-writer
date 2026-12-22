# Contributing

Thanks for helping make Story Writer better.

## Good first contributions

- Phrases for `skills/check-post/scripts/stock_phrases.txt`, one per line.
- A new opening-line pattern for `skills/write-post/references/hooks.md`, with when to use it and how it goes wrong.
- A test case in `evals/cases/`: a realistic prompt and the checks a good answer passes.
- Clearer wording anywhere. Plain English wins.

## Rules for changes

- Story Writer never posts for anyone. Pull requests that add automatic posting, scraping or browser automation of LinkedIn won't be merged: LinkedIn's User Agreement prohibits them.
- Skills must not tell the model to invent facts, numbers or experience.
- Don't paste other creators' posts, hook lists or word lists. Write your own.
- Never commit personal posts, voice files, names of real private people, or keys.
- Keep each `SKILL.md` short. Put detail in a `references/` file.

## Testing a change

1. Run the script tests: `python3 -m unittest discover -s evals/script_tests`.
2. Open the repo in Claude Code (`claude`) and run the eval prompts that your change touches (see `evals/README.md`).
3. Say in the pull request which cases you ran and what changed.
