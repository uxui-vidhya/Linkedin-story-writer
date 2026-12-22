# LinkedIn Story Writer

**Paste a rough idea. It asks a few questions, then gives you a LinkedIn post told as a story, in your voice.** A free skill pack for [Claude Code](https://code.claude.com). It writes; you post.

## What it looks like

You type:

> Write a LinkedIn post: started running usability tests this month. Turns out people don't read button labels. Changed a lot for me.

It reads your idea back and asks one short question at a time:

> The story here is the moment you realised people skip the labels. What did you see that made you realise it?
>
> **You:** a woman spent four minutes looking for the save button. It was top right. She never looked up.

After two or three answers it offers opening lines, then a draft:

```post
Last Tuesday I watched someone spend four minutes looking for the save button.

It was right there, top right, where we'd always put it. She just never looked up.

I'd run [number] of these sessions and thought I knew where people look. I didn't.
...
```

Anything you didn't tell it stays a `[placeholder]`, listed under the draft. It never makes up a number, a name or an opinion.

New here? Follow [Getting started](docs/getting-started.md).

## Install

You need [Claude Code](https://code.claude.com) on a paid Claude plan (Pro, Max, Team or Enterprise).

**Easiest: ask Claude.** In Claude Code, paste:

```
Install the skills from https://github.com/uxui-vidhya/linkedin-story-writer (follow its INSTALL.md)
```

**Or run the two plugin commands yourself** inside Claude Code:

```
/plugin marketplace add uxui-vidhya/linkedin-story-writer
/plugin install linkedin-story-writer@linkedin-story-writer
```

**Or clone it** and work inside the folder:

```bash
git clone https://github.com/uxui-vidhya/linkedin-story-writer.git
cd linkedin-story-writer
claude
```

On Windows, the clone route needs git symlinks (`git config --global core.symlinks true` with Developer Mode on). The plugin route works everywhere.

## Your first two minutes

1. **Start a new Claude Code session** after installing, so the skills load (`/exit`, then `claude`).
2. **Type `/linkedin-story-writer:start`** for a short tour (with the clone route: `/start`). Or skip the tour and just say what you want to post about:

   > Write a LinkedIn post about the first time I presented to a client.

3. **Answer its questions** in a line or two each. Say "skip" to any you don't want to answer, or "just write it" to get a draft straight away.
4. **Pick an opening line** from the 2-3 it offers.
5. **Read the draft** and say what to change. When you're happy, say "final" and copy the post into LinkedIn yourself.

## Make it sound like you (optional)

Without setup it writes in a plain, warm, first-person style. To make it sound like you, paste 2-3 of your own posts and say:

> Learn my voice from these.

It saves what it learns to `~/.linkedin-story-writer/voice.md`, shows you a short summary to correct, and uses it for every draft from then on. You can also fill in [templates/voice.md](templates/voice.md) by hand.

## Things to try

| You say | What happens |
| --- | --- |
| "Write a LinkedIn post about ..." | Up to five story questions, 2-3 opening lines, then the draft |
| "Just write it, no questions: ..." | A draft straight away, with placeholders for gaps |
| "Give me two variations" | Two drafts with different openings and structure |
| "I went to a meetup yesterday ..." | An event recap that never guesses names or titles |
| "Check this draft: ..." | Finds AI-sounding phrases and LinkedIn issues, then fixes them |
| "Never use emoji in my posts" | Remembered in `~/.linkedin-story-writer/learning.md` |

## The skills

| Skill | What it does |
| --- | --- |
| `start` | A one-minute welcome with three ways to begin |
| `write-post` | The main flow: your idea, story questions, opening lines, draft, check, revise, copy-ready text |
| `check-post` | An offline check for stock phrases, empty contrasts, invisible characters, em dashes, hook length, post length, rhythm, hashtags, emoji and leftover placeholders |
| `my-voice` | Learns your style from 2-3 of your posts |
| `event-post` | Event and meetup recaps with a fact sheet, so nothing is invented |
| `remember` | Saves your lasting corrections so you never repeat them |

With the plugin, each skill is also a command, such as `/linkedin-story-writer:write-post`. You rarely need them: plain requests work.

The draft checker also runs on its own, with Python 3 and nothing else:

```bash
python3 skills/check-post/scripts/check_draft.py my-draft.txt
```

## What it will never do

- **Post for you.** LinkedIn's [User Agreement](https://www.linkedin.com/legal/user-agreement) prohibits bots and automation tools. You get copy-ready text and paste it yourself.
- **Invent facts.** No made-up numbers, names, job titles, quotes or results. Gaps stay as placeholders.
- **Copy other creators.** Ideas from others get credited, never copied.
- **Promise "undetectable".** The check catches common machine-writing habits. It is not an AI detector and doesn't claim to beat one.

## Your files

Your voice, learning notes and saved drafts live in `~/.linkedin-story-writer/` on your computer. Nothing personal is stored in this repo or sent anywhere except to Claude in your own session. See [SECURITY.md](SECURITY.md).

## Update or uninstall

From a normal terminal:

```bash
# update
claude plugin marketplace update linkedin-story-writer
claude plugin update linkedin-story-writer@linkedin-story-writer

# uninstall
claude plugin uninstall linkedin-story-writer@linkedin-story-writer
claude plugin marketplace remove linkedin-story-writer
```

Start a new Claude Code session afterwards. Your voice and preferences in `~/.linkedin-story-writer/` are kept until you delete that folder. More in [Getting started](docs/getting-started.md#update).

## Help

Stuck? See [Troubleshooting](docs/troubleshooting.md) and the [FAQ](docs/faq.md), or open an [issue](https://github.com/uxui-vidhya/linkedin-story-writer/issues/new/choose).

## Documentation

The full guides are in [docs/](docs/README.md): [getting started](docs/getting-started.md), [how it works](docs/how-it-works.md), [the skills](docs/skills.md), [your voice](docs/voice.md), [tips](docs/tips.md), the [FAQ](docs/faq.md) and [troubleshooting](docs/troubleshooting.md).

## Contributing

Ideas, opening-line patterns, phrases for the checker and test cases are all welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [evals](evals/README.md).

## Licence

[MIT](LICENSE).
