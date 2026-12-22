# LinkedIn Story Writer: user guide

Everything you need to install, use, personalise, update and remove LinkedIn Story Writer. If you only want the short version, the [README](../README.md) is enough.

- [What it is](#what-it-is)
- [Who it's for](#who-its-for)
- [What you need](#what-you-need)
- [Install](#install)
- [Check that it's installed](#check-that-its-installed)
- [Write your first post](#write-your-first-post)
- [Everything it can do](#everything-it-can-do)
- [Make it sound like you](#make-it-sound-like-you)
- [Teach it your preferences](#teach-it-your-preferences)
- [Your files and privacy](#your-files-and-privacy)
- [Update](#update)
- [Uninstall](#uninstall)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)

## What it is

LinkedIn Story Writer is a set of skills for [Claude Code](https://code.claude.com). A skill is a set of written instructions that Claude follows when you ask for a certain kind of help.

These skills turn Claude into a LinkedIn writing partner:

1. You give it a rough idea in two or three lines, or paste a plain draft.
2. It finds the story in it and asks you a few short questions, one at a time: the moment it happened, what changed, and what you took from it.
3. It offers two or three opening lines to choose from.
4. It writes the post as a story, checks it for AI-sounding phrases and LinkedIn problems, and fixes what the check finds.
5. You ask for changes until you're happy, then copy the post into LinkedIn yourself.

It never posts for you, and it never makes up facts. Anything you didn't tell it shows up as a `[placeholder]` for you to fill in or cut.

## Who it's for

- People who have things worth sharing but find writing posts slow or awkward.
- People whose drafts come out as a flat list of facts ("I did X. I learned Y.") and want them to read as a story.
- People who are tired of AI posts that all sound the same and want one that sounds like them.

## What you need

- **Claude Code**, Anthropic's coding assistant, which runs in your terminal, the Claude desktop app or an IDE. Install it from [code.claude.com](https://code.claude.com).
- **A paid Claude plan** (Pro, Max, Team or Enterprise), or an Anthropic API key set up in Claude Code.
- **Python 3**, but only if you want to run the draft checker yourself. Macs and most Linux systems already have it. Claude can still check drafts without it.

There's nothing else to install or pay for, and you don't need an account anywhere else.

## Install

Pick one of three ways. Each one only needs doing once.

### 1. Ask Claude (easiest)

Open Claude Code and paste:

```
Install the skills from https://github.com/uxui-vidhya/linkedin-story-writer (follow its INSTALL.md)
```

Claude reads [INSTALL.md](../INSTALL.md), runs the install commands and tells you how to start. It may ask your permission before running each command. Say yes.

### 2. Run the plugin commands yourself

Inside Claude Code, type these one at a time:

```
/plugin marketplace add uxui-vidhya/linkedin-story-writer
/plugin install linkedin-story-writer@linkedin-story-writer
```

Or, from a normal terminal (not inside Claude Code):

```bash
claude plugin marketplace add uxui-vidhya/linkedin-story-writer
claude plugin install linkedin-story-writer@linkedin-story-writer
```

### 3. Clone the repository

Use this if you want to change the skills or only use them in one folder:

```bash
git clone https://github.com/uxui-vidhya/linkedin-story-writer.git
cd linkedin-story-writer
claude
```

With this route the skills only work while Claude Code is started in that folder, and the commands have no prefix (`/start` instead of `/linkedin-story-writer:start`). On Windows, turn on Developer Mode and run `git config --global core.symlinks true` before cloning.

## Check that it's installed

1. **Start a new Claude Code session.** Skills load when a session starts, so type `/exit`, then `claude` again. In the desktop app, open a new session.
2. Type `/linkedin-story-writer:start`. You should see a short welcome with three examples.

From a normal terminal, `claude plugin list` should list `linkedin-story-writer@linkedin-story-writer` as enabled.

## Write your first post

You don't need any commands. Just describe what you want to post about in plain words.

**1. Give it your idea.**

> Write a LinkedIn post about: started running usability tests this month. Turns out people don't read button labels. Changed a lot for me.

**2. Answer its questions.** It reads your idea back in one line, then asks one question at a time, up to five, and only ones that would change the post:

> Was there one session or one person where you saw this clearly?

> **You:** A woman spent four minutes looking for the save button. It was top right. She never looked up.

A line or two per answer is plenty. You can also say:

- **"skip"** to skip a question you don't want to answer.
- **"just write it"** to get a draft straight away from what you've said so far.

**3. Pick an opening line.** It offers two or three. The first one or two lines decide whether people click "see more", so this step matters.

**4. Read the draft.** It comes in a box you can copy. Under it you'll see:

- any `[placeholders]` for facts it didn't have, such as a number or a name;
- anything it wants you to confirm, such as a takeaway it put into words for you;
- what the draft check found and fixed.

**5. Ask for changes** in plain words: "shorter", "less formal", "start with the four minutes", "cut the last line", "give me two variations".

**6. Say "final".** If a gap is still open, it asks once whether to fill it or cut the line. Then it gives you the clean post. Copy it and paste it into LinkedIn yourself. Say "save it" if you want a copy kept on your computer.

## Everything it can do

| What you want | What to say | Skill it uses |
| --- | --- | --- |
| A quick tour | "How do I use this?" or `/linkedin-story-writer:start` | `start` |
| A post from an idea | "Write a LinkedIn post about ..." | `write-post` |
| A story from a plain draft | "Turn this draft into a story: ..." | `write-post` |
| A draft without questions | "Just write it, no questions: ..." | `write-post` |
| More than one version | "Give me two variations" | `write-post` |
| Only opening lines | "Give me five opening lines for this" | `write-post` |
| An event or meetup recap | "I went to a meetup yesterday ..." | `event-post` |
| A check of any draft | "Check this draft: ..." | `check-post` |
| Drafts in your style | "Learn my voice from these posts: ..." | `my-voice` |
| A lasting preference | "Never use emoji in my posts" | `remember` |

Every skill is also a slash command, such as `/linkedin-story-writer:check-post`, but plain requests work just as well.

### The draft check

`check-post` looks for the things that make a post feel machine-written or perform badly on LinkedIn:

- stock phrases such as "game-changer", "thrilled to announce", "in today's fast-paced world" and "let that sink in";
- empty contrasts ("It's not just X, it's Y") and setup questions ("The result?");
- an opening too long to show before "see more" (aim for under about 200 characters);
- a post far too short or too long, and sentences that all have the same rhythm;
- too many hashtags (three at most), emoji, em dashes and invisible characters;
- leftover `[placeholders]`.

You can also run the checker yourself, with Python 3 only:

```bash
python3 skills/check-post/scripts/check_draft.py my-draft.txt
```

The check is a writing aid. It is not an AI detector, and it doesn't promise a post will pass one.

### Event posts

`event-post` first builds a short fact sheet: the event name, place, date, the people you met and what they said. Anything you aren't sure of, such as how a name is spelled or someone's job title, stays a placeholder. Before you tag anyone, it reminds you to check that they're happy to be quoted.

## Make it sound like you

Without any setup, drafts are written in a plain, warm, first-person style. To make them sound like you:

1. Copy two or three of your own past posts, ideally ones you liked.
2. Paste them in and say: **"Learn my voice from these posts."**
3. It shows you what it noticed, such as how you open posts, how long your sentences are, how you end and which words you never use, plus anything it's unsure about. Correct anything that's off.

It saves the result to `~/.linkedin-story-writer/voice.md` and uses it for every draft from then on. More posts give a better result. You can redo it at any time, or edit the file yourself. [templates/voice.md](../templates/voice.md) shows the format if you'd rather fill it in by hand.

## Teach it your preferences

When you correct something you'll want every time, say it as a rule:

> Never use emoji in my posts.
> Always use British spelling.
> Don't end with a question to the reader.

It saves each one as a line in `~/.linkedin-story-writer/learning.md` and follows it in every later session. Open the file to see, edit or delete what it has learned.

## Your files and privacy

Everything personal stays on your computer, in one folder:

| File | What's in it |
| --- | --- |
| `~/.linkedin-story-writer/voice.md` | Your voice profile and the sample posts you gave it |
| `~/.linkedin-story-writer/learning.md` | Your saved preferences |
| `~/.linkedin-story-writer/drafts/` | Posts you asked it to save |

(`~` is your home folder, such as `/Users/yourname` on a Mac.)

- The folder is only created the first time something needs saving.
- Nothing is uploaded anywhere except to Claude, as part of your own Claude Code conversation.
- The repository holds no personal data. The skills only read and write the folder above.
- To start fresh, delete the folder. Your posts on LinkedIn are not affected.

See [SECURITY.md](../SECURITY.md) to report a security problem.

## Update

With the plugin install, from a normal terminal:

```bash
claude plugin marketplace update linkedin-story-writer
claude plugin update linkedin-story-writer@linkedin-story-writer
```

Then start a new Claude Code session. With the clone install, run `git pull` in the folder. Updates never touch your files in `~/.linkedin-story-writer/`.

## Uninstall

With the plugin install, from a normal terminal:

```bash
claude plugin uninstall linkedin-story-writer@linkedin-story-writer
claude plugin marketplace remove linkedin-story-writer
```

With the clone install, delete the cloned folder. If you used the fallback from INSTALL.md, delete the six skill folders (`start`, `write-post`, `check-post`, `my-voice`, `event-post`, `remember`) from `~/.claude/skills/`.

Your voice and preferences stay in `~/.linkedin-story-writer/` until you delete that folder, so a reinstall picks up where you left off.

## Troubleshooting

**`/linkedin-story-writer:start` says "unknown command".**
Start a new session first (`/exit`, then `claude`). Skills only load when a session starts. If it still fails, run `claude plugin list` in a terminal and check that the plugin shows as enabled. If you cloned the repo, the command is `/start`, and Claude Code has to be started inside the cloned folder.

**`claude: command not found`.**
Claude Code isn't installed, or your terminal can't find it. Install it from [code.claude.com](https://code.claude.com), then open a new terminal window.

**I typed the commands but nothing happened.**
Check where you typed them. Commands starting with `claude plugin ...` go in a normal terminal. Commands starting with `/plugin ...` go inside Claude Code. Inside Claude Code you can also run a terminal command by putting `!` in front of it.

**The draft is full of `[placeholders]`.**
That's what happens when it doesn't have enough facts to work with. It won't invent them. Answer one or two of its questions, or reply with the missing details in a line each, and it will fill them in.

**It ignored a preference.**
Check that the rule is in `~/.linkedin-story-writer/learning.md`. If it isn't, say it again as a rule ("Never ..." or "Always ..."). Preferences apply to new drafts, not to a draft you've already finished.

**The draft checker says `python3: command not found`.**
Install Python 3 from [python.org](https://www.python.org/downloads/). Claude can still review drafts without it, but the automatic check won't run.

**Something else went wrong.**
Open an [issue](https://github.com/uxui-vidhya/linkedin-story-writer/issues/new/choose) and say what you typed and what happened. Leave out anything private.

## FAQ

**Does it post to LinkedIn for me?**
No, and it never will. LinkedIn's [User Agreement](https://www.linkedin.com/legal/user-agreement) doesn't allow bots or automated posting. You copy the post and paste it in yourself.

**Does it cost anything?**
The skills are free and open source under the [MIT licence](../LICENSE). Using them counts towards your normal Claude plan usage, like any other Claude Code conversation.

**Will my posts sound like AI?**
It's built to avoid that: it tells a real moment instead of making general claims, it uses your own details and voice, and the check removes common machine-writing habits. But it isn't an AI detector, and it makes no promise about any detector.

**Can it make up numbers or quotes to make the post stronger?**
No. It never invents numbers, names, job titles, quotes or results. Missing facts stay as placeholders until you give them.

**Does it work in languages other than English?**
The questions and drafts follow the language you write in. The stock-phrase check only knows English phrases.

**Can I use it outside Claude Code, for example in the Claude chat app?**
It's made and tested for Claude Code. The skills are plain text files in `skills/`, so you can read them and reuse the ideas elsewhere.

**Can I change how it writes?**
Yes. Set up your voice, save preferences, or fork the repository and edit the skill files. See [CONTRIBUTING.md](../CONTRIBUTING.md).

**How do I share feedback or ideas?**
Open an [issue](https://github.com/uxui-vidhya/linkedin-story-writer/issues/new/choose). Ideas for opening-line patterns, stock phrases for the checker and test cases are especially welcome.
