# Assessing the document

Read this in Step 2, before you write any of the review. It says what to work out, in order: what the document claims or teaches, whether each claim is supported, how it stands against each reference file, what is new or where it comes from, how it reads, which points survive the document's own answer, and which of those decide.

Keep working notes as you go, each with its place in the document. They are not the review. Step 3 turns the ones that matter into the review.

## 1. List what it claims or teaches

Find what the document says it gives its reader:

- **A paper or a thesis:** the list of contributions at the end of the introduction, the abstract and the conclusion.
- **A post:** the title, the opening and the closing. What does it promise that the reader will know or be able to do?
- **Lecture notes:** the learning goals, if they are stated. Otherwise, the results and methods they set out to teach.
- **Slides:** the title slide, the outline and the conclusions. What should the audience take away? For a talk on a paper, take each claim in the slides' words, not the paper's.

For each main claim, note where it is made and what supports it. Here it is filled in for a paper on a type system:

| The claim, in the document's words | Made at | Supported by | At |
|---|---|---|---|
| "a sound type system for sealing" | p. 2, contribution 1 | Theorem 4.2, proved in Appendix B | p. 9, pp. 24–31 |
| "2.1× faster than the baseline" | abstract | Table 3, eight benchmarks | p. 11 |

And for a blog post:

| The claim, in the document's words | Made at | Supported by | At |
|---|---|---|---|
| "the cache cuts build time from 9 minutes to 2" | the opening | one timed run on the author's laptop | under "Results" |
| "this works on any CI system" | under "Setup" | a config file for one CI system | under "Setup" |

Then compare the two sides. The usual gaps:

- **The claim is wider than its support.** "Works for Java" rests on a subset of Java. "Sound" assumes that programs terminate. "Works on any CI system" was tried on one.
- **A claim has no support.** Nothing in the body proves, measures or shows it.
- **The body shows something that the opening doesn't claim.** The document may undersell itself. That is worth telling the author too.
- **Something usual is absent.** Ask what a reader of this kind of document expects to find: a comparison with the obvious alternative, a case where the method fails, a section on limits. Search for it first, as `references/rules.md` says.

Some words claim more than most documents show. Find each one, and look at what stands behind it:

| The document says | Look for |
|---|---|
| "causes", "leads to", "because of" | A controlled comparison. Two things that go together don't show that one causes the other |
| "no difference", "as fast as", "no overhead" | A measurement fine enough to see a difference. A test that found nothing doesn't show that there is nothing |
| "robust", "similar", "unchanged" | The table or figure it points to. Does that show it for every case the sentence covers? |
| "the first", "no earlier work", "existing tools can't" | What the document searched or compared. Part 4 tests it |
| "any", "general", "scales", "in practice" | How many cases, and how large, were tried |
| "this is because", said of a result | A test of that explanation. Otherwise it is a guess, which is fine if the document calls it one |

## 2. Test each claim against its support

Use the part below that fits the support. A document often needs several. The first part is for every document.

### Does the document agree with itself?

These are cheap to check, and an author can't argue with them.

- **Numbers.** Does each number in the abstract, the introduction and the conclusion match the table or figure it comes from? Do counts add up: the parts to the total, the sample in the method to the sample in the results?
- **Pointers.** Does each "Figure 4", "Table 2", "§5.3", "Appendix B" or link lead to something that exists, and that shows what the sentence says it shows?
- **Names.** Does one term or symbol mean one thing from start to end? Is one thing called by one name?
- **Opening and body.** Does the introduction promise what the results deliver? Does the conclusion claim more than the body did?
- **Prose and table.** When the prose says "A is higher than B", is it so in the table? Read the row and the column by their headers.

### Definitions and rules

Read every rule from the page image or the source file, as `common/references/get-text.md` says.

- **Is everything defined before it is used?** Check each judgment form, metavariable and helper function. Note the first one that isn't, with its place.
- **Run the document's own example through the rules.** Take the example from the overview and derive it by hand with the rules as printed. A mismatch between the overview and the formal system is a real finding.
- **Try the corners.** Write the smallest term that uses the new construct, then one where two features meet, such as the new construct under a binder. See whether the rules give it the type or the step the document says they should.
- **Does the system cover what the introduction promises?** Note each feature that the formal part leaves out, such as state or recursion.
- **Look for a rule that can't work:** a premise with a variable that nothing binds, a rule that can never apply, two rules for one term where the document calls the system syntax-directed.

### Theorems and proofs

Start with the statement, not the proof.

- **Is it the theorem the claim needs?** Read its quantifiers and assumptions. Common gaps:
  - "soundness" that is only preservation, or holds only for closed or terminating programs;
  - a compiler proved correct for whole programs, in a paper that claims separate compilation;
  - "complete" for a fragment that the statement doesn't name.
