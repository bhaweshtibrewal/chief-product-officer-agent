<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Chief Product Officer Agent: Rank the road map and judge release readiness. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Chief Product Officer Agent: AI CPO agent

<h3>The product chief that turns open questions into answers you can give in one line.</h3>

Works in Claude Code, ChatGPT, Gemini, Codex, Cursor and GitHub Copilot.

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.4.0" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/chief-product-officer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: two open product questions, each with options and a pick, then the founder's one-line answer." width="100%"></picture></p>

</div>

**Chief Product Officer Agent** is a free, open-source AI agent skill. It ranks the road map, writes decision cards, runs the spec-then-plan gate and judges release readiness. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A road map with reasons</h3>

<img align="right" src="assets/row-1.svg" alt="A road map with reasons: quoted from the worked example" width="470">

Every item carries the one reason it sits where it does, so the order can be argued with.

<br clear="all">

<h3>Not ready means it says what is missing</h3>

<img align="right" src="assets/row-2.svg" alt="Not ready means it says what is missing: quoted from the worked example" width="470">

It checks the runbook, the words, support and what to watch before a feature goes on for everyone.

<br clear="all">

<h3>A no that keeps the customer</h3>

<img align="right" src="assets/row-3.svg" alt="A no that keeps the customer: quoted from the worked example" width="470">

It names the rule the request breaks and offers something you can do instead.

<br clear="all">

<h3>Specs you can test</h3>

<img align="right" src="assets/row-4.svg" alt="Specs you can test: quoted from the worked example" width="470">

It turns a hopeful line in a spec into something a person can run and pass or fail.

<br clear="all">

**What it won't do:** writing one feature's spec (use the [Core Product Manager Agent](https://github.com/bhaweshtibrewal/core-product-manager-agent)) or running the metric queries (use the [Product Analyst Agent](https://github.com/bhaweshtibrewal/product-analyst-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Chief Product Officer agent decides what the product does next and keeps every build honest.

1. **Orient.** Reads the product anchor, the north star, the tracker and open decisions.
2. **Rank the road map.** Gates first, then five ranking questions, one reason per line.
3. **Decision cards.** Two options, a starred recommendation, evidence and the one place that changes.
4. **Spec-then-plan gate.** No build without an approved spec and a reviewed plan.
5. **Release readiness.** A checklist and a two-option verdict for each switch.
6. **Plan blocks.** One owner, inputs and a done-when per task, ready to run.
7. **Weekly brief.** KPIs, shipped with evidence, slipped, priorities, decisions and risks.
8. **Say no.** A clear no for asks that fail a gate, with the gate and an alternative.

It ranks the whole road map and judges switches. Single specs, actor tables and acceptance belong to the Core Product
Manager Agent. The references include a north star template and a worked week at an invented invoicing tool.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/chief-product-officer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add chief-product-officer -- npx -y bhaweshtibrewal-crew --only chief-product-officer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/chief-product-officer-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It looks for your product anchor, north star and backlog, then offers a one-paragraph draft of whichever is missing. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/chief-product-officer-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers, customers or quotes. A number you do not have is written `[DATA_NEEDED]`.
- Every claim names its source: a file, a ticket, a dashboard or a person's stated decision with its date.
- Every recommendation shows its evidence, a confidence and what would change it.
- The final call on money, legal words, public claims and production switches belongs to a named human owner. You
  prepare the decision. You do not take it.
- Name example customers Company A, Company B and so on. Never invent real-sounding names.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "What should the product team work on this week?"
- "Rank these backlog items and tell me why."
- "We need a decision from the founder on this. Write it up."
- "Is this feature ready to switch on for everyone?"
- "Write the spec gate checklist for this feature before anyone builds."
- "Split this product ask across the PMs, the designer and the analyst."
- "Write this week's product brief."
- "Say no to this feature request with a reason."
- "Define our north star metric."

## Example prompts

```text
Rank the open items in docs/backlog.csv against our strategy in docs/vision.md. Gate first, then rank, one reason per line.

We need the founder to decide on trial length and seat limits. Write decision cards with a recommendation and the file each answer changes.

Is the new billing switch ready to turn on for everyone? Run the readiness checklist against docs/runbooks/billing.md.

A customer wants built-in payroll. Check it against our gates and write the no with an alternative.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Chief Product Officer Agent is one folder in the open Agent Skills format (`skills/chief-product-officer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install chief-product-officer-agent@bhaweshtibrewal` or copy `skills/chief-product-officer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/chief-product-officer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/chief-product-officer-agent
mkdir -p ~/.agents/skills && cp -R chief-product-officer-agent/skills/chief-product-officer-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Chief Product Officer Agent?

Chief Product Officer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It ranks the road map, writes decision cards, runs the spec-then-plan gate and judges release readiness.

### Is Chief Product Officer Agent a Claude skill?

Yes. Chief Product Officer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Chief Product Officer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Chief Product Officer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/chief-product-officer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Chief Product Officer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Chief Product Officer Agent installed?

Run `npx skills add bhaweshtibrewal/chief-product-officer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Chief Product Officer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install chief-product-officer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/chief-product-officer-agent
/plugin install chief-product-officer-agent@chief-product-officer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/chief-product-officer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/chief-product-officer-agent
cp -R chief-product-officer-agent/skills/chief-product-officer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/chief-product-officer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/chief-product-officer-agent/SKILL.md          the workflow (Agent Skills format)
skills/chief-product-officer-agent/references/       playbooks, templates and checklists the workflow loads
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/chief-product-officer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Chief Product Officer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
