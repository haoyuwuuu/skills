# The review's form

Read this in Step 1 for the standard, and in Step 3 before you write. It says where the standard comes from, gives the form, says what goes in each part, shows a weak point beside a good one, and says what changes between my own document and a public one.

## The standard

Take the standard from the first of these that I gave:

1. **A reference file that is the standard,** such as the call for papers, a rubric, the degree's rules or a syllabus. Hold the document to what it says, and don't look for another.
2. **`for=`,** which names a venue, a degree, a course, a talk or a blog. Hold the document to what that asks for, as the list below says.
3. **Neither:** the standard in the kind's row of the table in `SKILL.md`. Say so in the hand-over.

What each kind asks for:

- **A paper at a venue.** Look on the venue's own site for the call for papers of that year, and note:
  - the criteria it names for judging a paper;
  - the scope;
  - the page limit, the format and the anonymity rule;
  - what it says about concurrent work and supplementary material.

  Take these from the venue's pages. Never write them from memory, because they change from year to year. If you find only an earlier year's call, use it and say which year it is from. If a page won't open, use the standard in the kind's row, and tell me in the hand-over which page it was, with its link.
- **A thesis.** Use the university's or the department's rules for the degree, if I gave them or they are public. Otherwise use the usual standard. A PhD thesis makes an original contribution to its field and shows that its author can do research alone. A master's thesis shows that its author knows the field and can carry out a piece of work in it.
- **A post.** The standard is its readers. Take them from `for=`, from the post's opening, or from the blog's other posts. For a post in my own blog's folder, read two or three of my earlier posts to see who they are written for.
- **Lecture notes.** The standard is the course: its level, what the students already know, and the goals of the lecture. Take these from `for=`, from their own opening, or from a syllabus I gave.
- **Slides.** The standard is the audience and the time: who is in the room, what they already know, and how long the talk is. Take these from `for=`, from the title slide, or from a call or a syllabus I gave. For a lecture, the course is part of it, as for lecture notes. If nothing gives the time, don't guess one: the review says that the timing is unchecked.

Looking up a standard is safe for my own document. A query such as "POPL 2027 call for papers" says nothing about the document. Never put anything from the document into the same query.

## The form

```markdown
# Review: <the document's title>

## Summary

## Strengths

## Weaknesses

## Comments for the author

## Questions for the author

## Recommendation

## What to fix before publishing

## References
```

"What to fix before publishing" is only for my own document. For slides, name it "What to fix before presenting". References is left out if the review cites nothing.

If I give another form with `form=`, use its fields, with their names and their order, and put the content of the parts below where it fits. Leave out a field that is about the reviewer or meant only for a committee, such as the reviewer's expertise. There is no committee here.

## What goes in each part

### Summary

Three to five sentences: the problem or the topic, the approach, and what the document shows or teaches.

- Write it in your own words, not the abstract's or the opening's.
- Say what the document shows, as far as the body shows it. That may be less than the abstract or the title claims.
- Keep judgment out of it. The author should read it and agree that this is their document.

For my own document, the summary tells me what a reader takes away from it. If that isn't what I meant, the document has to change, not the summary.

### Strengths

Two to four bullets. Each says what the document does that is worth having, and where. Examples are a problem that matters, an idea that makes something simpler, a proof technique others can reuse, an evaluation that settles a question, and a worked example that makes a hard idea clear. "Well written" is a strength only if you say what the writing makes easy.

### Weaknesses

At most five bullets, one line each, with the place. Put the ones that decide first. Each line must make sense alone. The detail goes in the comments.

If nothing decides against the document, say so in the first line. Don't pad the part: a long list of small faults reads like a reviewer who was looking for something to say.

### Comments for the author

In this order:

1. **What I checked,** in one line. It tells me how far the review reaches, and what I still have to check myself. For a paper: "What I checked: I read §1–7 in full and Appendix A. I followed the proof of Theorem 4.2 in the cases T-App and T-Seal. I didn't read Appendix B or open the artifact." For a post: "What I checked: I read the whole post and opened four of its nine links. I read the three code snippets and ran none of them." For slides: "What I checked: I looked at all 31 pages as images. The 31 pages are 24 slides, four of them shown in two steps, then three backup slides. The PDF has no speaker's notes, so I can't say what the talk adds to the slides." Name each reference file in the line, with how far you read it and what you used it for: "I read `seal-calculus.pdf` in full, and checked the three statements that §7 makes about it."
2. **The assessment,** in one short paragraph: what the document gives its reader if everything holds, and whether the deciding points leave that standing. Name each main claim and give its verdict: it holds as written, it holds more narrowly, or the document doesn't show it. This is the reason for the recommendation.
3. **The main points,** numbered, in the order of the Weaknesses part. Each has the three parts shown under "A point, before and after".
4. **Minor comments,** as a list by line, page or heading: a wrong symbol, an undefined term, a figure that can't be read, a dead link, a typo. Give at most about ten. Put first the ones that could mislead a reader, such as a wrong symbol in a rule or a wrong flag in a command. If there are many typos, say so, and give a few.

### Questions for the author

