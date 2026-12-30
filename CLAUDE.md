# Korean learning platform

Long-term project for one learner. Start with `docs/SESSION_HANDOVER.md`, then `docs/PROJECT_VISION.md` and `docs/MASTER_ROADMAP.md`.

## Rules
- Educational value and accuracy outrank speed and feature count. No placeholder features presented as working.
- Never invent sources. Every claim has an ID and access grade in `docs/SOURCES.md` (A read, B summary only, C unchecked).
- No Korean speaker reviews this project. Build from attested sentences and cite the entry; never mark content `reviewed` (`docs/CONTENT_STANDARDS.md`).
- Nothing may cost the learner money: free tools, voices and hosting only.
- Design for phone and tablet, touch first. Korean World is original pixel art.
- Multiple choice cannot prove mastery. Skill channels never share credit (`docs/LEARNER_MODEL.md`).
- Do not treat Kiwi or an AI as the judge of learner answers (`docs/ARCHITECTURE.md`).
- No secrets in client code. No copied textbook or media content. No personal details about the learner in the repository.
- Record choices in `docs/DESIGN_DECISIONS.md`. Follow the phase order and its "done when".
- The learner is not asked technical questions; ask about preferences, cost, privacy and direction.

## Commands
- `python3 tools/check_curriculum.py`
- `python3 tools/simulate_placement.py`
- `python tools/build_trial.py` (needs `pyyaml`), then `node tools/test_trial.mjs` and `node tools/test_trial_page.cjs`
- `python tools/build_practice.py`, then `node tools/test_practice.mjs` and `node tools/test_practice_page.cjs`
- `python tools/check_units.py` (needs `pyyaml kiwipiepy==0.26.0`)
- `python tools/build_corpus.py <krdict xml folder> <out folder>` rebuilds the example pool (also needs `defusedxml`)

## End of session
Update `CHANGELOG.md`, `KNOWN_ISSUES.md` and `SESSION_HANDOVER.md`, then commit.
