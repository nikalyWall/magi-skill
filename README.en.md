![MAGI · Council of Three. Three voices. Your call.](docs/images/cover-en.png)

[Русский](README.md) · **English**　 | 　[Download skill ZIP](https://raw.githubusercontent.com/nikalyWall/magi-skill/main/downloads/magi.zip) · [Copy the prompt](downloads/magi.txt) · [Installation](#installation) · [Source](skills/magi/SKILL.md)

# MAGI — Council of Three

Would you open a beta to everyone on the waitlist with just two hours of support? Offer a friend a permanent role on your podcast? Spend another month on a project after a year of unpaid work?

MAGI gives **one model three perspectives** on a decision. Each voice takes a position, challenges another argument and names the evidence that would change its vote. You get a recommendation when there is a majority, the strongest objection and a small reversible step with a review point.

The protocol is written in Russian. It asks the model to answer in your language. Start in English or add “Answer in English.” The skill needs no separate API key, server or runtime. Your AI provider’s access requirements and fees still apply.

## Try it in any chat

Copy [the plain text instructions](https://raw.githubusercontent.com/nikalyWall/magi-skill/main/downloads/magi.txt) into a fresh conversation, then append your dilemma in the same message. If your agent already has the skill, invoke it with the message instead.

> Use MAGI. I want to invite all 80 people on our beta waitlist this Friday. I could invite eight volunteers for a week first. Last time eight testers asked six questions in one hour. I have two hours for support and my colleague hasn't agreed to weekend work. We haven't promised a date. Should I invite everyone?

In a test conversation all three voices preferred the smaller beta. The author then added one detail about the purpose of the test, plus two safeguards.

> We need at least 30 simultaneous users to test our shared calendar. Of the 80 people, 36 have picked the same time. Everyone agreed that support stops after two hours and resumes on Monday. I can stop the session if anything breaks.

![The vote changed from three against to two for and one abstention. Melchior still needs an estimate of the support queue.](docs/images/votes-en.png)

Eight users could never answer the main question. The support backlog still matters. Before Friday, confirm attendance and rehearse the stop procedure with disposable test data. If only 25 users join, glowing feedback still leaves the 30-person test incomplete.

## How to read the vote

| Voice | Focus | A question you might hear |
|---|---|---|
| **Melchior-1** · scientist | Costs, runway, sunk costs, evidence | Would the next month be worth paying for if you had invested nothing so far? |
| **Balthazar-2** · guardian | Consent, relationships, workload, trust | Who would handle the fallout on Saturday, and did they agree? |
| **Caspar-3** · free will | Desire, expectations, the cost of waiting | Would you still want to launch if nobody saw the announcement? |

All three vote on one proposal against the same alternative. Each can withhold their own support. Two votes **for** support the proposal. Two **against** favor the alternative. An abstention counts for neither side. With no majority, MAGI asks up to three questions that could change the decision and proposes a way to gather information.

**A 2–1 vote is not a success probability.** One model can make the same mistake three times. Read the objection and check the evidence before acting.

- Add new facts to see which votes change and why.
- Ask about a single argument for a short explanation.
- Start with **“New question”** for an unrelated case. Use a fresh chat for stronger separation. A phrase cannot erase stored history.

## Installation

### Local agents

Review [the skill](skills/magi/SKILL.md) and back up any existing `magi` folder first. With Git and Node.js installed, run **one command** from your project root. [Skills CLI](https://github.com/vercel-labs/skills) is a separate installer with its own telemetry and audit requests. Manual installation below avoids it.

```sh
npx skills add nikalyWall/magi-skill --skill magi -a codex --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a claude-code --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a antigravity --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a cursor --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a github-copilot --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a opencode --project --copy
```

Replace `--project` with `--global` for a personal install across projects. Preview the available skills with `npx skills add nikalyWall/magi-skill --list`. The installer may share a single `.agents/skills/` copy across several tools.

![Excerpt from a local Skills CLI project installation. Five agents use .agents/skills while Claude Code uses .claude/skills.](docs/images/install.png)

### Manual installation

Extract [magi.zip](https://raw.githubusercontent.com/nikalyWall/magi-skill/main/downloads/magi.zip) or copy the [magi folder](skills/magi/) from a checkout. Choose **one** destination below. The resulting path must end in `magi/SKILL.md`. On Windows, `~` stands for `%USERPROFILE%`. For a remote agent, the files have to be available in its workspace.

| Official documentation | Project directory | User directory | Invoke |
|---|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/magi/` | `~/.agents/skills/magi/` | `$magi` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/magi/` | `~/.claude/skills/magi/` | `/magi` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/magi/` | `~/.gemini/config/skills/magi/` | `/magi` or ask by name |
| [Cursor](https://cursor.com/docs/skills) | `.cursor/skills/magi/` | `~/.cursor/skills/magi/` | Ask to use `magi` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `.github/skills/magi/` | `~/.copilot/skills/magi/` | Ask to use `magi` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/magi/` | `~/.config/opencode/skills/magi/` | Ask to load `magi` |

### Claude.ai and ChatGPT

- **[Claude.ai](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — upload [magi.zip](https://raw.githubusercontent.com/nikalyWall/magi-skill/main/downloads/magi.zip) under **Plugins → Add → Upload plugin**. Older layouts use **Customize → Skills → + → Create skill → Upload a skill**. Claude may require code execution to be enabled. Use the skill ZIP, not the full repository archive.
- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** — where available, use **Skills → Add → Upload from your computer**. Follow the file format displayed by the uploader, review the scan and select the skill with `@`. If your account has no upload option, use the [plain prompt](downloads/magi.txt).

### Verify, update or remove

Open a new conversation and try the example above. Look for three named votes, a specific alternative and a reversible next step. If discovery fails, check folder nesting and capitalization, restart the client and confirm the workspace allows skills. In Claude Code try `/reload-skills`.

For a manual update, move the old folder outside the skills directory and copy the new one. To uninstall, leave it outside. For CLI installs use `npx skills list`, `npx skills update magi` or `npx skills remove magi --agent codex`, replacing the agent name as appropriate. Add `-g` for a global install. Check the target paths before confirming changes to a shared folder.

## Privacy and limits

The installed folder contains instructions, a license and optional Codex UI metadata. It has no executable code, analytics or conversation storage of its own. Your host controls access to tools, web search and retention. Keep private data out of prompts and public bug reports.

For high-stakes questions the protocol calls for reliable, linked sources and disclosure of verification gaps. Check those sources yourself and seek qualified advice when needed. Immediate danger takes priority over voting. MAGI provides advice only. Tool permissions remain under the control of the host.

[MIT license](LICENSE) · [Examples in Russian](docs/examples.md) · [Build and testing notes](docs/testing.md) · [Report a problem with a fictional example](https://github.com/nikalyWall/magi-skill/issues)
