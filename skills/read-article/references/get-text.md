# Getting and reading the whole article

Read this in Step 1. It says where to get the full text, how to read all of it, and which parts of the extracted text you can't trust.

Put downloads in a temporary folder, not in my project. If a command here isn't installed, use what your tool gives you for the same job.

## Where to get it

I give you one of these:

- **An uploaded PDF:** read that file.
- **A link to a PDF:** download it and read that.
- **An arXiv link:** read the PDF at `https://arxiv.org/pdf/<id>`. Take the latest version, unless I name one (`<id>v2`). A DOI that starts with `10.48550/arXiv.` is an arXiv paper too, and the rest of it is the id.
- **Any other DOI, or a link to a paper's page** (ACM DL, OpenReview): open the page, and read the PDF or the full text it links to. For a DOI, the page is at `https://doi.org/<DOI>`.
- **A link to a post or another web page:** see "Web pages" below.

## If you can't open it

The link may fail, ask for a login or show only the abstract. Then do this:

1. **Tell me what happened,** and ask me to upload the PDF.
2. **Wait for it.** Don't look for another copy (see `references/rules.md`), and don't start the answer, not even from the abstract or from memory. If I gave several articles and only one fails, wait for that one too.
3. **When I upload it, go on with my request,** with the focus if I gave one. I shouldn't have to ask again.

For example:

> I couldn't open https://doi.org/10.1145/115372.115320: the ACM page returned error 403. Please upload the PDF of "Efficiently computing static single assignment form and the control dependence graph" (Cytron et al., 1991).

For a DOI, this prints the authors, year and title, even when the publisher blocks its page. It gives you the name to ask for, not something to explain:

```sh
curl -sL -H 'Accept: text/x-bibliography' https://doi.org/<DOI>
```

If it returns a "DOI Not Found" page, the DOI is wrong. Tell me, and don't guess which one I meant.

## Read all of it

- Read the body from start to end, not just the abstract and the introduction.
- Read the appendix wherever a proof, a rule or a detail of the setup matters.
- Note the page or heading of each point as you go.
- Many tools return a long file in parts, such as 20 pages at a time. Keep reading until the last part.
- If you read the article earlier in this chat and now have only a summary of it, read the pages again before you quote or cite them.

You are done when you have seen the title, the whole body and the bibliography or closing links. For a PDF, `pdfinfo paper.pdf` prints the page count: you have read every page, except an appendix you left out because nothing in the answer needs it. Name that appendix in the opening line. If any other part is missing, read it before you start the answer. If the link holds it back, ask me to upload the PDF. If the PDF I gave doesn't have it, such as an appendix published separately, name it in the opening line.

## Text from a PDF

```sh
pdftotext -f 8 -l 8 paper.pdf -           # the prose of page 8, in reading order
pdftotext -layout -f 8 -l 8 paper.pdf -   # a table on page 8, one row per line
pdftoppm -r 150 -f 8 -l 8 -png -singlefile paper.pdf page   # page 8 as page.png
```

- Use `-layout` only for tables. On a paper with two columns, it mixes the lines of the two columns.
- Without `-f` and `-l` you get the whole file, with a form feed after each page. Keep the form feeds, so the page numbers stay right.
- If a page gives little or no text, it is a scan. Look at it as an image.

**Don't take a rule or a formula from extracted text.** The text looks plausible and is wrong. In one typing paper, the premise `A ≠ ⋆` came out as `A 6= ?`, `Γ ⊢ M : A` came out as ``Γ ` M : A``, and the arrow `⇝` was gone. In another paper, 10¹⁹ came out as `1019`. Use one of these instead:

- **The page as an image.** Look at every page that has a rule, a grammar, a formula or a figure you explain.
- **The LaTeX source,** if I gave an arXiv link or DOI. `https://arxiv.org/src/<id>` usually returns a `.tar.gz` with the `.tex` files. Unpack it into a new, empty folder. Take the same version as the PDF, and take the page numbers from the PDF. Don't quote a comment from the source: the authors didn't publish it as part of the paper.

If you have neither, take it from the text and mark it [check].

## Figures and tables

Look at the figures and tables themselves, not only at the prose about them. Rules, grammars and results often appear only there. If you can't see a figure, say which one.

## Web pages

A fetch tool may give you a model's summary of the page instead of its text. You can't quote or check a summary, so download the page:

```sh
curl -sL "<url>" -o article.html
pandoc -f html -t gfm-raw_html --wrap=none article.html -o article.md
grep -o '<img[^>]*>' article.html    # its figures
```

- **Check that you have the article.** A page can load without an error and still hold only "page not found", a login form or a menu. Look for the title, the last section and a length that fits. Text that ends in "subscribe to continue" is cut off.
- If the text is missing because the page builds it with JavaScript, open the page in a browser tool, if you have one.
- Skip the menus, the related posts and the comments. They aren't the article.
- Open the figures that the main claims rest on. A link in an `<img>` tag may be relative to the page's address.
- Turn an SVG figure into an image with a browser. Don't use ImageMagick's `convert`: it can leave out the bars of a chart and keep the labels, without a warning.

  ```sh
  google-chrome --headless=new --user-data-dir="$(mktemp -d)" --window-size=1200,800 --screenshot="$PWD/figure.png" "file://$PWD/figure.svg"
  ```

- If you can't see a chart, say so. Don't work out its values from the SVG's drawing code: that is slow, and the numbers can't be trusted.
- Note the author, the site, the date it was published and the date it was updated. Note the version of the software it is about.
- If one article is split over several pages, read all of them. If it is one part of a series, read the part I gave, and name the others in the opening line.
