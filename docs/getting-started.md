# Getting started

This guide takes about five minutes, from nothing installed to your first draft.

## What you need

- **Claude Code**, Anthropic's coding assistant, which runs in a terminal and in the Claude desktop app. Install it from [code.claude.com](https://code.claude.com).
- **A paid Claude plan** (Pro, Max, Team or Enterprise), signed in to Claude Code. No API key is needed.
- **Python 3** is optional. The draft checker uses it if it's there, and the skills work without it.

## Install

Pick one of three ways. All of them give you the same skills.

### 1. Ask Claude to do it (easiest)

Open Claude Code and paste:

```
Install the skills from https://github.com/uxui-vidhya/linkedin-story-writer (follow its INSTALL.md)
```

Claude reads [INSTALL.md](../INSTALL.md), runs two commands, and tells you when it's done. It may ask for permission to run them: say yes.

### 2. Type the plugin commands yourself

Inside Claude Code:

```
/plugin marketplace add uxui-vidhya/linkedin-story-writer
/plugin install linkedin-story-writer@linkedin-story-writer
```

Or from a normal terminal:

```bash
claude plugin marketplace add uxui-vidhya/linkedin-story-writer
claude plugin install linkedin-story-writer@linkedin-story-writer
```

### 3. Clone the repo

```bash
git clone https://github.com/uxui-vidhya/linkedin-story-writer.git
cd linkedin-story-writer
claude
```

The skills only load when Claude Code is started inside this folder. On Windows, turn on git symlinks first (`git config --global core.symlinks true`, with Developer Mode on), or use the plugin.

## Check it worked

Start a **new** Claude Code session (type `/exit`, then `claude`), because skills load when a session starts. Then type:

```
/linkedin-story-writer:start
```

With the clone route, type `/start`. You should see:

> **LinkedIn Story Writer is ready.** You give it a rough idea, it asks you a few short questions, and then it writes a LinkedIn post told as a story. It never posts for you.

followed by three things to try. If nothing happens, see [Troubleshooting](troubleshooting.md).

## Your first post

1. Type what you want to post about, in two or three lines. No special command needed:

   > Write a LinkedIn post about: started running usability tests this month. Turns out people don't read button labels. Changed a lot for me.

2. It reads your idea back and asks one question:

   > You've got the start of a good story here: this month's usability tests showed you that people don't read button labels. What's missing is the moment you saw it happen. **Was there one session or one person where you saw this clearly?**

3. Answer in a line or two. It may ask up to four more. Say **"skip"** to any question, or **"just write it"** to get the draft now.
4. Pick one of the 2-3 opening lines it offers, or let it choose.
5. Read the draft. Anything you didn't tell it shows as a `[placeholder]`, listed under the draft. Fill those in, or ask it to cut them.
6. Ask for changes in plain words: "shorter", "less formal", "start with the four minutes".
7. Say **"final"**. You get a clean copy to paste into LinkedIn yourself. Say "save it" if you want a copy in `~/.linkedin-story-writer/drafts/`.

## Next steps

- Make drafts sound like you: [Your voice](voice.md).
- See everything it can do: [The skills](skills.md).

## Update

```bash
claude plugin marketplace update linkedin-story-writer
claude plugin update linkedin-story-writer@linkedin-story-writer
```

Restart Claude Code afterwards. With the clone route, run `git pull` in the folder. Your files in `~/.linkedin-story-writer/` are never touched by an update.

## Uninstall

```bash
claude plugin uninstall linkedin-story-writer@linkedin-story-writer
claude plugin marketplace remove linkedin-story-writer
```

To delete your voice, notes and saved drafts too, delete the `~/.linkedin-story-writer/` folder.
