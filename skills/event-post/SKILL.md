---
name: event-post
description: Turn an event, meetup, talk, workshop or conference into a LinkedIn recap told as a story, without guessing names, titles or details. Use when someone says "I went to a meetup", "write about the event", "recap this talk", "I met some people at...", or shares notes or photos from an event.
argument-hint: "<event notes, voice-note transcript or photo descriptions>"
---

# Event recap

Event posts name real people and organisations, so accuracy matters more than polish: a wrong name, role or event title is worse than a plain sentence.

## Steps

1. Read `~/.linkedin-story-writer/voice.md` and `~/.linkedin-story-writer/learning.md` if they exist (see the `write-post` skill).
2. **Build a fact sheet** from what the person gave: event name, organiser, place, date, how they got involved, people met (exact spellings), talks or conversations, takeaways, who to thank. Mark each item confirmed or missing.
3. **Ask only for missing details that change the post,** one at a time. The most useful question is usually: "What's one thing someone said there that stuck with you?" That line is what makes a recap personal. Never invent it; leave a placeholder until they answer.
4. **Check names.** Use names exactly as given. If a spelling looks uncertain (often from voice notes), ask.
5. **Write one draft,** usually 100-200 words. If the person said "just write it" with only a line or two, follow the `write-post` placeholder rule: at most 2 placeholders, a shorter post built from what they gave, and the one most useful question underneath. Leave out people, organisers and companies they didn't name rather than adding a placeholder for each.
   - Open on the moment that stayed with them, not "Had a lovely time at...". The event, place and day can come in the second line.
   - Then the specific point from the talk or conversation, in their words, and what it made them realise, with a line on why it matters.
   - People met and what they gained, then thanks by name.
   - Close with whatever fits this post: a genuine question, congratulations, or a forward-looking line. Don't reuse the same closing every time.
6. Run the `check-post` skill, then show the draft in a ```post block with the fact sheet's open items underneath, following steps 7-9 of the `write-post` skill.
7. If they shared photos, suggest which to use and in what order, based only on what they describe.

## Never

- Invent event titles, attendee counts, speaker roles, job titles, quotes, relationships or endorsements.
- Infer what a photo shows beyond what the person said.
- Change the order of what happened before, during and after.
- Post or tag anyone. Remind them to check tags themselves.
