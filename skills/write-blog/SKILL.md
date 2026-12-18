---
name: write-blog
description: Write a research or tech blog post in Markdown (.md) for a Jekyll site from this chat or coding session (what we discussed, built, fixed or measured, and the files, figures and links shared), for programmers, grad students and PL researchers, with a title, date and tags header, facts checked against the session, and sources linked in the text, with the papers, blog posts and tech reports also listed under References, saved in a given folder or the working folder. Use when asked to write or draft a blog post, a research blog or a tech blog, blog about this, or turn this chat, session or work into a post. Do not use for social media posts, papers, READMEs or docs, or for editing a post that already exists.
---

# Write a blog post from this session

Turn this conversation, and the work done in it, into a finished post for my Jekyll blog (built on the academicpages template), saved as one Markdown file.

## Arguments
```text
/write-blog [research|tech] [folder] [key=value ...]
```

For example: `/write-blog tech ~/site/_blogs focus="the JDK 23 change" length=1200`. Every part is optional.
- `research` or `tech`, first: the kind of post. It sets the parts listed under "Research or tech" below. Left out: pick the kind that fits the material.
- `folder`, next: where to save the post, created if it doesn't exist. Left out: the current working folder. A link is never a save folder.
- `key=value`, after those: each overrides one default. Quote a value that has spaces. The keys:
  - `focus=`: the thread or angle to write about, e.g. `focus="the cache bug"`.
  - `length=`: the length limit in words, in place of the kind's limit, e.g. `length=800`.

  Any other key sets the aspect it names; say in the hand-over how you read it.
- The same can come in plain words, e.g. "write a tech blog about the cache bug and save it in ~/site/_blogs".

Don't ask questions first: make sensible choices and list them when you hand the post over.

## Rules
- Facts come only from this session or from sources you checked. Background a non-specialist needs, such as how a tool or algorithm works, counts too: check it in the docs and link them. Never invent results, numbers, quotes or citations, or what I did, noticed or felt; mark anything unchecked as [check].
- The post will be public. Leave out secrets and private details: keys, tokens, passwords, internal hostnames and URLs, paths that show a user name, email addresses, private repo names, unpublished results, and other people's names unless I say otherwise. Use neutral placeholders such as `$API_KEY` or `~/project`.
- Tell the story of the work, not of the chat: write as the author, with no "in this conversation" or "Claude suggested", unless I ask for that angle.
- Don't overstate novelty: say what is new and what builds on earlier work, and link the docs, paper or issue it comes from.

## Defaults (the key in brackets overrides it)
- Readers: always programmers, grad students and PL researchers, all reading the same post. Give each idea first as intuition on a small concrete example that a programmer with no PL background can follow, then, where it has one, in the precise form a PL researcher would check (the rule, definition or theorem statement, the exact measurement setup), and show a grad student where it comes from, with a link to the source. Use standard PL terms and notation rather than inventing your own.
- Length (`length=`): at most what the kind's row below says. Go over it when the material needs it, and say so in the hand-over; stay shorter if the thread is small, never padded. Code blocks, tables and the References section don't count toward the length.
- Language: always English, including the title, tags, headings and captions, even when this session or its sources are in another language.
- Wording: always clean and clear, so every reader can follow each sentence on the first read. No slang, idioms or chat shorthand ("footgun", "under the hood", "TL;DR"), and no rare or literary words. Standard technical terms stay, because readers search for them; define each at first use.
- Voice: always "we", the author and the reader working through it together ("which is where we started"); direct, with no hype and no intro that delays the point.

## Research or tech
The kind changes only these parts of the post; everything else in this skill applies to both.

| | `research` | `tech` |
|---|---|---|
| Subject | An idea, algorithm, paper or measured result: how it works and how good it is | How a system, tool or codebase does something, or a workflow or setup I use |
| Pick it when the material is mostly | Papers, formal rules or proofs, benchmarks against a baseline | Source code, docs, configs, commands, debugging, tooling |
| Depth | The precise form a PL researcher would check: the rule, definition or theorem statement, the measurement setup and baseline | The mechanism in practice: the data structure, code path, commands and config, with the version they apply to (e.g. JDK 23) |
| Sources | Papers, cited by authors, venue and year, linked to the DOI | Docs, source files, issues and release notes, linked to the version or commit where possible |
| Earlier work | What is new, and what builds on which earlier work | What changed between versions, and what is specific to this setup |
| Abstract opens with | The usual method or belief, or an open problem | A question the system answers, or a situation the reader knows |
| Closing section | How good the result is: what is guaranteed, the limits, what is open | What to remember or do, and where it breaks down |
| Length | At most 4,000 words, more if needed | At most 2,000 words, more if needed |

