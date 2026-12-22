# The skills

You don't need to remember commands. Plain requests ("write a post about...") pick the right skill. Commands are there if you want them.

With the plugin, commands start with `/linkedin-story-writer:`, for example `/linkedin-story-writer:write-post`. With the clone route, they are just `/write-post`.

## start

A one-minute welcome with three ways to begin.

- "I just installed this. How do I use it?"
- "What can you do?"

## write-post

The main flow: idea, story questions, opening lines, draft, check, revise, final. See [How it works](how-it-works.md).

- "Write a LinkedIn post about: ..."
- "Turn this draft into a story: ..."
- "Just write it, no questions: ..."
- "Give me two variations"
- "Help me with the opening line first"

It also handles a finished draft you want polished (it keeps your structure), and a link or article you want to share (it asks what you took from it, and credits the source).

## event-post

Recaps of events, meetups, talks and workshops. It builds a fact sheet first and never guesses names, titles, organisers or numbers. The most useful thing you can give it is one thing someone said that stuck with you.

- "I went to a design meetup yesterday. Met two founders, one talk on accessibility stuck with me."
- "Recap this workshop: ..."

## check-post

Checks any draft, not just ones it wrote, and fixes what it finds without changing your meaning.

- "Check this post: ..."
- "Does this sound like AI?"

You can also run the checker yourself, with Python 3 and nothing else:

```bash
python3 skills/check-post/scripts/check_draft.py my-draft.txt          # report
python3 skills/check-post/scripts/check_draft.py my-draft.txt --json   # report as JSON
python3 skills/check-post/scripts/check_draft.py my-draft.txt --fix    # cleaned copy
```

With the plugin, the script lives in the plugin's folder under `~/.claude/plugins/`. It's easier to just ask Claude to check the draft. The phrase list is [stock_phrases.txt](../skills/check-post/scripts/stock_phrases.txt), and you can add your own.

## my-voice

Learns how you write from 2-3 of your posts. See [Your voice](voice.md).

- "Learn my voice from these posts: ..."
- "Here are three more of my posts, update my voice"

## remember

Saves lasting preferences so you never repeat a correction.

- "Never use emoji in my posts"
- "Remember: I always write in British English"
- "Here's what I actually posted: ..." (it compares this with its draft and asks which of your edits to keep as rules)

It asks "always, or just this time?" when a correction could be either.
