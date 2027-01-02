---
name: write-blog
description: Write a research or tech blog post in Markdown (.md) from this project's sessions, which are this chat and the earlier chats in the working folder (what we discussed, built, fixed, measured or read, and the files, papers, figures and links shared), for programmers, grad students and PL researchers, with a title, date and tags header, saved in a given folder or the working folder. It invents nothing, so every fact comes from the sessions or from a source that was opened and read, each source is linked in the text, and the papers, blog posts and tech reports are also listed under References. Use only when asked to write or draft a blog post, a blog article, a research blog or a tech blog, to blog about this, or to turn this chat, session, work or a paper we read into a post. Do not use for any other writing, such as papers, reports, READMEs, docs or social media posts, for explaining a paper in the chat, or for editing a post that already exists.
---

# Write a blog post from this project's sessions

Turn the work of this project's sessions into a finished post for my blog, saved as one Markdown file in a folder of its own, beside the figures it shows. The sessions are this chat and the earlier chats in the working folder. This skill writes blog posts and nothing else: don't use it for another kind of writing (a paper, a report, a README, a social media post) or to edit a post that already exists. The post must be clear without inventing evidence or hiding doubt.

## Arguments
```text
/write-blog <research|tech> [folder] [key=value ...]
```

For example: `/write-blog tech ~/site/_blogs focus="the JDK 23 change" tags="jvm, jit" length=1200`. The kind is required; the rest is optional.
- `research` or `tech`, first: the kind of post. It sets the parts listed under "Research or tech" below. Left out: ask me which kind I want and do nothing else. Never pick it yourself.
- `folder`, next: where to save the post, created if it doesn't exist. Left out: the current working folder. A link is never a save folder.
- `key=value`, after those: each overrides one default. Quote a value that has spaces. The keys:
  - `focus=`: the thread or angle to write about, e.g. `focus="the cache bug"`.
  - `tags=`: the post's tags, separated by commas, e.g. `tags="gradual typing, performance"`. Left out: you choose them.
  - `length=`: the length limit in words, in place of the kind's limit, e.g. `length=800`.

  Any other key sets the aspect it names; say in the hand-over how you read it.
- The same can come in plain words, e.g. "write a tech blog about the cache bug and save it in ~/site/_blogs".

**Required: the kind.** Check for it before you do anything else. If it is missing, stop and ask me for it. Do nothing else until I answer: don't pick it yourself, and don't start the work.

Ask in the same way for what the post is about, if there is nothing to write from: the sessions hold no work, files or links, and the request names no topic. If both are missing, ask for both in one message.

For everything else, don't ask: make sensible choices and list them when you hand the post over.

## Rules
These hold for every post, whatever the kind or the request. Read `references/rules.md` before Step 1: it gives each rule in full. In short:
- **Invent nothing.** Never make up a result, a number, code, program output, a citation, how a system works, or what I did or thought. Where one is missing, write [check] in its place or leave the claim out.
- **Check every fact.** A fact comes from the sessions, or from a source you opened and read. A search summary or your memory is not a check.
- **Claim only what the sessions showed.** Keep the doubt, and report what failed beside what worked.
- **Write it as my post.** Tell the story of the work, not of the chats. The post must make sense without the sessions. It stays a draft until I have read it.
- **Keep private details out.** The post will be public. No secret or private detail goes into its text, code, program output or figures.

Where a rule conflicts with a smooth, complete post, follow the rule. A gap marked [check] is better than a sentence that only sounds right.

## Defaults (the key in brackets overrides it)
These hold unless I say otherwise, in a key or in plain words. "Always" means whatever the sessions and my earlier posts look like.
- Readers: always programmers, grad students and PL researchers, all reading the same post. Give each idea first as intuition, on a small concrete example that a programmer with no PL background can follow. Then, where the idea has one, give the precise form a PL researcher would check (the rule, definition or theorem statement, the exact measurement setup). Show a grad student where the idea comes from, with a link to the source. Use standard PL terms and notation rather than inventing your own.
- Length (`length=`): at most what the kind's row below says. Go over it when the material needs it, and say so in the hand-over. Stay under it when the thread is small: never pad a post to reach the limit. Only the prose counts toward the length. The header, code blocks, tables, formulas on lines of their own, figures and the References section don't.
- Tags (`tags=`): two to five that you choose from the post itself, each naming a topic the post is about. If I give tags, use exactly those.
- Language: always English, including the title, tags, headings and captions, even when the sessions or their sources are in another language.
- Wording: always clean and clear, so every reader can follow each sentence on the first read. No slang, idioms or chat shorthand ("footgun", "under the hood", "TL;DR"), and no rare or literary words. `references/wording.md` shows the kinds to replace. Standard technical terms stay, because readers search for them. Define each at first use.
- Voice: always "we", the author and the reader working through it together ("which is where we started"). Be direct: no hype, and no intro that delays the point.

