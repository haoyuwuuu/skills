# The organization of the answer

Read this in Step 2, before you write. It says what goes in each part. Where a `paper` and a `post` differ, the table in `SKILL.md` says how, and this file only adds to it. "Mark it with your name" means the tag from `references/rules.md`, such as "(Claude)" if you are Claude.

A part that doesn't apply, such as theorems in a paper that has none, gets one line that says so. Don't fill it.

## Opening line

One line that names what you read, because every page number after it depends on that file. Filled in for a paper:

```markdown
Read: [Efficiently computing static single assignment form and the control dependence graph](https://doi.org/10.1145/115372.115320), Cytron et al., TOPLAS 1991, 40 pages, all read. Page numbers are PDF pages: p. 1 is printed p. 451.
```

And for a post:

```markdown
Read: [Pointer compression in V8](https://v8.dev/blog/pointer-compression), the V8 blog, published 30 March 2020, about 4,000 words, all read. Places are section headings.
```

- For a preprint, give the arXiv id and version (`arXiv:<id>v2`).
- If a part stayed unread, name it in place of "all read". That covers an appendix you left out because nothing in the answer needs it, and a part that the copy I gave doesn't hold, such as an appendix published separately.
- If I told you to skip an article, say so at the end of the line, with the name or link I gave: "Skipped, as you said: https://example.com/blog/heap-layout."
- If the article is one part of a series, say so, and name the other parts.
- Leave out the printed page when it is the same as the PDF page.
- For an uploaded PDF with no link, give its file name.

## 1. Summary

One short paragraph that says in plain words what the article does and what comes out of it.

## 2. The problem

Why the article exists, in a few lines. Show what goes wrong or is missing on a concrete case.

## 3. The idea

The key insight in a few bullets. Show it on the smallest concrete example: the article's own where possible (code, a rule, a figure). If the example is yours, mark it with your name.

## 4. How it works

The mechanism, step by step. For a paper, go by its field:

- **A PL paper:** the language or calculus, the key rules or the algorithm, what the main theorems state, and the implementation.
- **Another paper:** the same in its own terms. That is the system's design, the algorithm or model, or the study's data and method.

For each main theorem, say in words what it states and what it assumes. Then say how it is proved: in full in the paper or its appendix, mechanized (Rocq, Agda, Lean, Isabelle), or only sketched.

## 5. Contributions and results

- **The contributions,** as the article lists them. In a paper, the list is often at the end of the introduction.
- **The main results.** For each: what was measured, on what, against which baseline, the number with its unit, and the figure or table it comes from. Give the spread or the number of runs if the article does.
- **What supports each main claim.** Pair each contribution with its support: a proof, a measurement, code, a cited source, or only the author's word. A `post` has usually had no review, so this matters most there. Say plainly when a claim has no support in the article.
- **The artifact** (code, proofs, data), if there is one. Link it here, not under References.

If the abstract gives only words ("much faster"), look for the number in the body. If the article never gives one, say so.

## 6. What's new compared with earlier work

- A table of the closest earlier work against the dimensions that matter here.
- Then one line per work on the real difference.
- Say whether this follows the article's own comparison, with its place, or is your judgment. Mark any row or cell that doesn't come from the article with your name.
- If the article leaves out a close earlier work, or compares itself only in general words, you may search for that work and add it. `references/rules.md` says how, under "Search for related work, and list it".

If a post explains known work and adds nothing new, say so. That isn't a fault.

## 7. Limits

- First, what the authors say themselves.
- Then anything you noticed yourself, marked with your name: a claim with no support, a comparison that isn't fair, prose that disagrees with a figure. For each, give the place and say what it means for the claim.
- If you know that things have changed since the version or date a post holds for, say so in a line or two, marked with your name. Confirm it with one lookup, and no more, because I asked about this article, not about the topic. If you can't confirm it, add [check].

## 8. The work behind it

For each work behind the article:

- its authors, with venue and year, linked if you have a link;
- what this article takes from it, and the place where it relies on it.

Describe each from what this article says about it. To say more, open the work first, and mark what you add with your name. Don't add to it from memory.

## 9. References

The last section: one plain list, with no subheadings. It holds the papers, blog posts and tech reports the answer cites, each once. The article itself comes first, then the rest in the order the answer first cites them.

This includes every paper, post or report you found yourself. If the article doesn't cite it, put your name after its entry, so I don't look for it in the article's bibliography.

- **A paper:** its authors, title, venue and year. Link the title to its DOI, or to the link you used, if you have either.
- **A blog post or tech report:** its authors, title, where it appeared (the blog, or the institution and report number) and year. Link the title.
- **Nothing else:** no code (the artifact, repositories, source files, commits) and no docs. Link those only where the answer uses them.
