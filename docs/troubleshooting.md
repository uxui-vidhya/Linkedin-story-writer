# Troubleshooting

| Problem | Fix |
| --- | --- |
| `/linkedin-story-writer:start` says unknown command | Start a new session: `/exit`, then `claude`. Skills load when a session starts. Then check `claude plugin list` shows `linkedin-story-writer`. |
| `claude plugin list` doesn't show it | Run the two install commands again ([Getting started](getting-started.md#install)) and read any error. |
| "marketplace not found" or a git error while installing | Check you can open the repo page in a browser and that `git` is installed (`git --version`). Behind a company network, try the clone route. |
| Plain requests don't trigger it | Say "LinkedIn post" in your request, or use the command `/linkedin-story-writer:write-post`. |
| Clone route: no skills on Windows | Git cloned the `.claude/skills` link as a text file. Turn on symlinks (`git config --global core.symlinks true` with Developer Mode on) and clone again, or use the plugin. |
| It asks permission to write to `~/.linkedin-story-writer/` | That's where your voice and rules are saved. Allow it, or say "don't save" and it will keep everything in the conversation. |
| The draft check didn't run | Python 3 isn't installed or the shell isn't allowed. It falls back to the same checklist by hand, so you still get a checked draft. |
| Drafts are full of `[brackets]` | It had too little to go on. Answer one question, or add a specific moment and detail. See [Tips](tips.md). |
| It keeps doing something you dislike | Say "never do X" once. It's saved to `~/.linkedin-story-writer/learning.md`. Open that file to check or edit the rules. |
| You want to start over | Delete `~/.linkedin-story-writer/`. The skills recreate it when needed. |

Still stuck? [Open an issue](https://github.com/uxui-vidhya/linkedin-story-writer/issues/new/choose) and say what you typed and what happened, leaving out anything private.
