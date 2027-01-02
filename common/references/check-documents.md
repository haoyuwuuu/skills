# Checking the documents I gave

Read this when a step tells you to check the documents. Do it before you read any of them closely, and before you make anything.

Each of my skills that works from documents uses this file. So "the document" here is each thing I gave the skill to work from: a file, a link or a DOI. A work that you look up yourself is not one. The skill that sent you here says which documents you may open, and where to name a document that I told you to skip. Where this file and the skill differ, follow the skill.

A link can fail without an error. The page loads, but it holds a login form, only the abstract, or another paper. If you notice that halfway, the work so far is wasted. So check every document first, and stop if one fails.

## Get every document

Get each one as `common/references/get-text.md` says under "Where to get it". That file is in the same folder as this one. Don't read closely yet, and don't start the work. If one fails, still get and check the rest, so that you can tell me about all of them at once.

## Check each one

A document is valid when all three of these hold.

1. **It opens.** You have a file with the document's text or pages in it. These are not the document: an error such as 403 or 404, a login form, a "page not found" page, a page that asks you to accept cookies or to prove that you are human, and a file that is empty or damaged.
2. **It is the right document.** What you got is what I gave. Compare its title and authors with what I said about it: the name I used in the request, the file's name, the words of the link.
   - **A link:** the page or the PDF it leads to is that document. It is not a home page, a search page, a list of papers or another paper.
   - **A DOI:** this prints the authors, year and title that the DOI belongs to, even when the publisher blocks its page:

     ```sh
     curl -sL -H 'Accept: text/x-bibliography' https://doi.org/<DOI>
     ```

     The document you got has that title. A "DOI Not Found" page means that the DOI is wrong.
   - **An arXiv link:** the PDF has the id of the link, and the version if I named one.
   - **A file:** it is what its name and my words say. If I call it "the POPL paper on sealing" and the file is a paper on something else, it is not the right one.

   Don't search to find out, and don't guess which document I meant.
3. **It is complete.** You can see its title, its body up to the last section, and its bibliography or closing links, if it has any. Many posts and slide decks have neither, and that is not a fault.
   - **A PDF:** `pdfinfo paper.pdf` prints the page count. The last page ends the document. It doesn't break off in the middle of a section.
   - **A web page:** the text doesn't stop at "subscribe to continue" or "read more", and its length fits the document. If the document is split over several pages, you have every page.
   - **A LaTeX file:** every file that it pulls in with `\input` or `\include` is there.
   - **Not only a part:** an abstract, a preview, one chapter or a poster is not the document, unless that part is what I gave.

   An appendix that is published separately, and that the file I gave doesn't hold, is not a fault. The document is complete without it.

Start the work only when every document has passed all three checks. A fault may show only later, while you read closely, such as pages missing in the middle of a PDF. Stop then too, and ask in the same way.

## If a document is not valid, stop and ask

1. **Stop.** Don't start the work with the other documents. Don't look for another copy: it may be another version, with other text, results and page numbers. Don't work from an abstract or from memory.
2. **Tell me about every document that failed, in one message:** which one, which check it failed, and what you saw. Say which ones are fine.
3. **Ask me what to do with each one:** upload a copy, or skip it.
4. **Wait for my answer.**

For example:

> I checked the three documents. `sealing.pdf` is fine (24 pages). Two are not:
>
> - https://doi.org/10.1145/115372.115320 didn't open: the ACM page returned error 403. The DOI belongs to "Efficiently computing static single assignment form and the control dependence graph" (Cytron et al., 1991).
> - https://example.com/blog/heap-layout is not complete: the page stops after its first section, at "subscribe to continue".
>
> For each of the two, please upload a copy, or tell me to skip it. I'll start when I have your answer.

## When I answer

- **I upload a copy:** check it in the same way. Then go on with my request as I first gave it. I shouldn't have to ask again.
- **I tell you to skip it:** go on without it. Use nothing from it: not its abstract, not the part you could reach, and not what you remember of it. Name it as skipped where the skill says.
- **I tell you to use it as it is:** go on with what you have. Say what it lacks, or which document it turned out to be, where the skill says.
- **Nothing is left to work from,** because I skipped the document that the work is about: say so, and stop.
