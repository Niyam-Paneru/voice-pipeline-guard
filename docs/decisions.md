# Decisions

## Unknown timing is not a pass

A stage that never reports completion yields `INCOMPLETE`, not “probably okay.”

## Metrics declare metadata fields only

The log object has no transcript, answer-text, or audio-bytes field. Its annotations describe numeric and boolean values, but Python does not enforce those annotations at runtime. Callers must still validate inputs; this is a small telemetry schema, not a content sanitizer.

## WAV-only is deliberate

This proof is about the boundary, not codec coverage. Supporting every media format would make the public example larger while making the rule harder to see.

## Reject with a specific reason

“Invalid audio” is not useful enough for operators or tests.

> In realtime systems, “eventually correct” can still be wrong.
