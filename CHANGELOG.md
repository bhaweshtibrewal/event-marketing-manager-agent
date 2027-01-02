# Changelog

All notable changes to Event Marketing Manager Agent are listed here. Versions follow semantic versioning.

## v0.5.3

- Fixed: `qr_registry.py export` on a file that does not exist gave an empty list as if there were no codes. It says so now. So do `retire`
  and `retarget`. The first code in a new file says that a new registry was started, so a typing mistake in the name is seen.
- Fixed: a place of two words without quotes was cut to its first word.
- Fixed: a broken registry file ended in a crash. It gives one line now and the file stays as it is. Saving can no longer leave half a file.
- Fixed: `countdown.py --signups` with `--ics` wrote no calendar file and did not say so.
- Fixed: "Start by" could be a day that is already over. It also differed from the day in the list when that was moved from a weekend.
- New line: a status that may mean no, such as "declined" and "waitlist", is named with its number. Before, it counted as coming without a word.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Event Marketing Manager: plan your event down to the last thank you". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New `scripts/countdown.py`: from a date and a guest count to dated tasks, the invitations needed, the day they must start, what is late already and the sign-ups that mean go or cancel. It reads a sign-up file and writes a calendar file when asked.
- New `references/countdown.md`: what changes at 30, 60 and 150 guests, the two decision days, money for each guest, what to cut when late and ready wording for seven messages.
- New worked example with an invented event.
- The skill now says plainly that `qr_registry.py` does not open the page: you confirm it.
- `SKILL.md` is shorter and asks three things to start. Setup is optional.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- `references/whatsapp-and-sms.md`: the WhatsApp and SMS rules this job needs, from the official sources with the date they were read. The workflow links it.
- The skill description uses more of the words people say for this job, so an agent finds it for an everyday request.
- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `event-marketing-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