## Research or tech
I name the kind; you never pick it. The kind changes only these parts of the post; everything else in this skill applies to both.

| | `research` | `tech` |
|---|---|---|
| Subject | An idea, algorithm, paper or measurement: how it works, and its result | How a system, tool or codebase does something, or a workflow or setup I use |
| Depth | The precise form a PL researcher would check: the rule, definition or theorem statement, the measurement setup and baseline | The mechanism in practice: the data structure, code path, commands and config, with the version they apply to (e.g. JDK 23) |
| Sources | Papers, cited by authors, venue and year, linked to the DOI | Docs, source files, issues and release notes. A file on GitHub is linked at `HEAD` |
| Earlier work | What is new, and what builds on which earlier work | What changed between versions, and what is specific to this setup |
| Abstract opens with | The usual method or belief, or an open problem | A question the system answers, or a situation the reader knows |
| Closing section | The result: what is guaranteed, the limits, what is open | What to remember or do, and where it breaks down |
| Length | At most 4,000 words, more if needed | At most 2,500 words, more if needed |

## Step 1: Gather the material
- **Use every session of this project.** The material is this chat and the earlier chats in the working folder, with everything in them: what was said, the code, diffs, commands and their output, errors and measurements, and the files, figures and links I provide. In Claude Code, the project's files and git history count too.
- **Find the earlier sessions.** `references/sessions.md` says where they are kept, how to list, search and read them, and what to take from them. If you can't read them, say so in the hand-over and write from this chat alone.
- **Pick one thread.** Unless `focus=` names it, choose one with a clear point: a problem and its result, how something works, or a practice worth sharing. A thread may run through several sessions. Tell it in the order a reader needs, not the order the chats went. Keep an attempt that failed only if it teaches something.
- **Read all of the thread.** Go through this chat, and the parts of the earlier sessions that are about the thread, for what I wanted, what was built or changed, what failed, what worked, and the sources used. Read every file I attach or name, look at every figure, and open every link. Take a number from a figure only where the figure labels it. Otherwise mark it [check]. If a file or link won't open, don't guess what it says. Name it in the hand-over, and mark the claims that rest on it [check].
- **Get exact text again.** Part of this chat may have been summarized. If an exact error, number or snippet matters, get it from the stored session, the file, `git diff` or `git log -p`. Don't rewrite it from memory. If you can't get it, mark it [check].
- **Look at my earlier posts.** If the save folder or its subfolders hold earlier posts, read one or two like the one you're writing. Take two things from them: how I arrange the body, and how the site wants math, code and diagrams written (Step 3). In everything else, follow this skill, even where an earlier post does it another way (wrapped lines, "I", another closing heading). The post may be older than these rules.
- **State the point.** Before you write, state the post's point in one sentence. Name what in the sessions backs it: the code, the output, the measurement or the source. If you can't, the thread is too wide or the sessions don't support it, so narrow it. That sentence, reworded for the reader, closes the abstract.

## Step 2: Write the post
Read these first:
- `assets/research-post.md` or `assets/tech-post.md`: the template for the kind, the outline of a whole post. The comment under each heading says what could go there. It is only a reference: it shows one usual arrangement, and you don't have to follow it.
- `references/wording.md`: the sentence rules, each with an example, and the words to replace.
- `references/format.md`: how to write the header, line breaks, code, math and figures so that the post doesn't break on the site.
- `references/sources.md`, if the post cites anything: how to link a source in the text, and what goes under References.

Then write the post. Shape it to fit the thread, not the template:
- Arrange, name, add and drop sections as the thread needs. Not every post solves a problem.
- Leave out a part the thread has nothing for, such as a formula or a measurement. Don't fill it.
- If you start from the template's text, leave none of its `<!-- ... -->` comments or `...` placeholders in the post.

Only these parts are fixed, in this order:
1. **Header:** three keys and no others: `title`, `date` and `tags`. It starts on line 1. `references/format.md` says how to write each key.
2. **Abstract:** one plain paragraph of two or three sentences, right after the header.
   - It has no heading, no italics around it, and no links or math.
   - It first sets up what the post is about, as the kind's row says. Then it says what the post shows, explains or describes.
   - It must stand alone, because my blog list shows it as the post's excerpt.
   - Don't put the title above it as a `#` heading. The theme already shows the title as the page heading.
