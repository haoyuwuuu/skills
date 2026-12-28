# AGENTS.md

This repo holds personal Agent Skills used from Claude (Claude Code, the Claude app, the API), Codex and Gemini CLI. Each skill is one folder in `skills/`. The rules below come from Anthropic's [guide to building skills](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf) and the [Agent Skills spec](https://agentskills.io/specification); `scripts/validate.py` enforces the ones a script can check.

## Layout

| Path | Purpose |
|---|---|
| `skills/<name>/SKILL.md` | One skill per folder. Optional subfolders: `references/` (docs read on demand), `scripts/` (code the skill runs), `assets/` (templates and files used in output). |
| `template/` | Starting point for a new skill: a `SKILL.md` with the sections below, and `references/` with a file for the full rules and one for the last check. |
| `scripts/validate.py` | Checks every skill and the marketplace file. CI runs it on every push. |
| `scripts/install.sh` | Links skills into `~/.claude/skills` (Claude Code) and `~/.agents/skills` (Codex, Gemini CLI). |
| `.claude-plugin/marketplace.json` | Makes the repo a Claude Code plugin marketplace. Its one plugin, `haoyuwuuu`, is everything in `skills/`. |

## Rules for every skill

- The folder name and the `name` field are the same kebab-case string: lowercase letters, digits and single hyphens, at most 64 characters, without "claude" or "anthropic".
- The file is named exactly `SKILL.md`. Don't put a `README.md` in a skill folder.
- Frontmatter keys: only `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`. The Claude app and API reject any other key, so Claude Code–only keys such as `argument-hint` don't belong here.
- Keep each value on one line. Wrap it in double quotes if it contains `: ` or ` #` or starts with a YAML symbol. The Claude app, Codex and Gemini parse YAML strictly and drop a skill whose frontmatter fails.
- `description` is all Claude sees when deciding whether to load the skill. Say what the skill does, then when to use it ("Use when ..."), in words a user would actually type, and name the file types it handles. If it loads when it shouldn't, add "Do not use for ...". At most 1,024 characters, and no `<` or `>`.
- Keep `SKILL.md` lean, even when it is far under the limit of 500 lines (the guide's hard ceiling is 5,000 words). It holds the purpose, the arguments, a short form of each rule, the defaults, the kinds table and short steps. The detail goes in `references/`, one topic per file. Name a file by its path from the skill folder (`references/rules.md`) in the step that needs it, and open each file by saying when to read it. Leave out a file that would only repeat `SKILL.md`.
- Write specific steps and checks ("run X; if it fails, do Y") with the critical rules first. Vague guidance such as "validate properly" gets skipped.
- A skill that writes a piece for readers from outside sources (papers, docs, web pages), such as a blog post or a report, must link each source where the piece uses it, and list the papers, blog posts and tech reports it cites at the end under a References heading, so a reader can check every one. References holds only those, never code (repositories, source files, commits) or docs, which stay as inline links; it is one plain list, each source once, without subheadings.
- A skill that limits a piece's length in words sets the limit itself and must say that code blocks, tables and the References section don't count toward it. The limit is not a target: a piece may go over it when the material needs it, and is never padded to reach it.
- Claude may load several skills at once, so don't assume this one is the only one.

## Sections of a SKILL.md

Every skill has the same sections in the same order, whether it writes a file, answers in the chat or changes a repo. Start from `template/SKILL.md`, and leave out a section that has nothing to say. The task decides what goes inside each one: take the order from an existing skill, not its arguments, kinds or steps.

1. **Title and purpose:** what the skill does, as an instruction, then what it produces, from what input, and where the result goes.
2. **Arguments:** how to call it. Show the form in a `text` block and one full example, then say for each argument what it sets and what happens when it is left out. Add only the arguments the task needs. The skill doesn't ask questions first: it makes sensible choices, reports them at the end, and asks only when a required input is missing.
3. **Rules:** what must always hold, most important first: where facts may come from, what the skill must never do or include, and how it marks anything unchecked (e.g. `[check]`). `SKILL.md` gives each rule in a line or two, and `references/rules.md` gives it in full.
4. **Defaults:** what holds unless I say otherwise, one line per aspect I may want to change, with the argument that changes it if there is one.
5. **Kinds:** only for a skill with variants. A table of what differs, with a column per kind, and how to pick a kind when I don't name one. Everything outside the table applies to every kind.
6. **Steps:** the work in order, one `## Step N: ...` section each, named for what it does. Most tasks come down to getting all of the input, making the result, and fitting it to the place it goes; split, merge or drop these as the task needs. Say how to tell that a step worked and what to do when it didn't. A step that needs a reference file names it first. Where the form of the result matters, show it filled in, or keep a template of it in `assets/` as a reference, not a form.
7. **Last step, save, check and hand over:** put the result where it goes, and ask before replacing a file I didn't ask the skill to change. Check it against `references/checklist.md`: read it as the person who will use it, check each rule, and run the real check (a build, tests, a validator) if there is one. Fix what fails, then check once more, because a fix can break something else. Say so if a check couldn't run. Then tell me where the result is, what is still unchecked and which choices the skill made.

Write a skill in my voice: "I" and "my" are me, the user, and "you" is the model. Give the reason for a rule where it isn't obvious, so the model can also apply it to a case the rule doesn't name, and give an example wherever a reader could go wrong.

## Adding or changing a skill

1. Copy `template/` to `skills/<name>/` (or draft the skill with the skill-creator skill), then fill it in: `SKILL.md` and the files in `references/`. Add a reference file per topic that needs one, and delete one the skill doesn't need.
2. After writing the skill, polish it with the skill-creator skill: in Claude Code, run `/anthropic-skills:skill-creator skills/<name>/SKILL.md check this skill and polish it`, and apply the fixes you agree with.
3. Run `python3 scripts/validate.py`. It must report no errors.
4. Check triggering with requests that should load the skill (obvious and paraphrased) and unrelated ones that shouldn't.
5. Update `README.md` in the same change. Skills are added one at a time, so adding a skill adds exactly one row, for that skill, to the "Current skills" table at the end: a link to its `SKILL.md`, what it does, and how to call it. Don't add rows for other skills that aren't committed yet. When a change alters what a skill does or how it is called, update its row; when a skill is renamed or removed, rename or remove its row.
6. After adding or renaming a skill, run `scripts/install.sh` again, because the links are per skill. The plugin picks up new folders in `skills/` by itself.

Leave `version` out of `marketplace.json`. Without it, every commit counts as a new plugin version, so updates need no manual bump.
