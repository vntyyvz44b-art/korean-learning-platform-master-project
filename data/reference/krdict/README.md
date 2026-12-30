# 한국어기초사전 examples and beginner/intermediate words

- `examples.tsv.gz`: 220,849 example sentences and dialogues. Columns: entry id, headword, type (문장 sentence, 대화 dialogue), text. Turns are separated by ` / `.
- `words.jsonl.gz`: 12,171 senses of 초급 and 중급 words, with standard pronunciation, Korean definition and English gloss.

Source: 국립국어원 한국어기초사전 (National Institute of Korean Language), August 2019 export, via https://github.com/spellcheck-ko/korean-dict-nikl-krdict. Extracted by `tools/build_corpus.py`.

**Licence: CC BY-SA 2.0 KR** (https://creativecommons.org/licenses/by-sa/2.0/kr/). Credit the source, and share adapted text under the same licence. Unit content built from it is therefore CC BY-SA too.

**Do not use the dictionary's audio.** The mirror's author reports being told by the institute that the sound files may not be redistributed.

Known flaws: a few typos (entry 73966 `뜻이예요`, 61190 `친구과`), some dated or gendered social language, and no English translation of examples.