- **Where is the proof?** It may be in the text, in an appendix, in files I don't have, or left out as "standard". Note which.
- **Choose the cases to check.** You can't check everything, so check what is most likely to break:
  - the case for the construct the document adds;
  - a case where two features meet;
  - the cases the proof skips as "similar" or "straightforward";
  - the lemma that everything rests on, such as substitution or the fundamental lemma.

  Check these step by step against the rules as printed.
- **Try to break the theorem.** Look for a small term or input that meets the assumptions and fails the conclusion. If you find one, derive it twice. It goes into the review marked [check], because I must confirm a counterexample before I act on it.
- **Say how far you went,** for each theorem the review relies on. `references/rules.md` gives the three levels, under "Say only what you checked".

For a mechanized proof (Rocq, Agda, Lean, Isabelle):

- What is mechanized, and what is proved only on paper? The mechanized calculus is often smaller than the printed one.
- Does the document say what the proof assumes: axioms, admitted lemmas, postulates?
- If you have the proof files, find the main theorem in them. Compare its statement with the printed one. Then search for what is left unproved:

  ```sh
  grep -rnwE 'Admitted|admit|Axiom|axiom|sorry|postulate|oops' --include='*.v' --include='*.lean' --include='*.agda' --include='*.thy' <folder>
  ```

  A hit is not a fault by itself. Compare it with what the document says it assumes.

### Measurements

SIGPLAN's [empirical evaluation checklist](https://www.sigplan.org/Resources/EmpiricalEvaluation/) names seven things to look at. Its own warning applies: it supports judgment and doesn't replace it. A box left open is a reason to look closer, not a weakness by itself.

| Category | Ask |
|---|---|
| Clearly stated claims | Is each claim explicit, and no wider than what was measured? Does the document name its limits? |
| Suitable comparison | Is the baseline the best one available? Is the comparison fair: the same flags, machine and inputs for both? |
| Principled benchmark choice | Is it an established suite, where one exists? If it is a subset or the author's own programs, does the document say why? Does a claim about applications rest on small kernels? |
| Adequate data analysis | How many runs? Is there a measure of spread? Does the summary statistic fit the data? |
| Relevant metrics | Does the metric measure the claim directly, or a proxy for it? Are all the costs measured, such as compile time beside the speedup? |
| Appropriate and clear experimental design | Could a reader repeat it from the versions, parameters and hardware given? Does the platform fit the claim? Were the key parameters varied? Was the system tuned on the programs it is tested on? |
| Appropriate presentation of results | Does the summary show the full range? "Up to 49%" misleads when the results are 4%, 6%, 7% and 49%. Do the axes start at zero? Are ratios on a log scale? |

Hold a paper or a thesis to all seven. A blog post rarely meets them all and doesn't have to, and slides show only a part of an evaluation. Hold these two to the first row: the claim may be no wider than what was measured. "On my laptop, one run" supports "it was faster for me", not "it is faster".

Then check the numbers themselves:

- Work out one or two summary numbers again from the table, such as a mean or a percentage.
- Ask whether the experiment answers the claim in the introduction, or an easier one.
- Ask whether each check could have failed. One that couldn't supports nothing: a test on the inputs the system was tuned on, or a comparison the baseline was bound to lose.

### An implementation

- What is implemented, and what is only described?
- Where does the implementation differ from the formal system?
- Is there an artifact, and does the document say what it holds?

You may open the code or the artifact within these limits:

- For my own document, read the code only from the files I gave.
- For a public document, you may open the code or the artifact that it links to.
- Read it; don't build or run it unless I ask. Code from a public document is code from an unknown source on my machine.
- Say in the "What I checked" line what you opened, and whether you ran anything.

### A study with people or of existing code

- Who or what was studied, how many, and how were they chosen?
- What was measured, and does the analysis fit it?
- Does the conclusion reach beyond that sample?

### Code and commands

A reader copies code from a post or from lecture notes and runs it. So a wrong snippet costs more than a wrong sentence.

- **Read each snippet against the text around it.** Does it do what the prose says? Note a variable that is never defined, a step that is missing, and output that the code shown couldn't print.
- **Does it fit the version the document names?** An option or an API may be from another version. If the document names no version, note that: the reader can't tell whether it still holds.
- **Would it harm a reader who pastes it?** Look for a command that deletes or overwrites, one that pipes a download into a shell, and a key or password in the text.
- **Read it; don't run it unless I ask.** Then write what you did: "reads correctly" if you read it, and "ran and printed what the post shows" only if you ran it.
- **A suspected bug** needs the input that shows it, and is marked [check] until it is run.

### Facts and linked sources

