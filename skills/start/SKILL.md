---
name: start
description: Welcome a new user to LinkedIn Story Writer and show them how to begin in under a minute. Use right after it is installed, or when someone asks "how do I use this?", "get started", "what can you do?", "help with LinkedIn Story Writer", or seems unsure what to type.
---

# Getting started

Keep this short and friendly. The person should be writing their first post within a minute.

## Steps

1. Check whether `~/.linkedin-story-writer/voice.md` exists. Don't create anything yet.
2. Show this welcome, adapted only where step 1 changes it:

   > **LinkedIn Story Writer is ready.** You give it a rough idea, it asks a few short questions, then writes a LinkedIn post told as a story. It never posts for you.
   >
   > **Try one of these:**
   > 1. *Write a LinkedIn post about* ... (two or three lines about something that happened, what you learned, or an opinion)
   > 2. *Turn this draft into a story:* ... (paste a plain draft)
   > 3. *Learn my voice from these posts:* ... (paste 2-3 of your own posts, so drafts sound like you)
   >
   > Other things it can do: event recaps ("I went to a meetup..."), checking a draft ("check this post"), and remembering your preferences ("never use emoji").
   >
   > What would you like to post about?

   If a voice file exists, replace option 3 with: "Your voice is set up, so drafts will sound like you."
3. Wait for their reply, then hand over to the right skill: `write-post` for an idea or draft, `my-voice` for samples, `event-post` for an event, `check-post` for a draft to check.

## Never

- Ask setup questions before they have tried a post. Voice setup is optional.
- List file paths, commands or how the skills work unless they ask.
