# Korean curriculum research

Source IDs refer to `SOURCES.md`.

## 1. The backbone: the Korean national standard

국제 통용 한국어 표준 교육과정 was developed in four stages between 2010 and 2017 (K1). A government notice followed in 2020 (K1c).

| Level | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---|---|---|---|---|---|---|
| Grammar items | 45 | 45 | 67 | 67 | 56 | 56 | 336 |
| Words | 735 | 1,100 | 1,655 | 2,200 | 2,365 | 2,580 | 10,635 |

It also lists 72 pronunciation items, including "real-world pronunciation" (현실 발음), and says pronunciation should be taught steadily from the start. It suggests 72 to 200 class hours per level. The full graded lists are in `data/reference`, free to use with attribution.

**Decision:** use it as the coverage checklist. Do not copy any textbook's order. K10 found that beginner textbooks share few grammar items, so there is no consensus sequence to inherit, and we can sequence by usefulness and dependency. Our bands 1–2 cover all 90 official level 1–2 items, checked automatically.

## 2. Programmes and textbooks

| Resource | Known | Access | What we take |
|---|---|---|---|
| Sogang Korean | Level 1 is 200 h: 100 speaking, 50 writing, 25 reading/speaking, 25 listening/speaking | B | Speaking gets the largest share |
| SNU Korean | Topic-based, integrated, spoken-focused; criticised for weak links between grammar points and mechanical activities | B | Explicit dependency graph; varied tasks |
| Korea Univ., KAIST | Level 1: introductions, ordering, shopping, phone, transport | B | Confirms the first task set |
| Sejong Korean / King Sejong Institute | Aligned to the national standard | C | To be checked |
| Yonsei, Ewha | Nothing usable found | – | Open |
| Korean Grammar in Use | Pattern-by-pattern reference comparing similar forms | C | Contrast sets such as -아서/-(으)니까 |
| Korean From Zero!, Go! Billy, Integrated Korean | English-supported | C | Clear English explanations early on |
| Talk To Me In Korean | About 30 lessons per level; grammar core; uneven courses | B | Conversational tone; tighter quality control |

Textbooks inform coverage only. No text, exercises or audio will be copied.

## 3. What is hard for English speakers

| Difficulty | Evidence | Response |
|---|---|---|
| ㄱ/ㅋ/ㄲ type contrasts. 평음 and 격음 overlap in aspiration timing (VOT); **pitch** separates them | K8, K9 | Teach the pitch cue explicitly, then train the ear with several voices |
| Sound changes: spelling differs from sound (한국말 → 한궁말). Learners split words at the wrong place | K7 | Listening spine from the start: written form, spoken form, dictation |
| 은/는 vs 이/가 | K3 | Taught through contexts (new information, contrast), never as "topic vs subject" alone. Often several answers are valid. |
| 이/가 vs 을/를, driven by English transitives: 커피**가** 좋다 but 커피**를** 좋아하다 | K4 | Learn the verb with its particle frame |
| Subject honorifics; errors persist to advanced level | K5 | Recycled at every level, never "completed" |
| Moving between 해요체 and 하십시오체; real use differs from class | K6 | Register is a dimension of every sentence, with switching tasks |
| Verb-final order, modifiers before nouns | C | Sentence-building from the verb outwards |
| Irregular conjugation (ㅂ, ㄷ, ㅅ, ㅎ, 르, ㅡ, ㄹ) | C | Rule plus speeded practice; checked by a deterministic conjugator |
| Dropped subjects and particles in speech | C | Taught as normal Korean, not as an exception |

## 4. Proficiency frameworks

- **TOPIK:** I covers levels 1–2 with listening and reading. II covers 3–6 and adds writing. Speaking is a separate test.
- **CEFR:** one Korean study maps TOPIK 1–6 onto A1–C2 (K14). We treat that as a rough guide. TOPIK I has no speaking or writing, so a TOPIK level cannot stand for a full CEFR level.
- **ACTFL (2024):** describes real-world performance in each skill. Closest to this project's goal, so it informs the can-do statements.

**Decision:** report a separate band for each skill, with "roughly comparable to" notes, never one combined level.

## 5. Time

The US State Department lists 2,200 class hours for Korean (K13), for full-time trainees aiming at professional proficiency, plus homework (C). This is not a forecast for one learner, but it sets honest expectations: advanced ability takes years, and at ten minutes a day the main effect is keeping what you have. The app should therefore move the learner into real Korean input as early as possible.

## 6. Sequencing principles

1. Sound and listening run beside everything, from the first session.
2. 해요체 first. 반말 recognition early, because messages from friends and idols use it. 반말 production once the social rules are clear. 합니다체 recognised early, produced later.
3. Teach chunks before analysis (`잘 먹겠습니다`), then link each to its grammar when that arrives.
4. Pronunciation and real-world reductions run through every band, as the standard recommends.
5. A concept opens when its prerequisites are *usable*, not perfect.
6. Contrasting forms are taught apart, then practised together.
7. Each unit ends with a task a Korean speaker would recognise as real.
8. English explanation fades by familiarity with the words used in the explanation, not by calendar.
