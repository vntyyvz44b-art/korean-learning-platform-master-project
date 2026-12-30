# Korean learning platform

Long-term project for one learner. Start with `docs/SESSION_HANDOVER.md`, then `docs/PROJECT_VISION.md` and `docs/MASTER_ROADMAP.md`.

## Rules
- Educational value and accuracy outrank speed and feature count. No placeholder features presented as working.
- Never invent sources. Every claim has an ID and access grade in `docs/SOURCES.md` (A read, B summary only, C unchecked).
- Never mark Korean content `reviewed`; only a qualified person can (`docs/CONTENT_STANDARDS.md`).
- Multiple choice cannot prove mastery. Skill channels never share credit (`docs/LEARNER_MODEL.md`).
- Do not treat Kiwi or an AI as the judge of learner answers (`docs/ARCHITECTURE.md`).
- No secrets in client code. No copied textbook or media content. No personal details about the learner in the repository.
- Record choices in `docs/DESIGN_DECISIONS.md`. Follow the phase order and its "done when".
- The learner is not asked technical questions; ask about preferences, cost, privacy and direction.

## Commands
- `python3 tools/check_curriculum.py`

## End of session
Update `CHANGELOG.md`, `KNOWN_ISSUES.md` and `SESSION_HANDOVER.md`, then commit.