## Step 1: Gather the material
- The material is everything in this session: the chat, the code, diffs, commands and their output, errors and measurements, and the files, figures and links I provide. Go through it for what I wanted, what was built or changed, what failed and what worked, and the sources used. In Claude Code, the project's files and git history count too.
- Read every file I attach or name, look at every figure, and open every link. Cite each link you use inline, where the post relies on it. Take a number from a figure only where the figure labels it; otherwise mark it [check]. If a file or link won't open, don't guess what it says: name it in the hand-over and mark the claims that rest on it [check].
- If part of the session was summarized and an exact error, number or snippet matters, get it again from the file, `git diff` or `git log -p` instead of rewriting it from memory. If you can't, mark it [check].
- If my earlier posts are in the save folder or its subfolders, read one or two like the one you're writing before you start, to match their shape and reuse their tags.
- Pick one thread with a clear point, unless `focus=` names one: a problem and its result, how something works, or a practice worth sharing. Tell it in the order a reader needs, not the order the chat went; keep a dead end only if it teaches something.

## Step 2: Write the post
The file starts with this header on line 1, in exactly this form, with these three keys and no others:

```markdown
---
title: "Where sound gradual typing spends its time"
date: 2026-02-22
tags: [gradual typing, types, performance]
---
```

- `title`: the post's title in double quotes. Apostrophes and colons are fine inside them. Write a `"` in the title as `\"` and a `\` as `\\`; a bare `"` breaks the header and the post loses its title.
- `date`: today's date as YYYY-MM-DD, unquoted. In Claude Code, `date +%F` prints it. My site shows it in its own format, so keep this form here. My blog list orders posts by this date, so the date goes here and never in the filename.
- `tags`: two to five short lowercase topic tags, always in square brackets, even for one tag; without them Jekyll splits `gradual typing` into two tags. Use only letters, digits, spaces and hyphens. A tag that YAML would read as something else (`yes`, `no`, `true`, `null`, a bare number) goes in double quotes. Reuse the tags of my earlier posts (Step 1) rather than adding near-duplicates.

Then the post, shaped like my existing ones, in this order, with the parts the kind changes taken from the table above. Not every post solves a problem; this shape fits both kinds.
1. **Abstract:** one plain paragraph of two or three sentences right after the header: no heading, no italics around it, no links or math. First set up what the post is about, as the kind's row says; then say what the post shows, explains or describes. My blog list shows this paragraph as the post's excerpt, so it must stand alone. The theme already shows the title as the page heading, so don't repeat it as a `#` heading.
2. **Opening section:** the first `##` section starts from something concrete the reader can try or picture. In a research post that is the problem on a small example ("Why the textbook method is awkward"); in a tech post, the naive way to do it ("The naive answer") or the setup itself ("The format"). Name the earlier work, docs or tool it starts from.
3. **Body:** one idea per `##` section, built up step by step, with `###` for the parts of a long section. Headings are short, in sentence case, and name their content ("Sealing blocks", "Why wrappers hurt"). Prefer a small code snippet, rule or diagram to abstract prose. Define each term at first use and put it in bold where it is defined (**sealing**); use italics for emphasis. Where the session ran code, include a worked example with its real output, introduced by what produced it ("Running the code above on this program prints:").
4. **Closing section:** the last section before References, headed `## Result` or `## Conclusion` and nothing else. Use "Result" when the post ends on an outcome the work reached (a measurement, a proof, a fix that works), and "Conclusion" when it ends on what to take away. It holds what the kind's row says, plus anything the session didn't settle or test.
5. **References:** the last section, `## References`, lists every paper, blog post and tech report the post cites, once each, in the order the post first cites them, as a bulleted list. If the post cites none, leave the section out.
   - A paper: its authors, title, venue and year, with the title linked to the DOI, e.g. `- Ron Cytron, Jeanne Ferrante, Barry K. Rosen, Mark N. Wegman and F. Kenneth Zadeck. [Efficiently computing static single assignment form and the control dependence graph](https://doi.org/10.1145/115372.115320). TOPLAS, 1991.`
   - A blog post or tech report: its authors, title, where it appeared (the blog, or the institution and report number) and year, with the title linked.
   - Nothing else: never code (repositories, source files, commits), and no docs, issues or release notes; those stay as inline links. No source the text doesn't cite, and no link that isn't a source, such as a figure.

