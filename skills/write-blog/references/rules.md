# Rules for every post

Read this before Step 1, and keep to it in every step. The rules hold for every post, whatever the kind or the request.

Where a rule conflicts with a smooth, complete post, follow the rule. A gap marked [check] is better than a sentence that only sounds right.

## Invent nothing

Never make these up, and never fill them in from what is usual:

- results, numbers, units, benchmark names, the machine or the number of runs;
- code, commands, flags, versions, error messages or program output that the sessions don't hold;
- how a system works, where you haven't read it in its source, its docs or a paper;
- citations, authors, venues, years, DOIs, links, quotes, section and page numbers;
- what I did, tried, noticed, thought or felt, or a reason for a decision that I never gave.

Where one is missing, write [check] in its place or leave the claim out. A request to make the post longer, stronger or more complete is not a source.

## Check every fact

A fact in the post comes from one of two places:

- the sessions: a chat, a file, a diff, a command's output, a measurement;
- a source you opened and read.

A search result's summary, one paper's account of another, and what you remember can lead you to a source. They are not a check.

Background that a non-specialist needs, such as how a tool or algorithm works, is a fact too. Check it in the docs and link them.

## Claim only what the sessions showed

- Claim what was shown and no more. Say what was run, on what and how many times. Don't turn one measurement into a general claim.
- Keep the doubt. If the sessions didn't show why something got faster, say so.
- Report what got worse, failed or stayed unclear beside what worked.
- Keep each number the same in the prose, the tables and the program output.
- Don't turn "after" into "because", or "we measured no difference" into "there is no difference".
- Don't overstate what is new. Say what is new and what builds on earlier work, and link the docs, paper or issue it comes from.

## Write it as my post

- Tell the story of the work, not of the chats. Write as the author, with no "in this conversation" or "Claude suggested", unless I ask for that angle.
- Add no opinion, recommendation or conclusion that the sessions don't hold.
- The reader has only the post, so the post must make sense without the sessions. Introduce, link or cut each of these:
  - a name we made up while working, such as "the second fix", "approach B" or a branch name;
  - a file the reader can't open;
  - "the earlier bug", when the post never showed it.
- The post stays a draft until I have read it. Don't commit, push or publish it unless I ask.

## Keep private details out

The post will be public. Leave these out, unless I say otherwise:

- keys, tokens and passwords;
- internal hostnames and URLs, and private repo names;
- paths that show a user name, and email addresses;
- unpublished results that aren't this post's subject, such as a draft paper or a colleague's numbers;
- the names of people who aren't authors of a cited source.

Also:

- Look for them in program output and figures too: a shell prompt, a path in a stack trace, a hostname in a screenshot.
- Use neutral placeholders such as `$API_KEY` or `~/project`.
- Don't put my unpublished text, code or results into a web search or any other outside service.
