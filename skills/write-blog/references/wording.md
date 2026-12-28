# Wording for a post

Read this in Step 2 before you write the post, and again for the wording check in Step 4. It has two parts: six rules for sentences, each with an example, and the kinds of word I don't want in a post, each with a plain replacement.

The test for every sentence: a reader who knows programming, but not these sessions and not every English idiom, follows it on the first read.

## Sentences

- **One name per thing.** Once a term is defined, use that word every time: a reader takes a new word for a new thing.
- **A noun after "this".** Say what "this" and "it" stand for, so the reader doesn't have to look back.
- **The actor, with a literal verb.** Name who or what acts, and use the verb that says what it does, not a figure of speech.
- **A number in place of an adjective.** Give the number, with its unit and what it is compared with.
- **No sentence that only announces or repeats.** Start with the fact, and end a paragraph on its last fact, not on a line that sums the paragraph up.
- **A hedge only for a real doubt.** Keep "may" or "probably" only for a doubt the sessions left open, and say what the doubt is.

Each rule, before and after:

| Rule | Instead of | Write |
|---|---|---|
| One name per thing | "Each object points to a descriptor. The vtable holds the method table, and the table is shared." | "Each object points to a descriptor. The descriptor holds the method table, and all objects of one class share it." |
| A noun after "this" | "The cache misses on the first call. This is slow." | "The cache misses on the first call. This lookup is slow." |
| The actor, with a literal verb | "The field gets frozen at the first call." "The cache swallows the error." | "The runtime freezes the field at the first call." "The cache drops the error." |
| A number in place of an adjective | "The new entry is much faster." | "A call through the new entry takes 30% less time than a call through the old one." |
| No sentence that only announces or repeats | "Let's look at how sealing works." "As we saw above, wrappers are expensive." | Start with the first fact about sealing. Cut the sentence that repeats. |
| A hedge only for a real doubt | "This may potentially improve performance in some cases." | "This makes the sort benchmark faster. We did not measure the others." |

## Words to replace

The lists below show the kinds of word to replace, not every one. Replace others of the same kind too.

Two kinds of word stay:

- A standard technical term: one that the docs, a paper or a textbook on the subject would use ("fast path", "cache miss", "boilerplate"). Readers search for such terms. Define it at first use.
- A word inside a quote, the title of a source, or code.

### Slang and idioms

| Instead of | Write |
|---|---|
| under the hood | inside; in the implementation |
| out of the box | by default; without setup |
| on the fly | at run time; while the program runs |
| boils down to | reduces to; means |
| in a nutshell; long story short | in short, or cut it |
| the catch; a gotcha | the problem; the cost; a surprising case |
| footgun | a feature that is easy to misuse |
| rule of thumb | rough rule |
| sanity check | quick check |
| heavy lifting | most of the work |
| low-hanging fruit | the easy cases |
| silver bullet | a complete fix |
| bread and butter | the common case |
| for free | at no extra cost |
| kicks in | starts; takes effect |
| bails out | stops early; gives up |
| blows up | fails, or grows very fast: say which |
| chokes on | fails on |
| plays well with | works with |
| baked in | built in |
| vanilla | plain; unmodified |
| hand-rolled; homegrown | written by hand; our own |
| magic; magically | say what does the work |
| tricky; hairy; nasty | hard, and say why |
| tweak | change; adjust |
| nuke; blow away | delete |
| grab | take; read; fetch |
| wrap our heads around | understand |
| dive into; deep dive | look at, or cut it |
| a ton of; tons of | many, or the number |

### Chat shorthand

| Instead of | Write |
|---|---|
| TL;DR | cut it: the abstract does this job |
| aka | also called |
| w/; w/o | with; without |
| IMO; FWIW; AFAIK; IIRC; YMMV | the words, or cut it |
| an arrow in a sentence ("parse → check → emit") | the verbs: "the parser runs first, then the checker, then the emitter"; an arrow is fine in a text diagram |
| "&" or "+" for "and" | and |

### Rare or literary words

| Instead of | Write |
|---|---|
| utilize; leverage | use |
| myriad; a plethora of | many |
| delve into | look at |
| elucidate | explain |
| ubiquitous | common; everywhere |
| albeit | although; but |
| hitherto | until now |
| salient | main |
| aforementioned | "this", or the thing's name |
| facilitate | help; allow |
| commence | start |
| paradigm | approach; model (it stays in a set term such as "programming paradigm") |
