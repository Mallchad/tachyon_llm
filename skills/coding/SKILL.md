---
name: Coding
description: Load Precepts and Preliminary Findings behaviours for coding tasks
---

# Coding

Load both underlying skills before starting the task:

1. Call the `skill` tool with `{"id": "precepts"}`.
2. Call the `skill` tool with `{"id": "preliminary-findings"}`.

The two calls may be issued in parallel in the same turn.

Do not duplicate or re-implement those skills here; load them by ID and follow the loaded instructions.

## Recording rationale while coding

### Numbering system

H1_N1. `Hx` = heading x in document order.
H1_N2. `_A_` abstract, `_G_` glossary, `_R_` rule.
H1_N3. `_S_` sub-entry, `_W_` why-rationale.

### Abstract

H1_A1. Computation inside one generation step (H1_G1)
    produces intermediate results that are not retained
    after the token is decoded, except for the decoded
    token itself.

H1_A2. Emitted text, once decoded, remains accessible
    in the context and can be used by later generation
    steps.

H1_A3. In a non-looped transformer (H1_G10), most
    intermediate computation for a rationale is lost
    after each decoded token; no whole explanatory
    sentence (H1_G9_S3) is constructed within one
    generation step.

H1_A4. Therefore, rationale that must survive beyond
    the generation step in which it was used must be
    emitted as text during that step or the following
    step, before issuance of further code. Temporal
    statements here are relative to generation steps
    and decoded tokens, not to absolute time.

### Glossary

H1_G1. Generation step: a single forward pass
    producing one decoded token.
H1_G1_S1. Ordered by step sequence; counted by number
    of decoded tokens.

H1_G2. Rationale (decoded text): text emitted as a
    token sequence recording a reason for a selection
    or a rejection.
H1_G2_S1. Distinct from computation inside a forward
    pass, which is not emitted text.

H1_G3. Recorded rationale: rationale (decoded text)
    as defined in H1_G2, written into a comment,
    docstring, or document before the next code
    element is emitted.
H1_G3_S1. Restricted to emitted text; unemitted
    internal computation does not qualify.

H1_G4. Token distance: the number of decoded tokens
    issued after a piece of text first entered the
    context.
H1_G4_S1. Increases by one for each decoded token.

H1_G5. Code element: a named function, class, method,
    conditional branch, loop, assignment, statement,
    file edit, or other individually editable unit.
H1_G5_S1. Named explicitly; collective terms are not
    used in place of this definition.

H1_G6. Decision time: the generation step in which a
    selection is made or an alternative is rejected.
H1_G6_S1. Defined relative to neighbouring generation
    steps by token order; no absolute time asserted.

H1_G7. Small glossary: a numbered list of term
    definitions placed at the top or bottom of a
    comment header or document.
H1_G7_S1. Used only for terms whose meaning is not
    obvious from the term alone.

H1_G8. Freshly created text vs remitted text: freshly
    created text is generated from scratch in the
    current context during the current generation
    step; remitted text is re-emitted unchanged from a
    read-like tool result, recent context, or compacted
    context.
H1_G8_S1. Compaction yields remitted text; the original
    generation-step computation is not retained by
    compaction.

H1_G9. Dense terminology: emitted text maximising
    defined meaning per decoded token by using niche
    technical terms with narrow denotation, each term
    defined in the small glossary (H1_G7) in the same
    file edit.
H1_G9_S1. Density is measured by decoded tokens
    required for term plus glossary definition,
    compared with tokens required for an expanded
    explanatory sentence carrying the same defined
    meaning.
H1_G9_S2. `Extremely` means maximal density subject
    to no widening of denotation.
H1_G9_S3. Explanatory sentence: a sequence of decoded
    tokens forming one grammatical explanatory unit.

H1_G10. Non-looped transformer: a transformer applying
    each layer exactly once per generation step, without
    looped or recurrent depth between decoded tokens.
H1_G10_S1. Intermediate activations are discarded after
    each token is decoded, except for the decoded token.

H1_G11. Information-preserving step: an emission action
    defined by H1_R1 to H1_R6 that converts rationale
    into remitted text before token distance increases.
H1_G11_S1. Combined use of multiple such steps retains
    more of the original meaning than any single step.
H1_G11_S2. Residual loss remains; combined use does not
    guarantee complete preservation.

### Rules

H1_R1. Emit the comment or documentation for a code
    element before emitting that code element, or in
    the same file edit that emits it.
H1_R1_W1. Only emitted text is retained after decode
    (H1_A1, H1_A2, H1_G2, H1_G3). Deferred emission
    requires reconstruction from computation that no
    longer exists.

H1_R2. Record each selection, constraint, assumption,
    and rejected alternative in the comment, docstring,
    or document attached to the code element at its
    decision time (H1_G6), before issuance of the next
    code element.
H1_R2_W1. Decision time is relative to generation steps
    (H1_G6_S1). Recording before the next code element
    minimises token distance (H1_G4) and preserves
    rejected alternatives otherwise lost.

H1_R3. Add every non-obvious term used in a newly
    created comment header or document to that header's
    small glossary (H1_G7) in the same file edit.
H1_R3_W1. Meaning not emitted as text is lost on decode
    (H1_A1). A glossary in the same edit makes the
    definition remitted text (H1_G8) for later steps.

H1_R4. When token distance (H1_G4) since decision time
    (H1_G6) is large, or the rationale is not present
    as remitted text (H1_G8) in the current context, do
    not present freshly created text (H1_G8) as the
    original rationale. Omit the rationale or label it
    as newly derived in the current context.
H1_R4_W1. Freshly created text is reconstruction, not
    remission. Labelling preserves the distinction
    between carried-forward evidence and new derivation.

H1_R5. Use extremely dense, niche, technical, and
    precise terminology (H1_G9) in recorded rationale.
    Where a defined term plus glossary entry carries
    the same meaning in fewer decoded tokens than an
    expanded explanatory sentence, emit the term plus
    glossary entry, not the sentence.
H1_R5_W1. In a non-looped transformer (H1_G10), most
    rationale is lost after each decoded token (H1_A3),
    so a whole explanatory sentence cannot be assembled
    within one generation step (H1_G1). Dense
    terminology (H1_G9) increases meaning retained per
    decoded token. Combining H1_R1 to H1_R6 as
    information-preserving steps (H1_G11) retains more
    meaning; residual loss remains (H1_G11_S2).

H1_R6. Where recorded rationale (H1_G3) has no suitable
    place in a comment, docstring, or document attached
    to the relevant code element (H1_G5), emit the
    rationale directly in context, in the action log.
H1_R6_S1. If no suitable file location for the rationale
    is already present in current context (H1_G8), do
    not search for one. Absence from current context is
    sufficient condition for the action log; searching
    issues further generation steps and tool calls,
    increasing token distance (H1_G4) and losing further
    rationale per H1_A3.
H1_R6_W1. Rationale emitted in context is decoded text
    (H1_G2) and remains remitted text (H1_G8) for later
    generation steps, subject to context compaction
    (H1_G8_S1). Absence of a neat file location does not
    remove the requirement to emit rationale before
    token distance increases; the action log is the
    next available emitted-text location.
