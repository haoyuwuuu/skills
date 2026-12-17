---
name: skill-name
description: What the skill does or makes, and from what input (name the file types it handles). Use when asked to "a phrase I would type" or "another phrase I would type". Do not use for a nearby task it should leave alone.
---

# Do the task, written as an instruction

One or two sentences: what this skill produces, from what input, and where the result goes (a file, the chat, a change to a repo).

## Arguments
```text
/skill-name <required> [optional]
```

For example: `/skill-name` followed by real values, as I would type it.
- `required`, first: what it is and the forms it can take. Left out: ask for it and do nothing else.
- `optional`, next: what it sets. Left out: what the skill does instead.
- The same can come in plain words, e.g. "a request I would type".

Don't ask questions first: make sensible choices and report them at the end. Ask only when a required input is missing.

## Rules
What must always hold, most important first. Give the reason where it isn't obvious.
- Where facts may come from, and how to mark anything unchecked, e.g. with [check].
- What the skill must never do, or never include in the result.

## Defaults
What holds unless I say otherwise, one line per aspect I may want to change.
- Aspect (`argument`): the default, and why if it isn't obvious. Leave out the brackets if no argument changes it.

## Kinds
Only for a skill with variants; name the section after them. The kind changes only what is in this table; everything else applies to every kind.

| | `first-kind` | `second-kind` |
|---|---|---|
| Use it when | What in the request or the input points to this kind | The same for the other kind |
| An aspect that differs | How this kind does it | How the other kind does it |

## Step 1: Get the input
What the input is and how to get all of it. What to do when a part is missing or can't be read: say so in the hand-over instead of guessing what it holds.

## Step 2: Make the result
What to do, in order, with the exact commands where there are any. Say how to tell that it worked and what to do when it didn't. If the form of the result matters, show it filled in.

## Step 3: Fit it to where it goes
Only if that place has its own pitfalls. One bullet per pitfall: what goes wrong, why, and what to do instead.

## Step 4: Check and hand over
1. Read the result as the person who will use it, and fix what would stop them. Then check each of these, and fix what fails:
   - One line per rule above that can be checked by looking at the result.
2. If there is a real check (a build, tests, a validator), name its command, run it, and fix what it reports until it passes. If it can't run, say why in the hand-over.
3. Put the result where it goes. Ask before replacing a file I didn't ask the skill to change.
4. Tell me where the result is, what is still unchecked and which choices you made.