3. **Opening section:** the first `##` section. It starts from something concrete that the reader can try or picture. It names the earlier work, docs or tool that the post starts from.
4. **Body:** one idea per `##` section, each building on the one before. Use `###` for the parts of a long section.
   - Headings are short, in sentence case, and name their content ("Sealing blocks", "Why wrappers hurt").
   - Prefer a small code snippet, rule or diagram to abstract prose.
   - Define each term at first use, and put it in bold there (**sealing**). Use italics for emphasis.
   - Where the sessions ran code, include a worked example with its real output. Introduce the output by what produced it ("Running the code above on this program prints:").
   - Where the sessions measured something, say before the table or figure what was measured and which direction is better. Give the machine and the number of runs if the sessions recorded them.
5. **Closing section:** the last section before References.
   - Its heading is `## Result` or `## Conclusion`, and nothing else. Use "Result" when the post ends on an outcome the work reached: a measurement, a proof, a fix that works. Use "Conclusion" when it ends on what to take away.
   - It holds what the kind's row says, and anything the sessions didn't settle or test.
   - It is a few lines or bullets. It states each point once and doesn't repeat the body.
6. **References:** the last section, `## References`.
   - Link each source where the body first names it. The abstract has no links.
   - List every paper, blog post and tech report the post cites: one plain list, each source once.
   - Code, docs and issues are linked only in the text.
   - If the post cites none, leave the section out.

Write each sentence so that it is clear on the first read. `references/wording.md` has the six rules for that.

When the body is written, read the abstract again. It may promise only what the body delivers, and every number in it must also be in the body.

## Step 3: Fit it to the blog
You don't build the site to check the post. Instead, go through the whole post against `references/format.md`: its rules keep the post from breaking on the site. In short:
- Each paragraph, list item and table row is on one line, not wrapped.
- Code is in a fenced block tagged with its language. It comes from the sessions. Cutting lines, renaming and replacing a private detail with a placeholder are fine. After any other change, run it again or mark it [check].
- Math is in `$$...$$`, never in a single `$`.
- No `|` is in prose, inline math or a table cell.
- No `<` stands before a letter outside code and math.
- A `{{ ... }}` or `{% ... %}` anywhere, even inside code, is wrapped as the file says or named in the hand-over.
- Each figure is embedded by its file name alone, with no folder in front. Step 4 puts the file in the post's own folder.

Where my earlier posts do one of these another way, such as other math delimiters or a Mermaid block, do it their way: the site is set up for that. Three things stay as the file says, whatever the earlier posts do: the header, the line breaks and the figures.

## Step 4: Save, check and hand over
1. **Save.** Each post gets its own folder.
   - Save the post as `<folder>/<title>/<title>.md`. `<folder>` is the `folder` argument, or else the current working folder. `<title>` is the title exactly as it reads.
   - Put its figures in the same `<title>/` folder.
   - In both names, leave out only the characters that some systems can't put in a filename: `/ \ : * ? " < > |`.
   - Create the folders that don't exist. If the post file is already there, ask before replacing it.
   - In the Claude app, give me the post and its figures as files.
2. **Check.** Go through `references/checklist.md`: read the post as its readers would, then check each point on the list. Check the sources as `references/sources.md` says: look up each paper's DOI, and open every other link. Fix what fails, and save the file again.
3. **Double-check.** A fix can break something else: a cut sentence may have held a definition, or a number may have changed in the text but not in the table. So when everything is fixed:
   - Read the saved file again from its first line to its last, as it is on disk and not as you remember writing it.
   - Go through the checklist again.
   - Compare each number, name, quote and line of code or output with the place it comes from, in the sessions or in the source.

   If this pass changes anything, make one more. Hand the post over only after a pass that finds nothing.
4. **Hand over.** Reply with these, so I can redirect. Leave out a line that has nothing to say. None of it goes in the file.
   - Where the post's folder is, and the files in it.
   - Each [check] item, each file or link that wouldn't open, and what you left out for privacy.
   - What the checks found that you couldn't fix, such as a link that didn't open or a template tag left as it is.
   - What the double check changed.
   - The audience, angle, length and tags you chose, in two or three lines, and how you read any key this skill doesn't name.
   - The earlier sessions you used, or that you couldn't read them.
   - Other threads of the sessions that could make a post.
