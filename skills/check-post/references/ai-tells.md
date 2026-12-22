# AI tells and how to fix them

The script reads its word list from `scripts/stock_phrases.txt`. Edit that file to add or remove phrases; one phrase per line, `#` for comments.

## Stock words and phrases

Generated text leans on a small set of words. One alone is fine; several in one post is a tell. Common ones, with plainer options:

| Instead of | Try |
| --- | --- |
| delve into | look at, dig into |
| leverage | use |
| unlock, unleash | open up, get, make possible (or say what actually happens) |
| game-changer | say what changed |
| journey | the actual thing: the project, the year, the job search |
| navigate the landscape | deal with, work through |
| in today's fast-paced world | cut it |
| it's worth noting that | cut it |
| at the end of the day | cut it, or "in the end" |
| robust, seamless, cutting-edge | say the specific quality |
| I'm thrilled / excited to announce | say the news plainly |
| let that sink in | cut it |
| here's the thing | cut it |
| foster, empower, elevate | say what people actually do |
| a testament to | shows |

## Sentence shapes that sound generated

| Shape | Example | Fix |
| --- | --- | --- |
| Empty contrast | "It's not just a tool, it's a mindset." | Say the one thing that is true. |
| Triple stack | "Faster. Smarter. Better." | Keep the one that matters and prove it. |
| Fragment stairs | One short fragment per line, five lines in a row | Join them into real sentences. |
| Reveal bridge | "The result? ...", "The best part? ..." | State it directly. |
| Fake question | "Want to know the secret?" | Cut it and give the point. |
| Performed sincerity | "I'll be honest with you..." | Just be honest; drop the label. |
| Slogan ending | "Keep learning, keep growing." | End on the last real point of the story. |
| Even rhythm | Every sentence about 12 words | Mix one long sentence with one very short one. |

## Typography

- Em dashes: one per post at most. Replace others with a comma, full stop or brackets.
- Curly quotes and the single-character ellipsis (…) are fine on LinkedIn, but the script can straighten them with `--fix` if the person prefers.
- Invisible characters (zero-width spaces and joiners, soft hyphens, non-breaking spaces, byte-order marks) are always removed.
