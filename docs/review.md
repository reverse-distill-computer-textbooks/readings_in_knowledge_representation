# Cross-reading review

## Name the representation contract

A museum links a portrait to an artist. In one catalog the link means “painted by”; in another it means “depicts.” A successful graph lookup is not a correct answer if the relation was never specified. Compare [reading 11](11.md) and [reading 14](14.md), then write the direction and quantifier for each intended relation.

## Say when a conclusion can change

A room is normally unlocked during opening hours. A narrower rule says training rooms are normally locked. A different rule for accessible rooms says normally unlocked. If a room satisfies both narrower types and neither type dominates, this guide’s inheritance policy reports conflict. An alternative formalism might represent multiple extensions rather than pick one answer. Compare [reading 17](17.md) and [reading 23](23.md).

## Separate model from search

If an inference engine refuses to consider a rule because of a budget, the result “not derived” conveys something about the run. An explicit countermodel conveys something about the logic. Compare [reading 4](04.md) with [reading 19](19.md).

## Make change explicit

If moving a kit changes its shelf, should the identifier change too? The action needs a contract: the shelf changes, the identifier persists, and any event that actually updates the identifier is outside this step's specified effects. Compare the commonsense modeling questions in [reading 28](28.md) with the temporal relations in [reading 30](30.md).
