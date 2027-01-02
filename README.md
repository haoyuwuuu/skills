# Skills

Personal [Agent Skills](https://agentskills.io) for Claude, Codex and Gemini CLI, kept in one place.

A skill is a folder of instructions that teaches the model one of my workflows. The model sees only a skill's short description until a request needs it, then loads the full instructions, so I set up a workflow once instead of re-explaining it in every chat. Every skill here follows the open Agent Skills format, so the same folder works in all three tools: `scripts/install.sh` links the skills into each one, and Claude Code can also install them from GitHub as a plugin. The current skills are listed [at the end](#current-skills).

## Layout

```text
skills/<name>/SKILL.md            one folder per skill
template/                         starting point for a new skill (SKILL.md and references/)
common/                           files that several skills use, named by their path here
scripts/validate.py               checks the skills (CI runs it on every push)
scripts/install.sh                links skills for Claude Code, Codex and Gemini CLI
.claude-plugin/marketplace.json   Claude Code plugin marketplace
AGENTS.md                         rules for skills; CLAUDE.md and GEMINI.md import it
```

## Install

Install the whole repo, not a single skill. Several skills read shared files from `common/`, which sits beside `skills/` and not inside any skill's folder. Both ways below keep it in place: the links point into the clone, and the plugin holds the whole repo. A skill folder that is copied or uploaded on its own, for example to the Claude app, can't find those files, and the skill stops to say so.

Run the commands from a clone of this repo:

```sh
git clone https://github.com/haoyuwuuu/skills.git
cd skills
```

### Claude Code

```sh
scripts/install.sh claude
```

This links each skill into `~/.claude/skills`, so an edit to a skill takes effect at once. Start a new session, then type `/skill-name ...` or simply ask; Claude loads a skill when the request matches its description.

On a machine without a clone, install the repo as a plugin instead. Run these inside Claude Code:

```text
/plugin marketplace add haoyuwuuu/skills
/plugin install haoyuwuuu@skills
```

As a plugin, a skill is invoked as `/haoyuwuuu:skill-name`. Use one method per machine; with both, every skill appears twice.

### Codex

```sh
scripts/install.sh codex
```

This links each skill into `~/.agents/skills`; Codex notices new skills without a restart. Type `$skill-name ...`, or run `/skills` to pick one. Codex 0.176 and later shows the model only skill names, not descriptions. To let descriptions decide when a skill is used, set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml`.

### Gemini CLI

```sh
scripts/install.sh gemini
```

Gemini CLI reads skills from the same `~/.agents/skills` folder. In a session that is already open, run `/skills reload`. Gemini asks for your consent before it activates a skill.

`scripts/install.sh` with no arguments sets up all three. Add `--dry-run` to see what it would change, or `--uninstall` to remove its links.

## Update

How to get the latest skills depends on how they were installed.

### Linked from a clone

```sh
cd skills
git pull
scripts/install.sh                # links skills added since the last run
```

The links point into the clone, so `git pull` alone updates every skill that is already linked. If a skill was renamed or removed, clear the old links first:

```sh
scripts/install.sh --uninstall
scripts/install.sh
```

Then start a new session in Claude Code, or run `/skills reload` in an open Gemini CLI session. Codex notices the change without a restart.

### Installed as a Claude Code plugin

The plugin comes from GitHub, so it gets only what has been pushed there. Run these in a shell:

```sh
claude plugin marketplace update skills    # fetch the latest list of plugins
claude plugin update haoyuwuuu@skills      # update the installed plugin
```

The first command alone does not update the plugin. Then run `/reload-plugins` in an open session, or start a new one.

Inside Claude Code, `/plugin` → Marketplaces → `skills` → Update marketplace does both steps. Turn on auto-update in the same menu to get new versions without running anything.

## Add a skill

```sh
cp -r template skills/my-skill    # set "name: my-skill", then write the skill
```

After writing the skill, polish it with the skill-creator skill. In Claude Code:

```text
/anthropic-skills:skill-creator skills/my-skill/SKILL.md check this skill and polish it
```

Then check and link it:

```sh
python3 scripts/validate.py       # must report no errors
scripts/install.sh                # link the new folder
```

Add skills one at a time, and add each one's row to [Current skills](#current-skills) in the same commit.

The rules a skill must follow are in [AGENTS.md](AGENTS.md). Claude Code, Codex and Gemini CLI all read that file when they work in this repo, so you can also ask one of them to write the skill.

## Current skills

| Skill | Description |
|---|---|
| [`write-blog`](skills/write-blog/SKILL.md) | Turns this project's chats into a research or tech blog post, with its sources linked and listed. Usage: `/write-blog tech ./_blogs focus="the cache bug"`; the kind, `research` or `tech`, is required. |
| [`read-article`](skills/read-article/SKILL.md) | Explains a paper or blog post from a PDF, a link or a DOI, with a page or section for every claim. Usage: `/read-article ~/papers/sealing.pdf "how does rule T-Seal in Fig. 4 work?"`; the focus in quotes is optional. |
| [`review-article`](skills/review-article/SKILL.md) | Reviews my own or a public paper, thesis, post, lecture notes or slide deck, with a page or line for every point. Files after the first are references to check it against. Usage: `/review-article ~/papers/sealing/main.pdf ~/papers/sealing/appendix.pdf kind=paper for="POPL 2027"`; the reference files, `kind=` and `for=` are optional. |
