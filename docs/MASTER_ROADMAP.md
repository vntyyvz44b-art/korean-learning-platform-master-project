# Master roadmap

A phase ends when its criteria are met, not on a date.

**Change to the proposed order:** after design, build one thin slice that crosses every skill before building breadth. It tests the riskiest parts (answer checking, audio, content quality, whether it suits this learner) while changes are cheap.

| Phase | Deliver | Done when |
|---|---|---|
| **0 Research** (first pass done) | Research documents | ★ sources read; graph covers the standard's level 1–2 grammar (**done**); graded lists and dictionary licences settled (**done**); frequency and audio sources chosen |
| **1 Educational design** (drafted) | Learner model, map, placement, standards | Band 0–2 graph matches the official standard (**done**); band 1 split into units (**done**); two sample units pass the evidence checks (**done**) and the learner has judged them; placement item plan (**done**) |
| **2 Foundation** | Project skeleton, schemas, event store, export, automated checks | Installs on phone and tablet, works offline, data survives export and re-import |
| **3a Korean tools** | Hangul, conjugator, sound rules, answer checking | Matches the dictionary's 33,799 listed inflected forms and their pronunciations, with every mismatch explained; at most 2% of valid answers wrongly rejected in a test set of 500+ |
| **3b Learning engine** | Evidence, mastery, scheduling, planner, placement logic | Simulated learners behave as specified |
| **4a Thin slice** | Placement sittings 0–4, one unit in all skills, 4/10/20-minute and silent sessions | Learner uses it for two weeks; problems fixed before expansion |
| **4b Beginner course** | Bands 0–1 complete, listening and speaking studios, placement sittings 5–6, reader | Every line has evidence (`CONTENT_STANDARDS.md`), at most a quarter `composed`; unseen-material check at 4 weeks |
| **5 Personalisation** | Error patterns, interventions, recommendations, progress portfolio | Targeted errors fall on unseen items |
| **6 Immersion** | Scripted dialogues, first Korean World scenes in pixel-art style, text import, AI partner only if a free, private option exists | Each scene needs Korean to finish; the core works with AI off |
| **7 Expansion** | Band 2, then 3 and beyond | Same evidence bar for each unit |
| **8 Hardening** | Accessibility, performance, security, usability | Audit issues closed |
| **9 Ongoing** | Review evidence, improve | Decisions updated each cycle |

Accessibility, privacy and content review apply in every phase, not just phase 8.

## Biggest risks

| Risk | Response |
|---|---|
| Unnatural or wrong Korean, with no reviewer | Attested sentences first; visible status; a report button on every line; small volume |
| Good free audio is scarce | Decide source before 4a. Ear training needs real recordings; synthetic voices only for lesson lines, and labelled |
| Right answers rejected | Variant sets, "I can't tell", tracked rate |
| Scope swallows quality | Thin slice first; Korean World waits |
| The app replaces real Korean | Hand over to real input early; report outside use |
