# The post's format

Read this before you write the post (Step 2), and go through the finished post against it in Step 3. You don't build the site to check the post, so these rules are what keep it from breaking there. They are safe with the common Markdown site builders.

Where my earlier posts do one of these things another way, such as other math delimiters or a Mermaid block, do it their way: the site is set up for that. Three things stay as this file says, whatever the earlier posts do: the header, the line breaks and the figures.

## Header

The file starts with this header on line 1, in exactly this form, with these three keys and no others:

```markdown
---
title: "Where sound gradual typing spends its time"
date: 2026-02-22
tags: [gradual typing, types, performance]
---
```

`title` is the post's title, in double quotes.

- It says plainly what the post is about, in sentence case and in words a reader would search for. No pun or teaser.
- Keep it short, because it also names the post's folder and file.
- Apostrophes and colons are fine inside the quotes. Write a `"` as `\"` and a `\` as `\\`. A bare `"` breaks the header, and the post loses its title.

`date` is today's date as YYYY-MM-DD, unquoted. In Claude Code, `date +%F` prints it.

- Keep this form. My site shows the date in its own format.
- The date goes here and never in the filename, because my blog list orders posts by it.

`tags` is the list of the post's topic tags, in square brackets.

- If I gave `tags=`, use exactly those tags, in my order and spelling.
- Otherwise choose two to five yourself. Take them from the post: each tag names a topic the post is about. Keep them short and lowercase, with only letters, digits, spaces and hyphens.
- Use the brackets even for one tag. Without them a site builder may split `gradual typing` into two tags.
- Put a tag in double quotes if YAML would read it as something else (`yes`, `no`, `true`, `null`, a bare number), or if it holds any other character.

## Line breaks

Don't wrap prose. Write each paragraph on one line, however long, with a blank line between paragraphs. Do the same for each list item and table row. Do this even if my earlier posts are wrapped. Code blocks keep their own lines.

## Code

- Code goes in a fenced block tagged with its language (`python`, `c`, `typescript`).
- Program output goes in an untagged block. So does pseudo-IR that no language fits.
- Take the code from the sessions, and cut it to the lines that matter. Cutting lines, renaming and replacing a private detail with a placeholder are fine. After any other change, run it again or mark it [check].

## Math

- Math goes in `$$...$$`, inline or on lines of its own.
- Never use a single `$` for math. Some Markdown renderers change the text inside `$...$` before the math renderer sees it: they turn `*` into italics and drop backslashes.
- A bare `$` in prose can start a formula that runs to the next `$`. Write amounts in words ("5 dollars") and shell variables in inline code (`$HOME`).
- A formula on lines of its own needs a blank line before and after it, or it may be set inline.

## Characters that break Markdown

Some renderers read a paragraph that holds a `|` as a table row, even when the `|` is inside inline math. For example, `$$e ::= x | y$$` in a sentence can turn the sentence into a table.

- In inline math, write `\mid`, `\vert` or `\lvert x \rvert`.
- In prose, put the `|` in inline code, or reword.
- Keep it out of table cells, because renderers disagree on how to escape it there.
- It is safe in inline code and in a formula on lines of its own.

Outside code and math, Markdown takes a `<` followed by a letter for an HTML tag. For example, `List<int>` in a sentence loses its `<int>`.

- Put generic types, and any other text in angle brackets, in inline code.

## Template tags

Many site builders run a template language over the file before Markdown. A `{{ ... }}` or `{% ... %}` anywhere, even in code or math, can then be deleted or fail the build. GitHub Actions `${{ }}`, Jinja, Go and Vue templates all have them.

- Where the site uses Liquid (its layouts or earlier posts hold `{% ... %}` tags), put `{% raw %}` on the line before such a block and `{% endraw %}` on the line after. Wrap inline code with the tags outside the backticks: {% raw %}`${{ github.sha }}`{% endraw %}.
- Where you can't tell what the site uses, leave the block as it is and name it in the hand-over.

## Diagrams and charts

Don't count on the blog to render Mermaid or Plotly. Unless an earlier post uses such a block, it shows up as raw code.

- Draw a small diagram as text in an untagged code block.
- Give numbers the sessions measured as a Markdown table.
- A chart goes in as a figure, plotted from those numbers.

## Figures

To show a figure I provided or the session produced:

1. Give it a short name in lowercase letters, digits and hyphens, e.g. `cache-misses.png`.
2. Embed it by that name alone, with no folder in front: `![what the figure shows](<figure name>)`.
3. When you save the post in Step 4, copy the figure into the post's own folder, beside the post's Markdown file, under that name.
