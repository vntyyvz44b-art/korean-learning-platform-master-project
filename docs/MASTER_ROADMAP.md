# Master roadmap

A phase ends when its criteria are met, not on a date.

**Change to the proposed order:** after design, build one thin slice that crosses every skill before building breadth. It tests the riskiest parts (answer checking, audio, content quality, whether it suits this learner) while changes are cheap.

| Phase | Deliver | Done when |
|---|---|---|
| **0 Research** (first pass done) | Research documents | ★ sources read; graph covers the standard's level 1–2 grammar (**done**); graded lists and dictionary licences settled (**done**); frequency and audio sources chosen |
| **1 Educational design** (drafted) | Learner model, map, placement, standards | A Korean teacher has reviewed the band 0–2 graph; two full sample units on paper; placement item plan |
| **2 Foundation** | Project skeleton, schemas, event store, export, automated checks | Installs on phone and computer, works offline, data survives export and re-import |
| **3a Korean tools** | Hangul, conjugator, sound rules, answer checking | Passes reviewed tables; at most 2% of valid answers wrongly rejected in a test set of 500+ |
| **3b Learning engine** | Evidence, mastery, scheduling, planner, placement logic | Simulated learners behave as specified |
| **4a Thin slice** | Placement sittings 1–3, one unit in all skills, 4/10/20-minute and silent sessions | Learner uses it for two weeks; problems fixed before expansion |
| **4b Beginner course** | Bands 0–1 complete, listening and speaking studios, placement 4–5, reader | All content reviewed by a Korean speaker; unseen-material check at 4 weeks |
| **5 Personalisation** | Error patterns, interventions, recommendations, progress portfolio | Targeted errors fall on unseen items |
| **6 Immersion** | Scripted dialogues, first Korean World scenes, text import, optional AI partner | Each scene needs Korean to finish; the core works with AI off |
| **7 Expansion** | Band 2, then 3 and beyond | Same review bar for each unit |
| **8 Hardening** | Accessibility, performance, security, usability | Audit issues closed |
| **9 Ongoing** | Review evidence, improve | Decisions updated each cycle |

Accessibility, privacy and content review apply in every phase, not just phase 8.

## Biggest risks

| Risk | Response |
|---|---|
| Unnatural or wrong Korean | Human reviewer; visible status; small volume |
| Good audio is scarce | Decide source before 4a; 2–4 voices are enough to start ear training |
| Right answers rejected | Variant sets, "I can't tell", tracked rate |
| Scope swallows quality | Thin slice first; Korean World waits |
| The app replaces real Korean | Hand over to real input early; report outside use |
