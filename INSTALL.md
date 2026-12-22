# Install guide for Claude

<!-- This file is written for Claude (or another coding agent) to follow when a
person shares this repository and asks to install it. People can follow it too. -->

When someone asks you to install LinkedIn Story Writer from this repository:

1. **Check for Claude Code.** Run `claude --version`. If it isn't installed, stop and tell the person to install Claude Code first from https://code.claude.com, then ask again.
2. **Install the plugin** by running these two commands in a shell:

   ```bash
   claude plugin marketplace add uxui-vidhya/linkedin-story-writer
   claude plugin install linkedin-story-writer@linkedin-story-writer
   ```

   If the plugin commands aren't available, use the fallback instead: clone the repository and copy each folder in `skills/` into `~/.claude/skills/`, without overwriting any skill already there:

   ```bash
   git clone https://github.com/uxui-vidhya/linkedin-story-writer.git /tmp/linkedin-story-writer
   mkdir -p ~/.claude/skills
   cp -Rn /tmp/linkedin-story-writer/skills/* ~/.claude/skills/
   ```

3. **Confirm it worked.** With the plugin route, `claude plugin list` shows `linkedin-story-writer`. With the fallback, `~/.claude/skills/write-post/SKILL.md` exists.
4. **Tell the person how to start**, in these words:

   > LinkedIn Story Writer is installed. Start a new Claude Code session (type `/exit`, then `claude`), then either type `/linkedin-story-writer:start` for a quick tour, or just say: *Write a LinkedIn post about...* followed by two or three lines about your idea.

   With the fallback install, the tour command is `/start`.

Don't create the `~/.linkedin-story-writer/` folder during install. The skills create it the first time they need to save something.
