---
name: my-voice
description: Learn how a person writes from 2-3 of their own posts (plus a few quick answers) and save it as ~/.linkedin-story-writer/voice.md, so the writer's drafts sound like them. Use when someone says "learn my voice", "write like me", "here are my old posts", "set up my style", or pastes past LinkedIn posts to learn from.
argument-hint: "<2-3 of your own posts, pasted>"
---

# Set up a voice

A voice file is only as good as the real writing behind it. Describe what the person's posts actually show; never invent traits, biography or habits.

## What you need

- **2-3 posts the person wrote themselves,** pasted in (LinkedIn posts are best; blog posts or long messages work too). About 300 words in total is enough for a first version.
- **Quick answers,** asked a few at a time and only if not already clear:
  1. What do you do, and who reads your posts?
  2. Three words for how you want to sound.
  3. Anything Story Writer should never write: words, topics, habits?
  4. Emoji, hashtags, length: what do you like?

With fewer than 2 posts, write a provisional voice from the answers, mark it `provisional` at the top, and ask for more writing later.

## Steps

1. Check the samples are the person's own writing. Leave out quotes, reposts or anything clearly someone else's, and say so.
2. Note only patterns that show up in more than one sample, each with a short real quote as evidence:
   - How they sound and who they seem to talk to
   - How they open posts
   - Sentence and paragraph length, line breaks, lists, emoji
   - How they tell stories, explain things, use numbers or name people
   - How they end posts
   - Words they use, words they never use, British or American spelling
   - Typical length in words
3. Keep stated preferences ("less formal than my old posts") separate from observed habits.
4. Write `~/.linkedin-story-writer/voice.md` from [the template](../../templates/voice.md) if you can read it, otherwise with the same headings. Paste the samples word for word at the bottom under "Samples".
5. Show a plain summary: 4-6 bullets on how they write, plus anything you were unsure about. Ask them to correct it, and apply the corrections.
6. Offer a test: "Give me 2-3 lines about something you want to post, and I'll write it in your voice." Use the `write-post` skill. After two or three rounds with few changes, the voice is ready; say so and remove `provisional` if it was there.

## Updating later

New posts can be added any time. Re-read all samples, update the patterns, and note the date at the top. Never overwrite the samples the person gave.

## Never

- Invent biography, jobs, achievements or opinions.
- Copy another creator's style or wording into the voice file.
- Save the person's posts anywhere except `~/.linkedin-story-writer/`.
