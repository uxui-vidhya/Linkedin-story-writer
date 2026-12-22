# How it works

Every post goes through the same eight steps. You can skip most of them by saying "just write it".

| Step | What happens | You can say |
| --- | --- | --- |
| 1. Your idea | You paste 2-3 lines, notes, a voice-note transcript or a full draft | |
| 2. Read back | It says in one or two lines what the story is and what's missing | "That's not it, the story is..." |
| 3. Story questions | Up to five short questions, one at a time | "skip", "just write it" |
| 4. Opening lines | 2-3 first lines, each built a different way, with one recommended | "use the second one" |
| 5. Draft | One full draft, or two variations if you ask | "give me two variations" |
| 6. Check | It checks its own draft for AI-sounding phrases and LinkedIn limits, and fixes what it finds | "show me the check" |
| 7. Revise | You ask for changes; lasting preferences are remembered | "shorter", "never use emoji" |
| 8. Final | A clean, copy-ready post | "final", "save it" |

## The story questions

A good post has five parts. It asks only about the ones your idea is missing:

| Part | The question |
| --- | --- |
| The moment | When did this happen, and where were you? |
| The tension | What did you expect, and what actually happened? |
| The change | What's different now in how you think or work? |
| The proof | Is there a number, a name or a small detail you can share? |
| The reader | Who do you want to read this, and is anything off limits? |

It stops asking once it has the moment, the change and one specific detail.

## Opening lines

LinkedIn shows only the first two or three lines before "see more", so the opening matters most. It picks from 12 patterns, such as *inside the scene*, *expected vs. got*, *small confession* and *one specific number*. You see 2-3 different ones each time. The full list is in [hooks.md](../skills/write-post/references/hooks.md).

## Placeholders instead of made-up facts

It never invents a number, a name, a job title, a quote or an opinion. When something is missing, it writes a placeholder such as `[what they said about pricing]` and lists it under the draft. It keeps placeholders to two at most: with very little to go on, it writes a shorter post and asks you the one question that would help most. If you say "final" with a gap still open, it asks whether to fill it or cut it.

## The draft check

Before you see a draft, it is checked for:

- stock phrases ("game-changer", "thrilled to announce", "let that sink in" and about 40 more)
- sentence shapes that sound generated ("It's not X, it's Y", "The result? ...")
- more than one em dash, and invisible characters copied in from other tools
- an opening over about 200 characters, which LinkedIn cuts off
- posts over LinkedIn's 3,000-character limit
- sentences that are all the same length
- more than three hashtags, or lots of emoji
- placeholders still left in

The check runs on your computer and sends nothing anywhere. It's a writing aid, not an AI detector. You can run it on any text: see [The skills](skills.md#check-post).

## What it remembers

| File | What's in it | Written by |
| --- | --- | --- |
| `~/.linkedin-story-writer/voice.md` | How you write, with your sample posts | `my-voice` |
| `~/.linkedin-story-writer/learning.md` | Your lasting rules, such as "never use emoji" | `remember` |
| `~/.linkedin-story-writer/drafts/` | Posts you asked it to save | `write-post` |

All three are plain text. Open them in any editor to read, change or delete lines. Nothing is created until there's something to save.
