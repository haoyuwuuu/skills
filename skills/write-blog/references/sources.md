# Sources and references

Read this in Step 2 if the post cites anything, and again for the source check in Step 4.

A reader must be able to check every source. So each source is linked where the text uses it, and the papers, blog posts and tech reports are also listed at the end.

## In the text

Link a source where the body first names it. The abstract has no links, so a source named there gets its link in the body.

- **A paper:** its authors, with venue and year, e.g. `[Cytron et al.](https://doi.org/10.1145/115372.115320) (TOPLAS 1991)`.
- **Docs, an issue or a release note:** its name. Link docs to the version the post is about, where the docs have versions.
- **A file or folder on GitHub:** its name, e.g. `[its SSA builder](https://github.com/<owner>/<repo>/blob/HEAD/<path>)`.
  - Always link it at `HEAD`, never at a commit, a tag or a branch name. The link then shows the file as it is now.
  - A file is `blob/HEAD/<path>`, and a folder is `tree/HEAD/<path>`.
  - Don't add line numbers, because they move when the file changes. Name the function or section in the text instead.

Add the section, figure or page for anything quoted or taken from a specific place. Cite every link I gave you that the post relies on.

## Under References

`## References` is the last section of the post. It is one plain bulleted list, with no subheadings. It holds every paper, blog post and tech report the post cites, each once, in the order the post first cites them. If the post cites none, leave the section out.

- **A paper:** its authors with their full names, its title, venue and year, with the title linked to the DOI. A paper with no DOI links to its arXiv or publisher page. For example: `- Ron Cytron, Jeanne Ferrante, Barry K. Rosen, Mark N. Wegman and F. Kenneth Zadeck. [Efficiently computing static single assignment form and the control dependence graph](https://doi.org/10.1145/115372.115320). TOPLAS, 1991.`
- **A blog post or tech report:** its authors with their full names, its title, where it appeared (the blog, or the institution and report number) and year, with the title linked.
- **Nothing else:**
  - no code (repositories, source files, commits), and no docs, issues or release notes. Those are linked only in the text;
  - no source the text doesn't cite;
  - no link that isn't a source, such as a figure.

Every paper, blog post or tech report linked in the text has its entry here.

## Where the details come from

Copy a source's authors, title, venue, year and DOI from its own page or PDF, never from memory. A DOI that is one digit off opens another paper. Mark a detail you can't find [check]. Don't guess it.

## Checking the sources

Do this in Step 4, after the post is saved.

1. For each paper, look up its DOI:

   ```sh
   curl -sL -H 'Accept: text/x-bibliography' https://doi.org/<DOI>
   ```

   It prints the authors, year, title and venue that the DOI belongs to, or a "DOI Not Found" page. Fix the citation in the text and the References entry from what it prints.
2. Open every other link once, and see that it shows what the text says it does.
3. Mark a link you couldn't check [check].
