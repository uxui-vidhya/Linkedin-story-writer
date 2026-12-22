# FAQ

**Does it post to LinkedIn for me?**
No, and it never will. LinkedIn's [User Agreement](https://www.linkedin.com/legal/user-agreement) prohibits bots and automation tools. You get copy-ready text, and you paste it into LinkedIn yourself.

**Does it cost anything?**
The skills are free and MIT licensed. They run inside Claude Code, which needs a paid Claude plan. Using them counts toward your plan's usage like any other Claude Code conversation. No API key is needed.

**Where does my writing go?**
What you type is sent to Claude in your own Claude Code session, as with anything else you type there. Your voice file, rules and saved drafts stay on your computer in `~/.linkedin-story-writer/`. The draft checker runs offline. See [SECURITY.md](../SECURITY.md).

**Will it make up things about me?**
No. Anything you didn't say becomes a `[placeholder]` for you to fill in or cut. This applies to numbers, names, job titles, quotes, results and opinions.

**Will my posts pass an AI detector?**
It removes the habits that make writing sound generated, but it's not a detector and doesn't promise any detector's verdict. Nobody honestly can. Posts built from your real details read as yours because they are.

**Can it write comments or replies?**
Not yet. It's on the list for a later version.

**Can it make images or carousels?**
Not in this version. It's text only.

**Does it work in other languages?**
The skills are written in English, but Claude writes in the language you use. The phrase checker only knows English phrases.

**Can I use it in the Claude desktop app?**
Yes, in the desktop app's Claude Code view. It isn't packaged for the regular claude.ai chat yet.

**Can I change how it works?**
Yes. Everything is plain text: the questions, the opening-line patterns and the phrase list. Edit them in your clone, or send a pull request (see [CONTRIBUTING.md](../CONTRIBUTING.md)).
