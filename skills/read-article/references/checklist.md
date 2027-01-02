# Checking the answer

Go through this in Step 4, before you send the answer, and once more for the double check. Fix what fails.

## Read it as me

I have the article open beside the answer. Read the answer from its first line, and fix each of these:

- a claim I couldn't find at the place you give;
- a term used before it is explained;
- a step of the mechanism that doesn't follow from the one before.

Then ask whether the answer says, in words I could repeat, what the problem is, what the idea is and what is new. If not, fix the summary first.

## Look up what you took from the article

- **Each quote and main number** is at the place you cite. For page 8 of a PDF:

  ```sh
  pdftotext -f 8 -l 8 paper.pdf - | tr -s '[:space:]' ' ' | grep -oF "BLEU score of 28.4"
  ```

  This joins the lines of the page first, so a quote that runs over a line break still matches. If nothing matches, look at the page itself before you change the answer. If you can't run a command, reread the cited pages instead.
- **Each rule and formula** matches the page image or the LaTeX source, symbol by symbol.
- **Each DOI** belongs to the work it is given for:

  ```sh
  curl -sL -H 'Accept: text/x-bibliography' https://doi.org/<DOI>
  ```

  This prints the authors, year, title and venue. A "DOI Not Found" page means that the DOI doesn't exist.
- **Every other link** was given by me, printed in the article or opened by you.

## Rules

- What you say about the article comes from the copy I gave, not from another one you found.
- Every article I gave passed the check in Step 1 before you started: it opened, it was the article I named, and it was complete. If one didn't, you asked me, and I uploaded a copy, told you to skip it or told you to use it as it is. Nothing in the answer comes from a skipped article.
- For each related work you looked up, you opened it, or say that you read only its abstract. What you took from it is marked with your name.
- If you loaded another skill, the answer still has the parts and marks of this one, and my file wasn't sent anywhere.
- Every claim, quote, rule, figure and number from the article has its page or heading.
- Everything you added yourself is marked with your own name, not another model's. Everything you couldn't confirm is marked [check].
- No claim is stronger than the article makes it.
- Each main claim says what supports it, or that nothing in the article does.

## Shape

- The opening line names and links what you read, with its length, any part left unread and any article I told you to skip.
- If I gave a focus, its answer comes first.
- The parts are in order. If I asked for only some, the opening line and References are still there. A part that doesn't apply has one line that says so.
- Every paper, blog post and tech report the answer cites is linked where it is first named, if it has a link. Each is in References once, with no code and no docs there.

## Format

- Rules and formulas are in Unicode inside a code block. There is no LaTeX.
- The names of rules, judgments and variables are the article's own.
