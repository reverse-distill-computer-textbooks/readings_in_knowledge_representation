# Start here

[Reading index](../CHAPTERS.md) · [1985 print contents](https://external.dandelon.com/download/attachments/dandelon/ids/DE004A66F4A4F9630709DC12579F90033DFEE.pdf) · [Cross-reading review](review.md)

![Vocabulary, consequence, and search answer different questions](../diagrams/inference-contract.svg)

## Why representations count as knowledge

When a collection of explicit statements changes how a program answers multiple queries, it is worth treating those statements as part of the program’s knowledge. Contrast that with a single hard-coded answer. Test the difference by changing one premise and predicting which answers should change.

## Where logic helps

A consequence relation separates what the premises warrant from what a particular implementation happens to derive. Even if a system uses graph links, frames, diagrams, or procedures, ask which transformations preserve intended meaning.

## Design choices to compare

Pick one object and one event. Use the object to test identity, inheritance and exceptions. Use the event to test time, change and persistence. Compare provability, usefulness and the cost of answering the question; a representation can be strong on one dimension and weak on another.

## Reading routes through the collection

Follow [readings 4](04.md), [19](19.md) and [24](24.md) to compare reasoning contracts; [readings 8](08.md) and [26](26.md) to contrast structural descriptions and diagrams; [readings 17](17.md), [23](23.md) and [30](30.md) for exceptions and time. These are optional routes; the index follows the 1985 print order.

## Defaults lab

Apply a narrow inheritance policy with a separate result for an unresolved clash. This is not a general default-logic interpreter. [Python](../examples/python/defaults.py) · [Rust](../examples/rust/defaults.rs)

## Frames lab

Apply explicit Boolean effects to one state and preserve unaffected features. This is an executable action contract, not a general solution to the frame problem. [Python](../examples/python/frames.py) · [Rust](../examples/rust/frames.rs)

[Lab commands](../labs/README.md)
