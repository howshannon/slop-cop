# Prose Structures: the patterns, not just the words

Slop hides in shape as much as vocabulary. Clean words inside a repeated formula can still feel generic or over-produced. Describe the observable structure; do not treat it as proof of authorship.

## Contextual semantic evaluation

The rules below are judgment guides, not a regex catalog. A phrase or parse can
surface a candidate, but the finding must explain how the wording affects meaning
in its actual context.

Review prose at three scopes, in order:

1. **Sentence:** restate the proposition in plain language. Identify the actor,
   action, condition, evidence, and outcome that the text supplies or leaves out.
2. **Paragraph:** identify the sentence's job: evidence, explanation, transition,
   emphasis, joke, image, qualification, or conclusion. Read neighboring
   sentences before deciding whether the device earns its place.
3. **Document:** tally each rule ID and recurring rhetorical sequence. A local
   choice can become a major structural problem when it supplies the same turn,
   rhythm, or ending across several paragraphs.

Flag a rule only when the rhetorical form replaces useful information, hides
responsibility, overstates the evidence, creates a false opposition, or repeats
until it becomes scaffolding. Record counterevidence: technical precision,
necessary disambiguation, a supported causal claim, deliberate humor, genre,
or a literary purpose can clear the candidate. Mark uncertain cases
low-confidence. Do not use scores, word lists, sentence lengths, or parse shapes
as a substitute for this decision.

### Rule catalog

| Rule ID | Contextual decision test |
|---|---|
| `manufactured-aphoristic-cadence` | Does the sentence compress a concrete condition into a portable maxim or polished command without preserving the mechanism? |
| `manufactured-profundity` | Does the language imply a deeper lesson while supplying no checkable claim, inference, or consequence? |
| `rhetorical-uniformity` | Do sentences, paragraphs, or sections repeat the same rhetorical sequence even when their content calls for different treatment? |
| `forced-end-weighting` | Does a sentence or paragraph reserve an abstract moral, metaphor, reversal, or slogan for the final beat mainly to manufacture impact? |
| `manufactured-contrast` | Does the prose frame compatible, sequential, or differently scoped facts as opposites for drama? |
| `abstract-agent-personification` | Does an abstraction appear to decide, want, reward, reveal, demand, or act in a way that conceals the responsible actor or mechanism? |
| `vague-evaluative-resolution` | Does the prose end a thought with an unsupported verdict such as useful, meaningful, worth it, or reason to continue instead of naming the criterion or next action? |
| `unnecessary-cleft-construction` | Does an “it is X that…” or “what X does is…” frame add emphasis without resolving a real ambiguity or contrast? |
| `unnecessary-abstraction` | Does an abstract container, boundary, layer, space, moment, or relationship replace the actual entities, actions, conditions, or outcomes? |

These rules overlap with the established patterns below. Count one observable
problem once at the highest applicable severity. Use the most specific rule ID
and mention secondary evidence without deducting it again.

## Binary contrasts — `manufactured-contrast`

False drama from a telegraphed reversal. State Y directly; drop the negation.

- "Not because X. Because Y." / "Not X, but Y."
- "[X] isn't the problem. [Y] is."
- "The answer isn't X. It's Y."
- "It feels like X. It's actually Y."
- "It's not this. It's that." / "isn't X, it's Y"
- "stops being X and starts being Y"
- "not just X but also Y"

**Review trigger:** three or more contrast constructions in a short piece usually make the device part of the scaffolding. A single contrast also fails when the two sides are not genuine alternatives or when splitting one process into a dramatic before/after removes a useful condition. A technical comparison, correction, tradeoff, or result can earn the form when the difference matters. This is a quality signal, not an authorship test. **Fix:** state the relationship directly and keep only the contrast that earns its emphasis.

## Negative listing

Listing what something is *not* before revealing what it *is*, a rhetorical striptease. "Not a X... Not a Y... A Z." State Z. The reader doesn't need the runway.

## Dramatic fragmentation — `manufactured-aphoristic-cadence`

Sentence fragments can turn a local observation into a staged maxim. "[Noun].
That's it. That's the [thing].", "X. And Y. And Z.", and "This unlocks
something. [Word]." are candidates when the compression drops a condition,
actor, or mechanism. Write complete sentences and trust the content.

An aphorism is not automatically a violation. Keep a familiar maxim, comic
line, slogan, or compressed literary sentence when the genre supports it and
the surrounding text establishes what it means. Flag the manufactured version
when it could be lifted into an unrelated post unchanged or when several
sentences use the same polished cadence.

## Mid-thought fragments (appositives dressed as sentences)

A dependent clause or appositive split off with a period so it reads as a punchy standalone line. It has no subject doing anything, it's the tail of the previous sentence wearing a full stop. A strong, common slop tell.

- "The kind that move and draw and leave a mark you can pick up." (tail of "robotic arms")
- "Self-referential. Harder to follow." (adjectives posing as sentences)
- "Which is exactly why I want to talk about it." / "Which raises a question." (Wh- fragment openers)
- "No slides. Hands on a keyboard." (noun phrases as sentences)

