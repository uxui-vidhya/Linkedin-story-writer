---
name: check-post
description: Check a LinkedIn draft before it goes out - AI-sounding phrases, invisible characters, length, the "see more" cut, leftover placeholders, rhythm, hashtags and emoji - then fix what it finds without changing the meaning. Use when someone says "check my post", "does this sound like AI?", "make this sound human", "review this draft", and always before the writer's post skill shows a draft.
argument-hint: "<the draft to check>"
---

# Check a draft

The goal is a post that reads like a person wrote it, says only true things, and fits LinkedIn. The check runs offline on the text; nothing is sent anywhere.

## Steps

1. **Run the script** when a shell is available. Save the draft to a temporary file, then run:

   ```bash
   python3 scripts/check_draft.py draft.txt
   ```

   (`scripts/` is in this skill's folder.) It needs only Python 3, with no packages. Add `--json` for machine-readable output, or `--fix` to print a copy with invisible characters and typographic quirks cleaned up.
   No shell? Apply the checklist below by hand.
2. **Fix what it flags,** using [ai-tells.md](references/ai-tells.md). Rewrite the sentence; don't just swap a word, because a swapped word in the same sentence shape still sounds generated.
3. **Read it as the person.** Does every line still mean what they meant? Undo any fix that changed their meaning or removed their personality.
4. **Report briefly** unless asked for the full report: one line on what changed, plus any placeholder or claim still to confirm.

## Checklist (the same checks by hand)

- [ ] No phrases from the stock list in [ai-tells.md](references/ai-tells.md); no "It's not X, it's Y" contrasts used as filler; no stacks of three adjectives or three short fragments.
- [ ] At most one em dash in the post. Prefer commas, full stops or brackets.
- [ ] No invisible characters (zero-width spaces, non-breaking spaces, soft hyphens).
- [ ] The first two lines work on their own as a hook, in under about 200 characters.
- [ ] Under 3,000 characters (LinkedIn's limit for a post); usually 120-250 words.
- [ ] Sentence lengths vary. Not every paragraph is one line.
- [ ] Specific details: at least one name, number, place or concrete example the person gave.
- [ ] No placeholders left in a version marked final.
- [ ] Hashtags: none or up to three, at the end, only if the person wants them.
- [ ] Emoji: none unless the person's voice uses them.
- [ ] Every claim is the person's own experience or has a source.
- [ ] The ending is earned: no generic motivation, no forced question.

## Honesty about the check

These are writing heuristics, not an AI detector. A good score means the draft avoids common machine habits; it does not promise any detector's verdict, and Story Writer never claims a post is "undetectable".
