---
name: skill-name
description: What the skill does or makes, and from what input (name the file types it handles). Use when asked to "a phrase I would type" or "another phrase I would type". Do not use for a nearby task it should leave alone.
---

# Do the task, written as an instruction

One or two sentences: what this skill produces, from what input, and where the result goes (a file, the chat, a change to a repo). Then name a nearby task that the skill leaves alone, if one could be taken for it.

## Arguments
```text
/skill-name <required> [optional] [key=value ...]
```

For example: `/skill-name` followed by real values, as I would type it. Then say which arguments are required.
- `required`, first: what it is and the forms it can take. Left out: ask for it and do nothing else.
- `optional`, next: what it sets. Left out: what the skill does instead.
- `key=value`, after those: each overrides one default. Quote a value that has spaces. Give one sub-bullet per key, with an example. Leave this bullet out if no default needs a key.
- The same can come in plain words, e.g. "a request I would type".

**Required: `required`.** Name every required argument here. Check for each one before you do anything else. If any is missing, stop and ask me for it, with all the missing ones in one message. Do nothing else until I answer: don't guess it, and don't start the work.

For everything else, don't ask: make sensible choices and list them when you hand the result over.

## Rules
These hold for every result, whatever the kind or the request. Read `references/rules.md` before Step 1: it gives each rule in full. In short:
- **The rule's name.** The rule in one or two short sentences. Put the most important rule first.
- **Where facts come from.** Which sources count. Where a fact is missing, write [check] in its place or leave the claim out.
- **What never happens.** What the skill must never do, or never put in the result.

Where a rule conflicts with a smooth, complete result, follow the rule.

## Defaults
These hold unless I say otherwise, in an argument or in plain words. Give one line per aspect I may want to change.
- Aspect (`key=`): the default, and why if it isn't obvious. The brackets name the argument that changes it. Leave them out if none does.

## Kinds
Only for a skill with variants; name the section after them. Say whether I name the kind or you pick it, and what happens when I don't name one. The kind changes only what is in this table; everything else applies to every kind.

| | `first-kind` | `second-kind` |
|---|---|---|
| Use it when | What in the request or the input points to this kind | The same for the other kind |
| An aspect that differs | How this kind does it | How the other kind does it |

## Step 1: Get the input
What the input is and how to get all of it. If that takes more than a few lines (where the input is kept, the commands that read it), put it in `references/<topic>.md` and name the file here. What to do when a part is missing or can't be read: say so in the hand-over instead of guessing what it holds.

## Step 2: Make the result
Read these first:
- `assets/<name>`: a template of the result, if its form matters. It is a reference, not a form.
- `references/<topic>.md`: what the file holds, in a few words. Add "if ..." when only some results need it.

Then say what to do, in order, with the exact commands where there are any. Name the parts of the result that are fixed, in their order. The rest is shaped to fit the input. Say how to tell that the step worked and what to do when it didn't.

## Step 3: Fit it to where it goes
Only if that place has its own pitfalls. One bullet per pitfall: what goes wrong and what to do instead. The reasons and the examples go in a reference file, named here.

## Step 4: Save, check and hand over
1. **Save.** Put the result where it goes, and say how it is named. Ask before replacing a file I didn't ask the skill to change.
2. **Check.** Go through `references/checklist.md`: read the result as the person who will use it, then check each point on the list. If there is a real check (a build, tests, a validator), name its command and run it. Fix what fails, and save the result again.
3. **Double-check.** A fix can break something else. So when everything is fixed:
   - Read the saved result again from start to end, as it is and not as you remember making it.
   - Go through the checklist again.

   If this pass changes anything, make one more. Hand the result over only after a pass that finds nothing.
4. **Hand over.** Reply with these, so I can redirect. Leave out a line that has nothing to say. None of it goes in the result.
   - Where the result is.
   - What is still unchecked: each [check] item, and each input that couldn't be read.
   - What the checks found that you couldn't fix, and any check that couldn't run.
   - The choices you made, in two or three lines.