Fix: rejoin them to the sentence they belong to, or give them a subject and a verb. One deliberate fragment for effect is voice; a stack of them is manufactured rhythm.

## All-negative framing

A passage built entirely from what things are NOT, or from binary "X or it doesn't" constructions, with no forward statement. Even concrete negatives pile into slop, the reader gets a wall of negation and no plain claim.

- "Robots embarrass that whole posture. The arm moves or it doesn't. The line is on the page or it isn't. There's no charitable interpretation, no 'well, it's a first draft.' Either the prompt produced the thing or it came out wrong."

Every sentence there is a negation or a binary. Fix: state what IS true in a plain declarative, then let one contrast land if you need it. If a paragraph never says what something *is*, only what it isn't, rewrite it.

## The vague-quantifier subject ("Most X... the ones who")

A sentence that opens with a sweeping quantifier and often pairs it with a “the ones who/that” predicate. The quantifier may be doing work that a named population, source, or fact should do.

- "Most companies get this wrong. The ones that succeed start from the problem."
- "Many leaders think of it as X. The ones who adapt know it's Y."
- "Some people chase tools. The ones who win rethink the work."

Leading with **Most, Many, Some, Every, Everyone,** or **Nobody** is not automatically wrong. Ticket it when the population is undefined, the claim is material, or the pattern repeats. Name the proportion or source when available; otherwise narrow the claim.

## The generalizing-aphorism ending — `manufactured-profundity`

Capping a specific anecdote with a tidy universal moral that the evidence does not support.

- "She texted the headshot to her friends. When the CEO is the one playing with it, everyone below her starts paying attention." (the second sentence is the tell)
- "...and the intern shipped it in a weekend. That's what happens when you get out of people's way."

Why it fails: it inflates one instance into a law, leans on a vague collective
(“everyone,” “people”), and ends on an unfalsifiable claim. A philosophical or
literary sentence can be abstract and still say something precise. The failure
is the unsupported leap, not depth, metaphor, or ambiguity by itself. Keep
interpretation only when it adds a supportable consequence; otherwise let the
detail stand.

## Rhetorical setups

Announcing insight instead of delivering it. "What if [reframe]?", "Here's what I mean:", "Think about it:", "And that's okay." Make the point; let readers draw the conclusion.

## False agency — `abstract-agent-personification`

Inanimate subjects are valid when they describe real causation. Ticket them only when the phrasing hides the responsible actor or turns an abstraction into a vague agent.

- "a complaint becomes a fix" → someone fixed it
- "the decision emerges" → someone decided
- "the culture shifts" → people changed behavior
- "the data tells us" → someone read it and concluded
- "the market rewards" → buyers pay for things

Name the responsible actor when responsibility matters. Do not force “you” or a
human subject when the process, document, market, or data is genuinely the
relevant subject. Preserve deliberate personification used for humor or
literary effect when readers can still identify the real actor and mechanism.

## Vague evaluative resolution — `vague-evaluative-resolution`

A sentence names a relationship and then resolves it with a verdict that cannot
guide a decision: “where the review gets useful,” “a reason to look further,” or
“a comparison worth putting there.” The problem is not the adjective. The
problem is that the reader cannot tell what counts as useful, worth reporting,
or sufficient to continue.

Ask what a reader should inspect, compare, decide, or do next. Name that
criterion or action when the source supports it. Keep subjective evaluation
when the subjectivity itself is the point, as in a review, joke, or personal
reaction.

## Unnecessary clefts — `unnecessary-cleft-construction`

Clefts split a straightforward proposition to reserve emphasis for one part:
“It is the handoff that causes the delay,” “What the report needs is a
boundary,” or “Where the review gets useful is the arrow.” They are useful when
they disambiguate among real alternatives, correct a mistaken assumption, or
control information flow in speech. They are unnecessary when the same meaning
is clearer as “The handoff causes the delay” or, better, when the actor and
mechanism can be named.

Do not flag every `it is`, `what`, or `where` clause. Explain what emphasis the
cleft manufactures and why the context does not need it.

## Unnecessary abstraction — `unnecessary-abstraction`

Abstract nouns are necessary in technical and conceptual writing. Ticket them
when they package a concrete task as a boundary, layer, space, posture, moment,
relationship, or thing without naming the relevant entities or operation.

- “An AI summary needs a boundary a reader can inspect” → specify the included
  channels, threads, and dates.
- “The arrow between two boxes is where the review gets useful” → inspect how
  the named systems exchange data, credentials, or failures.

Keep established domain abstractions such as a database transaction boundary,
network layer, state space, or trust relationship when they carry their precise
technical meaning. The fix is specificity, not a ban on abstract nouns.

## Forced endings — `forced-end-weighting`

A writer can place important information last for clarity. Flag end-weighting
when the final beat is an abstract moral, metaphor, reversal, or verdict whose
main job is to create a quotable landing. Repetition is decisive: several
paragraphs that all save a short moral for the last sentence create a cadence
problem even when each ending is defensible alone.

Move the criterion or consequence beside the claim it qualifies, or delete the
unsupported moral. Preserve jokes, narrative reveals, legal qualifications,
and technical conclusions whose position changes comprehension.

## Narrator-from-a-distance