- **Citations go inline and in References.** Link a source where it is first named: a paper as its authors with venue and year, e.g. `[Cytron et al.](https://doi.org/10.1145/115372.115320) (TOPLAS 1991)`; docs, a source file or an issue by its name, e.g. `[its SSA builder](https://github.com/...)`. Add the page for anything quoted or taken from a specific page. Every paper, blog post or tech report linked in the text also gets its entry under References; code, docs and issues are linked only inline.
- **Line breaks:** don't wrap prose. Write each paragraph on one line, however long, with a blank line between paragraphs; the same for each list item and table row. Do this even if my earlier posts are wrapped. Code blocks keep their own lines.

## Step 3: Make it build on Jekyll
- Code goes in fenced blocks tagged with its language (`python`, `c`, `typescript`); program output and pseudo-IR that no language fits go in an untagged block. Take it from the session and cut it to the lines that matter. Cutting lines and renaming are fine; after any other change, run it again or mark it [check].
- Math goes in `$$...$$`, inline or on lines of its own: kramdown passes it to MathJax untouched. My site's MathJax also reads `$...$` as math, but kramdown gets to it first and turns `*` into italics and drops backslashes, so never use single `$` for math. For the same reason, a bare `$` in prose starts a formula that runs to the next `$`: write amounts in words ("5 dollars") and shell variables in inline code (`$HOME`).
- Jekyll runs Liquid over the file before Markdown, so `{{ ... }}` and `{% ... %}` anywhere, even in code or math, are deleted or fail the build (GitHub Actions `${{ }}`, Jinja, Go and Vue templates). Put `{% raw %}` on the line before such a block and `{% endraw %}` on the line after. Wrap inline code with the tags outside the backticks: {% raw %}`${{ github.sha }}`{% endraw %}.
- My site renders neither Mermaid nor Plotly, so a `mermaid` or `plotly` block shows up as raw code. Draw a small diagram as text in an untagged code block, and give numbers the session measured as a Markdown table; a chart goes in as a figure (below), plotted from those numbers.
- To show a figure I provided or the session produced, copy it into the post's own folder (Step 4) under a short name in lowercase letters, digits and hyphens, e.g. `cache-misses.png`, and embed it by that name alone, with no folder in front: `![what the figure shows](<figure name>)`.

## Step 4: Save and hand over
1. Each post gets its own folder: save it as `<folder>/<title>/<title>.md`, where `<folder>` is the `folder` argument (or else the current working folder) and `<title>` is exactly the title as it reads. Its figures go in the same `<title>/` folder. In both names, leave out only characters some systems can't put in a filename: `/ \ : * ? " < > |`. Create the folders that don't exist. If the post file is already there, ask before replacing it. In the Claude app, give me the post and its figures as files.
2. Reread it once as a programmer and once as a PL researcher: add what the first can't follow, fix what the second would find imprecise, and cut whatever doesn't serve the main point. Then check each of these, and fix what fails:
   - The header is on line 1 with only `title`, `date` and `tags`; any `"` inside the title is written `\"`; the tags are in square brackets.
   - The post opens with a two- or three-sentence abstract and has no `#` heading.
   - The closing section, just before References, is headed `## Result` or `## Conclusion`.
   - The post ends with `## References`, which lists every paper, blog post and tech report linked in the text and nothing else, no code; or it has no References because it cites none.
   - Each paragraph and list item is on one line, not wrapped.
   - The whole post is in English and says "we", not "I".
   - No slang, idiom or obscure word is left outside quotes and code; replace each with a common word that means the same. Split any sentence that needs a second read.
   - The post is at `<folder>/<title>/<title>.md`, and every figure it embeds is a file in that same folder.
   - Every `{{` and `{%` is inside `{% raw %}`; math uses `$$`, never a single `$`.
   - No secret or private detail is left.
3. If the post's folder is inside a Jekyll site (a parent folder holds `_config.yml` and a `Gemfile`), build the site from there into a temporary folder: `bundle exec jekyll build --disable-disk-cache -d <temporary folder>`. Fix any error or warning that names the post, build again until it is clean, then delete the temporary folder. If the build can't run, say why in the hand-over.
4. Reply with the following, so I can redirect. None of it goes in the file.
   - Where the post's folder is, and the files in it.
   - Each [check] item, and what you left out for privacy.
   - Two or three lines on the kind, audience, angle and length you assumed; if I didn't name the kind, why you picked it.
   - Other threads of the session that could make a post.
