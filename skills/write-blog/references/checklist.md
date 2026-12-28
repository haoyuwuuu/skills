# Checking the finished post

Go through this in Step 4, after the post is saved, and once more for the double check. Fix what fails, and save the file again.

In the double check, repeat the fresh reader and the DOI lookups only for the parts that changed.

## Read it as its readers

1. **As a reader who has only the post.** You know these sessions too well to notice what the post leaves out.
   - If you can start a fresh subagent, let it be that reader. Give it the post file and nothing else. Ask it to say in two sentences what the post shows. Then ask it to list every term used before it is defined, and every step it couldn't follow.
   - Fix what it lists. If its two sentences miss the point, fix the abstract or the order.
   - If you can't start a subagent, reread the post yourself from its first line. At each term and each step, ask whether the post itself has introduced it.
2. **As a programmer.** Add what a programmer with no PL background can't follow.
3. **As a PL researcher.** Fix what a PL researcher would find imprecise.

Cut whatever doesn't serve the main point.

## Shape

- The header is on line 1 and has only `title`, `date` and `tags`.
- A `"` inside the title is written `\"`, and the tags are in square brackets.
- If I gave `tags=`, the header has exactly those tags.
- The post opens with an abstract of two or three sentences, with no links or math. It has no `#` heading.
- The title and the abstract promise only what the body shows.
- The closing section, just before References, is headed `## Result` or `## Conclusion`.
- The post ends with `## References`. It lists every paper, blog post and tech report linked in the text, and nothing else: no code and no docs. A post that cites none has no References section.
- The length is within the limit. Count only the prose, as the Length default in `SKILL.md` says. If the post is over, the hand-over says why.
- Nothing from the template is left: no `<!--` comment and no `...` placeholder.

## Facts and sources

- Every fact traces to the sessions or to a source you opened. What doesn't is marked [check] or cut.
- No claim says more than the sessions showed. There is no general claim from one measurement, and no "because" where the sessions showed only "after". What got worse or stayed unclear is reported. `references/rules.md` has the full list.
- Each result has its number, its unit and what it is compared with. The number is the same as in the table or output it comes from.
- The post makes sense without the sessions. It has no name we made up while working, and no "earlier", "the fix" or file that it doesn't itself show or link.
- Every link to a file or folder on GitHub points to `HEAD`, not to a commit, a tag or a branch.
- The sources pass the check in `references/sources.md`. Each DOI belongs to the paper it is cited as, and every other link opens what the text says.

## Wording

- The whole post is in English and says "we", not "I".
- Each term keeps one name from its definition on.
- No slang, idiom or rare word is left outside quotes, source titles and code. Go through the lists in `references/wording.md`, and replace each one with a common word that means the same.
- No sentence needs a second read. Split the ones that do.

## Format

- The post is at `<folder>/<title>/<title>.md`, and every figure it embeds is a file in that same folder.
- Each paragraph, list item and table row is on one line, not wrapped.
- Math uses `$$`, never a single `$`, unless my earlier posts write it another way.
- No `|` is in inline math, prose or a table cell.
- No `<` stands before a letter outside code and math.
- Every `{{` and `{%` is inside `{% raw %}` or named in the hand-over.

## Privacy

- No secret or private detail is left in the text, the code, the program output or a figure.
