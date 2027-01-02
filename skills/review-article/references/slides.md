# Reviewing slides

Read this in Step 1 if the document is a slide deck, before you read the deck. Keep to it in Step 2, beside `references/assess.md`. It says how to get the deck as the audience sees it, what to test on it, and which points not to make.

A deck is half of a talk. The speaker says the other half, and the PDF doesn't hold it. So test what the audience sees, and don't fault the deck for what is left to be said.

The place of a point is the page of the PDF with the slide's title, as `references/rules.md` says under "Give the place of every point".

## Get the deck as the audience sees it

- **Look at every page as an image.** The extracted text has no figures and no layout, and it doesn't show how small the text is. This makes one image per page, 1,200 pixels on its longer side whatever the size of the slide:

  ```sh
  pdftoppm -scale-to 1200 -png deck.pdf <tmp>/slide
  ```

- **List the pages.** This prints each page's number, its word count and its first line. It also marks a page that holds every line of the page before it, and more, as "adds to p. 6":

  ```sh
  pdftotext deck.pdf - | awk -v RS='\f' -F'\n' '{
    words = gsub(/[^ \t\n]+/, "&"); adds = before && words > before
    for (line in last) if (!index("\n" $0 "\n", "\n" line "\n")) adds = 0
    print "p. " NR ": " words " words" (adds ? ", adds to p. " NR - 1 : "") ", first line: " $1
    split("", last); for (i = 1; i <= NF; i++) if ($i != "") last[$i] = 1; before = words
  }'
  ```

  - The first line is usually the slide's title. On a page with a figure it can be a label from the figure. Under a theme that prints a bar above each slide, such as Beamer's Warsaw, it is the bar's first entry on every page. Take the title from the image where the two differ.
  - The count takes in the footer and the bullet marks. Use it to compare slides, not as an exact number.
  - A page with no words but the footer is all picture.
- **Find the slides that are shown in steps.** One slide shown in steps is several pages in the PDF, each adding to the page before it. In the list, each step after the first is marked "adds to". The mark is a hint, so settle each one on the images, where the pages of one slide have the same title:
  - It misses a step that replaces what the page before showed, and a step that adds to the middle of a line.
  - It is wrong on the page after one that shows only the theme's bars, such as a full-page picture.

  Read the steps as one slide, and count them as one. Look at each step all the same, because a step can show something that a later one covers.
- **Find the backup slides:** the ones after the slide that ends the talk, such as "Thank you" or "Questions?". They take none of the talk's time, and they often hold the answer to a point.
- **Read the speaker's notes,** if the PDF has them, on pages of their own or beside each slide. They are part of the document, and they say what the speaker plans to say.

## What to test

Test each claim on a slide with the parts of `references/assess.md` that fit its support. Then look at what only slides have:

- **Is each statement right?** A slide says in six words what the paper says in a paragraph, and the condition is what gets cut. Check each claim, number and definition. If the paper that the talk presents is a reference file, check each one against it, as part 3 of `references/assess.md` says. "Sound" on a slide, where the paper's theorem holds only for terminating programs, is a finding. So is a speedup without the benchmarks it was measured on.
- **Does each slide make one point?** Note the slide whose point you can't say in one sentence, and the slide that makes two.
- **Can the audience read it?** They read a slide once, while they listen. Note:
  - a slide with far more text than the deck's other slides, with both word counts;
  - text, labels or a legend much smaller than the deck's own body text;
  - a plot without axis labels, units or a scale;
  - text or a figure that is cut off at the edge of the slide, or lies over another item;
  - a table with more numbers than the slide's point needs;
  - colours that carry meaning and are hard to tell apart.

  You judge this from an image, not from the back of a room. So say what you compare it with, and give no size in points.
- **Is the order right?** Read the titles alone, in order, to see the path of the talk. Does the problem come before the solution, and an example before the general form? Is a term or a symbol that later slides rely on shown before they use it? Do the slides say what the audience should take away?
- **Does it fit the time?** Count the slides from the title slide to the one that ends the talk. A slide shown in steps counts once, and the backup slides don't count. Work out the average from the time I gave: "24 slides in 20 minutes is 50 seconds a slide". Name the slides that need the most time.
  - Don't apply a fixed rate, such as a minute a slide. A picture takes seconds, and a derivation takes minutes.
  - You can't hear the talk. So the time is a weakness only where the count makes it plain, such as 60 slides for ten minutes. Otherwise ask it as a question.
  - If I gave no time, give the count and say that the timing is unchecked. Don't guess a time.
- **For a lecture,** the checks under "Teaching material" in `references/assess.md` hold too.

## Points not to make

- **"The talk doesn't cover X".** You saw the deck, not the talk. Write "the slides don't show X", and only where the audience must see X to follow: a definition that four later slides use, or the condition under which the main number holds. Otherwise ask it as a question, or leave it out.
- **"This slide can't be understood alone".** A slide is not meant to be read without the speaker. It is a point only where later slides rely on a term or a symbol that no slide shows, or that is shown after its first use.
- **A request for the paper's detail.** A slide leaves out proofs, related work and most numbers on purpose. Ask for more on a slide only where its point can't be followed without it.
- **A rule of taste.** "Too many bullet points", "the title should be a sentence" and "use a dark background" fit any deck. Say which slide the audience can't read or follow, and why.