At most five questions. Each is one whose answer could change the recommendation. Say which point it belongs to. A question that asks for new work, such as another experiment, is a requested change, not a question.

For a journal paper or a thesis, name the part "Requested changes" instead. Give a numbered list, each item marked "required" or "suggested". A required change is one without which a referee or an examiner wouldn't accept the work. Keep that list short, so it shows what the decision depends on.

### Recommendation

One value from the kind's row in `SKILL.md`, and the reason in one sentence. If the venue's call or the university's rules name another scale, use that one.

### References

The last section of the review. It is one plain list with no subheadings. It holds every paper, blog post and tech report the review cites, each once, in the order the review first cites them.

- **A paper:** its authors, title, venue and year, with the title linked to its DOI, or to the link you used. For example: `- Ron Cytron, Jeanne Ferrante, Barry K. Rosen, Mark N. Wegman and F. Kenneth Zadeck. [Efficiently computing static single assignment form and the control dependence graph](https://doi.org/10.1145/115372.115320). TOPLAS, 1991.`
- **A blog post or tech report:** its authors, title, where it appeared and year, with the title linked.
- **Nothing else:** no code and no docs. Link those where the review uses them.
- **Not the document's own citations or links,** when the review only points at them: "the comparison with [12] in §7" needs no entry.
- **A reference file** gets an entry if it is a paper, a blog post or a tech report and the review cites it. My own files, a call for papers and earlier reviews get none: name the file in the text.

In the text, link each work where the review first names it: `[Cytron et al.](https://doi.org/10.1145/115372.115320) (TOPLAS 1991)`.

## A point, before and after

A point has three parts: what is wrong and where, which claim it matters for, and what would fix it.

Instead of:

> The evaluation is weak and the baselines are not convincing. More experiments are needed.

write:

> **1. The speedup is measured against a baseline built without optimization.** Table 3 (p. 11) compares against Foo built with `-O0` (l. 842), while the new compiler is built with `-O3` (l. 836). So the 2.1× in the abstract may come from the flags and not from the technique. Building both with the same flags would settle it. If the gap stays, the claim stands.

Instead of:

> The proofs seem correct, but I did not check them carefully.

write:

> **2. I couldn't follow one case of Lemma 4.3.** I checked the cases T-App and T-Seal (p. 9) and found no gap. The case T-Unseal is "similar" (l. 611). There the key is not in Γ, so I don't see how the induction hypothesis applies. Could the proof spell this case out? [check]

And for a post, instead of:

> Some of the code examples could be clearer.

write:

> **1. The command under "Setup" fails on the version the post names.** The post says it is written for Cargo 1.70 (l. 12), and the command at l. 48 passes `--locked-offline`. I couldn't find that flag in the Cargo documentation for any version. A reader who pastes the line gets an error at the first step. Did the post mean `--locked --offline`? [check]

And for a point that rests on a reference file, instead of:

> The comparison with related work is not accurate.

write:

> **3. §7 says that the earlier calculus has no recursive types, and it has them.** The paper writes "λseal has no recursion" (p. 12, l. 903). The reference file defines recursive types in its §5 (`seal-calculus.pdf`, p. 9). So "the first sealing calculus with recursion" in contribution 2 (p. 2) doesn't hold as written. Saying what the new treatment adds to that §5 would fix it.

And for slides, instead of:

> Some slides have too much text, and the figures are hard to read.

write:

> **2. The audience can't read the plot that the main result rests on.** On p. 14 ("Faster on all eight benchmarks"), the axis labels are far smaller than the deck's body text, and the y-axis has no scale. The two compilers are drawn in two shades of one blue. So the audience can't see which bar is which, or how large the gap is. Larger labels, a scale on the y-axis and two clearly different colours would fix it.

The first version of each could be pasted into a review of any document. The second can only be about this one, and it can be answered.

## My own document

- **Check a paper against the call:** the page limit and the format. If the call asks for anonymous submissions, look for what names the authors: a name, an acknowledgment, "our earlier work [3]", a link to a personal repository. Report a breach among the main points, because a paper can be rejected for it without review.
- **Check a post or lecture notes against where they go:** the header that my blog's other posts have, the course's notation, and links that work.
- **Add `## What to fix before publishing`** before References, or `## What to fix before presenting` for slides. It is a numbered list, with the fix that matters most to a reviewer or a reader first. For each item, give the place, the point of the review it answers, and what to do. For example: add the missing case, narrow the claim in the abstract, build the baseline with the same flags, or correct the command.
- **Say which fixes need new work,** such as a proof or an experiment, and which need only new text. I plan the days before a deadline from this list.
- **Say where one fix settles two points,** so that I do it first.
- **Say what to cut,** if the document is over its limit or a fix needs room. Name the passage that the argument needs least.

## A public document

- **Judge it by its own time.** If later work or a newer software version has changed what the document claims, you may say so in a line or two, with the work or the version and its date, after you opened it. It doesn't count against the document.
- **Leave out the checks against the call** and the list of fixes, unless the document is mine.
- **For a post, lecture notes or slides, the recommendation says how far a reader can rely on it,** as the kind's row in `SKILL.md` says.