Floating above the scene. "Nobody designed this.", "This happens because...", "People tend to...". Put the reader in the room: "You don't sit down one day and decide to..." beats "Nobody designed this."

## Passive voice

Passive voice can hide responsibility, but it is valid when the actor is unknown, irrelevant, deliberately withheld, or the receiver is the focus. Ticket it when knowing the actor changes accountability or meaning.

## Sentence starters to avoid

Sentence openers become a problem through repetition, not category. Ticket several consecutive paragraphs that begin with the same Wh-word, “So,” “Look,” or the same grammatical frame. Keep an opener that fits the thought.

## Heading anti-patterns

Headings describe content; they don't tease it. If it could be a thriller chapter or a YouTube thumbnail, rewrite it.

| Pattern | Bad | Good |
|---------|-----|------|
| "The [Concept] Trap" | "The Initialization Trap" | "Import vs. Initialize: metadata risk" |
| "The [Adjective] [Noun]" | "The Hidden Danger" | "Firmware corruption after power loss" |
| "Why [X] [Dramatic Verb] [Y]" | "Why Rebuilding Destroys Everything" | "How forced rebuilds overwrite parity" |
| "[Noun]: The [Adj] [Noun]" | "Encryption: The Hidden Trap" | "AES-256 on the bridge board" |

Self-check: remove "The" from the front of a heading; if it still leans on a dramatic noun pairing, rewrite. A good heading reads like a technical index entry, specific and boring to non-specialists.

## The thought-leader register (the LinkedIn slop stack)

The most common slop in social posts isn't one bad phrase; it's a *register* built by stacking the same few moves until they become the texture of the whole thing. Any one is fine. Three or more and you're reading a template. This is the pattern to judge in aggregate (see "the second law" in SKILL.md), because each line passes on its own.

The recurring moves:

- **Negation-reversal hook:** "Risk didn't just get more complex. It got faster." "This wasn't a strategy problem. It was a courage problem."
- **Fragment stacks for gravitas:** "One room. Off the record. Two days." "No slides. Hands on a keyboard."
- **Antithesis / "not about X, it's about Y":** "It was never about being right. It's about being ready." "You don't leave knowing more about us. You leave seeing the world differently."
- **The everyone-agreed reveal:** "And not one of them said predict. Every one said adapt."
- **Punchline endings:** every paragraph builds to a short, quotable last line. Individually punchy; in bulk, metronomic.
- **The "and it wasn't close" tag** and the **"same thing from a different angle"** connective, tics that signal generated cohesion.
- **Profundity without content:** "the edge was never prediction," "nobody has it all figured out." Sounds deep, names nothing checkable.

**Why it hurts:** every move is a reversal or fragment, so the piece has one rhythm dressed up as variety. Mix direct statements, explanation, evidence, and occasional emphasis rather than enforcing a new sentence-length formula.

**The fix:** count the moves. Keep the two strongest (usually the real thesis). Rewrite the rest as ordinary declarative sentences, and let at least a few paragraphs end without a punch. Add one genuinely long, breathing sentence. The specificity (real names, numbers, examples) is what you protect; the reversal-cadence is what you cut.

## Repeated layout and cadence patterns — `rhetorical-uniformity`

Use counts to make a quality judgment reproducible, but avoid fixed statistical
claims that pretend to identify authorship.

- **Sentence-shape repetition:** several consecutive sentences with the same
  length, syntax, or landing phrase can feel metronomic. Point to the repeated
  shape and revise only enough to fit the content.
- **Paragraph-shape repetition:** repeated claim → explanation → punchline or
  year → event → impact templates make sections interchangeable.
- **Transition density:** many paragraphs opening with explicit connectors can
  make cohesion feel manufactured. Remove connectors that do not clarify a real
  relationship.
- **Opening-word repetition:** three or more consecutive paragraphs beginning
  with the same word or grammatical frame deserves review.
- **Formatting density:** repeated bold phrases, checkmarks, emojis, colons,
  parentheses, or one-line paragraphs can create a template even when each
  device is acceptable alone.
- **Register uniformity:** a piece that never changes pace between setup,
  evidence, explanation, and conclusion may need restructuring. Do not require
  a specific number of short or long sentences.

Three sections built from an identical template are generic even when every fact
is true. Vary paragraph count, evidence order, and openings only when the
content warrants it; visual randomness is not the goal.

For document-level findings, list the affected paragraphs and the repeated
sequence, then count the pattern once as a structural violation. Do not deduct a
separate penalty for every occurrence unless the occurrences create distinct
problems.

## Remediation check

Preserve factual meaning, quotations, technical specificity, personality,
humor, and intentional literary devices. Prefer concrete actors, actions,
conditions, criteria, and outcomes. Make the smallest edit that removes the
unsupported rhetorical work, then repeat the sentence, paragraph, and document
passes so the rewrite does not trade one rule violation for another.

## Do not use model-family fingerprints

Do not maintain lists claiming that a punctuation mark, word, paragraph length,
or rhetorical move identifies a particular model family. Models, prompts,
languages, and editing practices change. Ticket the observable quality problem
and cite current research only when making a broader empirical claim.
