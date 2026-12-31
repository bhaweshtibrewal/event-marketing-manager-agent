<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Event Marketing Manager Agent: Give the date and the guest count. Get every task and the day to go, shrink or cancel. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Event Marketing Manager: plan your event down to the last thank you

AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Give the date and the guest count. Get every task and the day to go, shrink or cancel.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/event-marketing-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of countdown.py on invented sign-ups: two weeks before it says push, one week before it says cancel or shrink." width="100%"></picture></p>

</div>

**Event Marketing Manager Agent** is a free, open-source AI agent skill. It turns a date and a guest count into dated tasks, the invitations you need and the day to go, shrink or cancel. It also runs the marketing for an in-person event from invite to follow-up, then reuses the kit for the next city. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>What is late already</h3>

<img align="right" src="assets/row-1.svg" alt="What is late already: a captured run" width="470">

Every task gets its date, counted back from the day. The ones you should have done come first.

<br clear="all">

<h3>No link until the page is live</h3>

<img align="right" src="assets/row-2.svg" alt="No link until the page is live: a captured run" width="470">

A code is only minted once you confirm its page exists, so a flyer never goes out pointing at nothing.

<br clear="all">

<h3>Retired links stay taken</h3>

<img align="right" src="assets/row-3.svg" alt="Retired links stay taken: a captured run" width="470">

A retired slug is never given out again, so an old printed code cannot land on the wrong page.

<br clear="all">

**What it won't do:** the launch of a product (use the [Launch Planner Agent](https://github.com/bhaweshtibrewal/launch-planner-agent)) or editing event footage (use the [Event Highlight Editor Agent](https://github.com/bhaweshtibrewal/event-highlight-editor-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Go, push, shrink or cancel

Give it the date and how many people you want in the room. It gives back every task with its date, how many people to
invite, the day you must start and what is late already. Two weeks before, it reads the sign-ups. A captured run on
`examples/signups.csv` (invented):

```text
$ python3 countdown.py --date 2027-05-20 --guests 60 --today 2027-05-06 --signups signups.csv
60 in the room needs 100 sign-ups (show rate 60%) and 286 invitations by hand (yes rate 35%).
14 days to go. Left out: 2 cancelled; 1 signed up twice, counted once.
24 sign-ups now. At this pace about 53 by the day and about 32 in the room.
PUSH. You are 21 sign-ups behind for 60 guests. Or order for 32 and close half the room.

$ python3 countdown.py --date 2027-05-20 --guests 60 --today 2027-05-13 --signups signups.csv
60 in the room needs 100 sign-ups (show rate 60%) and 286 invitations by hand (yes rate 35%).
7 days to go. Left out: 2 cancelled; 1 signed up twice, counted once.
24 sign-ups now. At this pace about 37 by the day and about 22 in the room.
UNDER YOUR MINIMUM of 30. Cancel or shrink today, before people travel.
```

- Plans the event back from its date with `scripts/countdown.py` and `references/countdown.md`.
- Plans the kit with `references/kit-checklist.md`, marking each piece short (for the room) or long (for email).
- Keeps one approved look across rounds and cities.
- Specs an RSVP page with a clear consent line, its own data store and a deletion date.
- Mints short links for printed QR codes with `scripts/qr_registry.py`, which never hands out a slug twice.
- Builds the stage deck from the run-of-show sheet so changes flow one way.
- Writes the post-event highlight brief, thank-you note and lessons for the next city.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/event-marketing-manager-agent
cd event-marketing-manager-agent/examples
python3 ../skills/event-marketing-manager-agent/scripts/countdown.py --date 2027-05-20 --guests 60 --today 2027-05-06 --signups signups.csv
python3 ../skills/event-marketing-manager-agent/scripts/countdown.py --date 2027-05-20 --guests 60 --today 2027-05-13 --signups signups.csv
python3 ../skills/event-marketing-manager-agent/scripts/countdown.py --date 2027-05-20 --guests 60 --today 2027-04-02 | grep -E "Start by|LATE"
python3 ../skills/event-marketing-manager-agent/scripts/qr_registry.py mint registry.json pune-invite https://example.org/rsvp flyer
python3 ../skills/event-marketing-manager-agent/scripts/qr_registry.py mint registry.json pune-invite https://example.org/rsvp-v2 flyer --exists
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/event-marketing-manager-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add event-marketing-manager -- npx -y bhaweshtibrewal-crew --only event-marketing-manager-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/event-marketing-manager-agent.md`, or detects what it can from your project and asks at most 3 short questions with suggested
defaults. It looks for past events, print specs and a QR short-link registry, then asks who signs off on wording. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/event-marketing-manager-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes. A rate is a rule of thumb until the founder has their own.
- Order food for the people expected, not for the sign-ups.
- A printed link cannot be changed. Every code points to a short link the founder controls and that link is never reused.
- Collect only what the event needs, say why, keep it in one place and delete it on a set date.
- Ask for photo and video consent at registration and at the door. Mark people who said no.
- No partner, speaker or sponsor in public before a written yes.
- Keep the approved look from round to round. A new style needs an explicit ask.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- Planning the marketing for an in-person event.
- Making invites, an RSVP page, a one-pager and a stage deck.
- Reusing a past event's kit in a new city.
- Preparing QR codes for print.
- Wrapping up an event with a highlight brief and thank-you note.

## Example prompts

```text
We are hosting a breakfast meetup for small business owners next month. Plan the kit, spec the RSVP page, mint the
QR links for the flyer and table cards. Then build the stage deck from this run-of-show sheet.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Event Marketing Manager Agent is one folder in the open Agent Skills format (`skills/event-marketing-manager-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install event-marketing-manager-agent@bhaweshtibrewal` or copy `skills/event-marketing-manager-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/event-marketing-manager-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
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
git clone https://github.com/bhaweshtibrewal/event-marketing-manager-agent
mkdir -p ~/.agents/skills && cp -R event-marketing-manager-agent/skills/event-marketing-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Event Marketing Manager Agent?

Event Marketing Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It turns a date and a guest count into dated tasks, the invitations you need and the day to go, shrink or cancel. It also runs the marketing for an in-person event from invite to follow-up, then reuses the kit for the next city.

### Is Event Marketing Manager Agent a Claude skill?

Yes. Event Marketing Manager Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Event Marketing Manager Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Event Marketing Manager Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/event-marketing-manager-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Event Marketing Manager Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Event Marketing Manager Agent installed?

Run `npx skills add bhaweshtibrewal/event-marketing-manager-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Event Marketing Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install event-marketing-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/event-marketing-manager-agent
/plugin install event-marketing-manager-agent@event-marketing-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/event-marketing-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/event-marketing-manager-agent
cp -R event-marketing-manager-agent/skills/event-marketing-manager-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/event-marketing-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/event-marketing-manager-agent/SKILL.md  the workflow (Agent Skills format)
AGENTS.md                         the same workflow for other agents
skills/event-marketing-manager-agent/references/   kit checklist, RSVP and data, run-of-show to deck
skills/event-marketing-manager-agent/scripts/qr_registry.py   permanent short links for printed QR codes
skills/event-marketing-manager-agent/scripts/countdown.py     dated plan and the go or cancel check
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/event-marketing-manager-agent/references/   kit checklist, RSVP and data, run-of-show to deck
tests/                            plain-assert tests (python3 tests/run_all.py)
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
python3 tests/run_all.py   # the tests: standard library only, no network
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/event-marketing-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/event-marketing-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Event%20Marketing%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/event-marketing-manager-agent/edit/main/skills/event-marketing-manager-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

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

Event Marketing Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
