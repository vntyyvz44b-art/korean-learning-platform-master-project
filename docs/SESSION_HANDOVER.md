# Session handover

Last updated 2026-12-30, session 1, second part.

## Done
- Phase 0 research, first pass, and educational design drafts.
- Learner's answers recorded: no reviewer, no spending, phone and tablet, pixel-game style for Korean World.
- Dictionary example pool built: 220,849 examples; 1,480 use only level 1 vocabulary and 5,329 more only up to level 2 (`data/reference/krdict`). Levels cover words, not grammar.
- Band 1 split into 12 units (`UNIT_PLAN.md`). Units 1 and 4 written in full (`content/units`).
- Placement planned and simulated (`PLACEMENT_PLAN.md`); 74 pattern questions written.
- Trial page for the pattern questions built and tested (`trial/`). The learner has the link; it is a private Claude artifact titled "Korean pattern check". Results are in its database, collection `runs`. **Never copy them into this repository.**
- Pattern practice page built (`practice/`): a private Claude artifact titled "Korean pattern practice", answers in its database, collection `sessions`. **Never copy them into this repository.** `flag` events are marks the learner disagrees with: check those first.
- Free voices tested; Supertonic 3 chosen for lesson lines (`spikes/free-voices`).
- `check_curriculum.py` and `check_units.py` both report 0 problems and catch deliberately added faults.

## Not done
- No application code beyond the trial and practice pages. This is deliberate.
- See `KNOWN_ISSUES.md`, above all numbers 1, 2 and 6.

## Waiting on the learner
- Their opinion of the two sample units.
- Which sample voices are clear and pleasant.

Cloud environment for this project: `korean-learning-platform`.

## Next steps, in order
1. Read the 2020 official notice (K1c); use its achievement standards for can-do statements.
2. Fill the tense-consonant gap in ear training: Commons, Zeroth-Korean (`spikes/ear-training-audio`). Choose a spoken-frequency source.
3. The learner has finished the pattern test and marking faults it exposed are fixed. Written practice is built. Next is the listening sitting, then write the other sittings from `blueprint.csv`.
4. Begin Phase 2, foundation, for phone and tablet.
