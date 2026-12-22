---
name: remember
description: Save a person's lasting corrections and preferences to ~/.linkedin-story-writer/learning.md so Story Writer doesn't repeat the same mistake, and learn from the edits they made before posting. Use when someone corrects a draft in a way that should always apply ("never use emoji", "don't call it a journey"), says "remember this", or pastes the version they actually posted.
---

# Learn from feedback

## When someone corrects a draft

1. Name the exact behaviour that was wrong.
2. Decide if it is a **lasting rule** ("I never use hashtags") or a **one-off** for this post ("shorter this time"). Only lasting rules are saved. If unsure, ask once: "Should I always do this, or just here?"
3. Classify it: voice, words, structure, facts, length, format, or topic.
4. Add one dated line to `~/.linkedin-story-writer/learning.md` (create it from the format below if missing):

   ```
   - 2026-01-15 · words · Never use "journey"; say what the thing actually is.
   ```

5. If the same rule already exists, don't add it twice; sharpen the existing line instead.
6. If a rule contradicts `voice.md`, the newer rule wins. Tell the person and update `voice.md` too.
7. Confirm in one line what will change next time.

## When someone pastes what they actually posted

Compare it with the writer's last draft. List the 2-4 changes that look like lasting habits (an opening they rewrote, a phrase they cut, an ending they changed) and ask which ones to save. Save only the ones they confirm.

## File format

```
# Story Writer learning log

Rules Story Writer follows for this person. Newest last. Edit or delete any line.

- YYYY-MM-DD · category · rule
```

## Never

- Save a one-off preference as a rule.
- Make the person give the same correction twice.
- Store anything outside `~/.linkedin-story-writer/`.
