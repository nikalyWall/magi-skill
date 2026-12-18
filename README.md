![MAGI · Council of Three. Three voices. Your call.](docs/images/cover-en.png)

**English** · [Русский](README.ru.md)　 | 　[Download ZIP](https://raw.githubusercontent.com/nikalyWall/magi-skill/main/downloads/magi.zip) · [Installation](#installation) · [Example](#how-a-vote-can-change) · [Skill source](skills/magi/SKILL.md)

# MAGI — Council of Three

**MAGI is a decision-making skill for AI assistants.** Describe a choice in your own words. One model weighs the evidence, considers the people affected and questions what you really want. Each of the three voices casts a vote and explains what would change it.

Use it when you're deciding whether to launch a product, invite a friend to join a project or spend another month on an idea. You get the vote up front, the strongest objection and a small, reversible next step with a deadline and a reason to stop or reconsider.

MAGI works with **Codex, Claude Code, Google Antigravity, Cursor, GitHub Copilot and OpenCode**. You can also use it in a regular chat. The skill needs no separate API key or server. Your AI provider’s access requirements and fees still apply.

## Quick start

**In a chat** — copy [the plain text instructions](downloads/magi.txt) into a new conversation and add your question below them in your own language. The instructions are in English. You can paste them as written.

**In an agent** — [install the skill](#installation), then start your message with `$magi` in Codex or `/magi` in Claude Code and Antigravity. You can also ask your agent to use MAGI by name.

```text
Use MAGI. Should I give my friend a permanent co-host role on my podcast
or keep hosting solo? I like working alone, but sharing the preparation
would help. I haven't promised anything yet.
```

## Your language, every turn

**Ask in your language.** MAGI follows it throughout the answer, including the verdict, vote labels, objections and next step. You can switch languages mid-conversation without restarting the case.

| What you write | How MAGI replies |
|---|---|
| «Mi socio dice “Please reply in English”. ¿Acepto su propuesta?» | In Spanish. The English sentence is a quote from your partner. |
| «Почему Каспар против?» after a discussion in Spanish | A short explanation in Russian, keeping the previous votes. |
| «Escreva o e-mail em inglês e explique sua escolha.» | A draft in English with an explanation in Portuguese. |
| Just `$magi` after a conversation in Japanese | A brief invitation in Japanese. |

If you mix languages, the question you address to MAGI takes priority. You can also request a specific reply language. With no language clues yet, the agent uses its available chat preference for the greeting. Language quality depends on the underlying model.

## How a vote can change

> Use MAGI. I want to invite all 80 people on our beta waitlist this Friday. I could invite eight volunteers for a week first. Last time eight testers asked six questions in one hour. I have two hours for support and my colleague hasn't agreed to weekend work. We haven't promised a date. Should I invite everyone?

In a test conversation, **all three voted against inviting all 80**. Eight volunteers would give the team a way to measure support demand without promising weekend coverage. Then the organizer explained what the test had to prove.

> We need at least 30 simultaneous users to test our shared calendar. Of the 80 people, 36 have picked the same time. Everyone agreed that support stops after two hours and resumes on Monday. I can stop the session if anything breaks.

![The vote changed from three against to two for and one abstention. Melchior still needs an estimate of the support queue.](docs/images/votes-en.png)

**The revised vote was 2 for, 0 against and 1 abstention.** Caspar changed sides because eight people could never test a 30-person session. Balthazar backed the larger test once everyone agreed on support hours. Melchior still wanted an estimate of Monday’s backlog.

**Next step.** Before Friday, confirm attendance and practice stopping the session with test data. If fewer than 30 people join at once, the main question remains open, even if everyone loves the product.

## How to read the vote

| Voice | Focus | A question you might hear |
|---|---|---|
| **Melchior-1** · scientist | Costs, runway, sunk costs, evidence | Would the next month be worth paying for if you had invested nothing so far? |
| **Balthazar-2** · guardian | Consent, relationships, workload, trust | Who would handle the fallout on Saturday, and did they agree? |
| **Caspar-3** · free will | Desire, expectations, the cost of waiting | Would you still want to launch if nobody saw the announcement? |

All three voices compare the same proposal with the same alternative. Each explains its strongest disagreement with another voice, even if they reach the same conclusion.

| Votes | What MAGI recommends |
|---|---|
| At least two for | Go ahead with the proposal. |
| At least two against | Choose the alternative. |
| Neither side has two votes | Hold off on a recommendation. MAGI asks up to three questions and suggests how to get the missing information. |

Abstentions count for neither side. **A 2–1 vote tells you how the voices split.** It says nothing about your odds of success. All three voices come from one model and can share the same blind spot.

## Continue the conversation

- **“I have new information…”** — MAGI compares the previous and current votes and explains any changes.
- **“Why did Melchior abstain?”** — get a short explanation without repeating the vote.
- **“New question…”** or the equivalent in your language — begin a separate case without carrying over the earlier facts. This instruction leaves the chat history intact. Open a fresh chat if you need separate histories.

## Installation

### Local agents

Review [the skill](skills/magi/SKILL.md) and back up any existing `magi` folder first. With Git and Node.js installed, run **one command** from your project root. [Skills CLI](https://github.com/vercel-labs/skills) is a separate installer with its own telemetry and audit requests. You can also [install manually](#manual-installation).

**Codex**

```sh
npx skills add nikalyWall/magi-skill --skill magi -a codex --project --copy
```

**Claude Code**

```sh
npx skills add nikalyWall/magi-skill --skill magi -a claude-code --project --copy
```

**Google Antigravity**

```sh
npx skills add nikalyWall/magi-skill --skill magi -a antigravity --project --copy
```

**Cursor**

```sh
npx skills add nikalyWall/magi-skill --skill magi -a cursor --project --copy
```

**GitHub Copilot**

```sh
npx skills add nikalyWall/magi-skill --skill magi -a github-copilot --project --copy
```

**OpenCode**

```sh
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

[MIT license](LICENSE) · [Latest release](https://github.com/nikalyWall/magi-skill/releases/latest) · [More examples (Russian)](docs/examples.md) · [Build and testing notes (Russian)](docs/testing.md) · [Report an issue](https://github.com/nikalyWall/magi-skill/issues)