A post or a set of lecture notes rests on facts from elsewhere: what a tool does, what a paper showed, a date, a number.

- **Pick the facts that the main claims rest on.** For each, open the source that the document links. Does the source say it, for the same thing, place and time? "Nearly half" in the source is not "43%", and a figure for 2023 is not one for today. A link often supports less than the sentence that carries it.
- **Read the source's own text.** A fetch tool may give you a summary of the page. If the figure isn't in the text you got, you haven't confirmed it.
- **Go to where the fact comes from.** If the linked page only repeats another page, open that one. Three posts that repeat one report are one source, not three.
- **A fact isn't true because a source says it.** You checked that the document reports its source faithfully. Say that, and no more.
- **The author's own experience can't be checked.** "This took our build from 9 minutes to 2" is the author's report. Write it as that.
- **A fact with no source** is one to look up yourself, as far as "Keep an unpublished document private" in `references/rules.md` allows. If you can't confirm it, mark the point [check].
- **Check the dates.** Note the fact that was true when the source was written and is not true now, and the document that gives no date at all.
- **Check a few of the links.** Note the ones that are dead, or lead somewhere else.
- **Is an opinion written as a fact?** "X is the best tool for this" needs a reason or an "I think".

### Teaching material

Lecture notes are tested by whether a student at the stated level can learn the topic from them.

- **Is it correct?** Check each definition and each statement of a theorem against a standard source that you open: the textbook the notes name, or the original paper. An error in lecture notes is repeated by every student who reads them.
- **Work the examples.** Do each worked example by hand, as printed. A slip in one confuses more than a slip in the prose.
- **Do the exercises fit?** Can each be solved with what the notes taught up to that point? Pick two or three and try. Do they test the stated goals?
- **Is the order right?** Is each idea introduced before it is used? Does an example come before the general rule? Note the first place where a student would be lost.
- **What do they assume?** Note each thing a student must already know that the notes don't say.
- **Is a simplification marked as one?** "Every function is continuous here" is fine for a first course if the notes say it is a simplification.

### Slides

`references/slides.md` says what to test on a deck. Test each claim on a slide with the parts above too.

### A thesis as a whole

Test each chapter with the parts above. Then look at what only a thesis has:

- **Is there one thesis statement,** and does each chapter support it? Note a chapter that belongs to another story.
- **Does the background chapter cover the field,** or only the author's own line of work?
- **Do the chapters agree?** Chapters are often papers from different years. Check that one notation, one set of definitions and one system runs through all of them.
- **What was published before, and with whom?** Does the thesis say which parts are joint work, and what the author's own part was?
- **Are the limits and future work honest?** Do they name what the results don't cover?

## 3. Check it against each reference file

Skip this part if I gave no reference file. Otherwise do it for each one, after you have read it in full and before anything you search for yourself. The rule "Check the document against every reference file" in `references/rules.md` holds throughout: give the place in both, and don't assess the file.

First say what the file is to the document. Then check what its row says:

| The reference file is | Check |
|---|---|
| A part of the document: its appendix, proofs, code or data | It counts as the document's own support, so test the claims that rest on it with part 2. Does it hold what the document says it holds: the proof of each theorem it is cited for, the numbers behind each table? |
| A work the document builds on, compares with or answers | Each thing the document says about it: does the work say that, and where? Then what is new: what did the work already do, and is the difference what the document says it is? Part 4 goes on from here |
| The source the document reports: the paper that a post explains or a talk presents, the textbook that lecture notes follow | Each fact, number, definition and example the document takes from it. Are the source's limits kept: its "may", its conditions, the cases it leaves out? Is everything taken from it credited? |
| The standard: a call for papers, a rubric, the degree's rules, a syllabus | Each requirement, one by one: the criteria, the scope, the limits on length and format, the topics to cover. It takes the place of a standard you would look up |
| Something written about the document: the reviews it got, a co-author's comments | Each point made there: does the document answer it now, and where? A point that is still open goes into the review only if it holds when you test it yourself |

A file that fits no row, such as an earlier version of the document, gets the check that its content calls for. Say in the hand-over what you took it to be.

For every row:

- **A mismatch is a finding, not yet a verdict.** The document says that the earlier calculus has no recursion, and the reference file has it in its §5: the document is wrong about the file, and you can say so plainly. The document gives 41% where the source gives 14%: one of the two is wrong, and the two files alone don't say which. Say what each says, and mark the point [check] unless you can settle it.
- **Note what the file doesn't hold,** if a claim of the document needs it: an appendix without the proof of the main theorem, a source without the number. Search the file first, as for the document. Then write "I couldn't find", with where you looked.

## 4. Check what is new, or where it comes from

For a paper or a thesis:

- **Take the document's own account first.** Which works does it compare itself with, and how exactly: a table, a paragraph per work, or only general words?
- **Pick the closest works.** The earlier works among my reference files come first, and you have read them. Add the closest two or three others, from the document's citations and from a short search. For my own document, the search follows "Keep an unpublished document private" in `references/rules.md`.
- **Open each one and read the part that matters.** Then say what that work did, and what this document adds to it. Is the difference what the document says it is?
- **A missing work matters only if it changes a claim:** it did the same thing, it makes a "first" false, or it is the baseline the evaluation needs. Otherwise it is at most a suggestion among the minor comments.
- **Check its date.** "Open a work before you use it against the document" in `references/rules.md` says which works count.
- **Don't measure novelty by how the idea sounds once you have read it.** A good paper makes its idea look obvious.

For a post, lecture notes or slides:

- **They don't have to be new.** Don't count it against them that the content is known. Ask what they give the reader that the sources don't: a clearer path, a worked example, a comparison.
- **They do have to credit their sources.** Is each result, figure and example that comes from elsewhere given with its source? Note the ones that aren't. A talk on its own paper doesn't have to name that paper on each slide.
- **A "first" or a "no earlier work" is still a claim.** Test it as for a paper: against the reference files, then against the closest works.

For every kind: if a passage or a result looks taken from another work without credit, tell me in the hand-over and keep it out of the review. It is a heavy claim, and I must check it first.

## 5. See how it reads

- **Where did you have to read twice?** Note the places. They are worth more to the author than "the writing could be improved".
- **Does an example come before the formal or general part?** Are terms defined before they are used? Can each figure be read without the text?
- **Does it fit its readers?** A post for programmers shouldn't need a paper's background, and lecture notes for a second-year course shouldn't assume a fourth-year one.
- **Does the title promise what the body gives?**
- **For my own paper, does it meet the call's page limit, format and anonymity rule?** `references/form.md` says what to look for.

Only a fault that stops a reader from checking a claim, or from learning what the document teaches, is a weakness. So is a breach of the call that can get my paper rejected without review, such as a page over the limit. For slides, a slide that the audience can't read or follow is a weakness only where a main point rests on it. The rest are minor comments.

## 6. Try to answer each point from the document

A wrong point costs more than a missing one. An author who finds one point that the document already answers stops trusting the rest. So before a point goes into the review, take the author's side:

1. **Say the document's position at its strongest,** in one sentence. Criticize that, not a weaker reading of it.
2. **Look for the document's own answer:** a definition, a stated condition, a footnote, a limit it names, a check it runs. Look in the appendix too, and for slides in the backup slides and the speaker's notes.
3. **Then decide:**
   - **The document answers it in a line.** You misread. Drop the point.
   - **You misread, and a concern is left on the right reading.** Write the point again for that reading. It may rest only on what the document says, not on something you add.
   - **The document names the problem and deals with it.** Drop the point, or say what is still open. Naming a limit is not dealing with it: "we leave recursion to future work" doesn't make a claim about all programs true.
   - **The document runs a check that bears on it.** Keep the point only if the check leaves your problem open, and say what is left. A check often settles a neighbouring problem, not yours.
   - **Nothing in the document answers it.** Keep it.
4. **Merge points that have one cause.** An unfair baseline may show up in the abstract, in Table 3 and in the conclusion. That is one point with three places, not three points.

## 7. Weigh the points

First give each main claim from part 1 a verdict:

- **It holds as written.**
- **It holds, but more narrowly.** Say what is left: "sound for terminating programs", "faster on these eight benchmarks".
- **The document doesn't show it.** That is not the same as "it is false".

Then sort every point you kept into one of three groups:

- **Decides:** if it holds, a main claim is false or unsupported, the contribution isn't new, or a reader who follows the document goes wrong. There are seldom more than three.
- **Fixable:** a real gap that the author can close in a revision.
- **Minor:** wording, typos, a citation or a link that changes nothing.

Then:

1. **State the recommendation in two sentences.** The first says what the document gives its reader if everything holds: what do they know or can they do after it that they couldn't before? The second says whether the deciding points leave that standing. Don't average the points: one that decides outweighs ten minor ones. If you can't write the first sentence, the document doesn't make clear what it adds, and that is the first point of the review.
2. **Hold it against the standard** from Step 1. A workshop and a top conference ask for different things, and so do a master's thesis and a PhD thesis.
3. **Say what would change it:** the answer that would raise the recommendation, and the finding that would lower it. These become the questions for the author.
4. **If nothing decides against the document, recommend it.** A review of a good document can be short.
5. **If you can't tell,** because a proof or a field is beyond what you could check, say so in the hand-over. Don't hide it behind a middle recommendation.
