---
pretty_name: PeerMathDial
language:
- en
task_categories:
- conversational
- text-classification
tags:
- education
- mathematics
- classroom-dialogue
- collaborative-learning
- discourse-analysis
license: other
---

# PeerMathDial: A Middle School Dialogue Dataset for Student Collaborative Math Problem Solving

This repository contains the PeerMathDial dataset published along with the following paper:

Murong Yue, Desmond Mcglone, Emily Slutz, Wenhan Lyu, Yixuan Zhang, Jennifer Suh, and Ziyu Yao. 2026. **PeerMathDial: A Middle School Dialogue Dataset for Student Collaborative Math Problem Solving.** In Proceedings of the 21st Workshop on Innovative Use of NLP for Building Educational Applications (BEA 2026), pages 668–684, San Diego, California, USA. Association for Computational Linguistics.

Link to paper: https://aclanthology.org/anthology-files/pdf/bea/2026.bea-1.47.pdf

If you find the dataset or our paper helpful, please cite us:
```
@inproceedings{yue-etal-2026-peermathdial,
    title = "{P}eer{M}ath{D}ial: A Middle School Dialogue Dataset for Student Collaborative Math Problem Solving",
    author = "Yue, Murong  and
      Mcglone, Desmond  and
      Slutz, Emily  and
      Lyu, Wenhan  and
      Zhang, Yixuan  and
      Suh, Jennifer  and
      Yao, Ziyu",
    editor = "Kochmar, Ekaterina  and
      Alhafni, Bashar  and
      Bann{\`o}, Stefano  and
      Bexte, Marie  and
      Burstein, Jill  and
      Horbach, Andrea  and
      Laarmann-Quante, Ronja  and
      Tack, Anais  and
      Yaneva, Victoria  and
      Yuan, Zheng",
    booktitle = "Proceedings of the 21st Workshop on Innovative Use of {NLP} for Building Educational Applications ({BEA} 2026)",
    month = jul,
    year = "2026",
    address = "San Diego, California, USA",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2026.bea-1.47/",
    doi = "10.18653/v1/2026.bea-1.47",
    pages = "668--684",
    ISBN = "979-8-89176-409-5"
}
```

## Dataset Summary

PeerMathDial is an anonymized classroom dialogue corpus for studying peer-to-peer
collaborative mathematical problem solving. The public release removes internal
source paths and raw-name mappings, uses anonymous speaker IDs, and applies a
second-pass text scrub to remove residual names and teacher titles.
It contains the
anonymized dialogue data, public-safe task descriptions, schema documentation,
and validation scripts. It does not contain original raw transcripts, audio,
video, raw survey spreadsheets, or name-mapping files.

The dataset was collected from a summer camp facing middle-schoolers supervised by the Institutional Review Board (IRB) of George Mason University. The work is part of the MathVC project (https://ziyu-yao-nlp-lab.github.io/MathVC-NSF.github.io/). Any questions related to this dataset and the paper should be directed to the contact authors: Ziyu Yao at ziyuyao-at-gmu-dot-edu and Murong Yue at myue-at-gmu-dot-edu.

## Files

- `data/conversations.jsonl`: main dialogue data. Each line is one anonymized classroom dialogue session with nested turns and turn-level action annotations.
- `data/students.jsonl`: main student metadata. Each line is one anonymized student with survey responses and participated session IDs.
- `data/turns.jsonl`: optional flattened turn-level view derived from `conversations.jsonl`.
- `data/action_taxonomy.json`: public action taxonomy with stage and action definitions.
- `data/checksums.sha256`: SHA-256 checksums for release data files.

Additional repository files:

- `tasks/`: public-safe descriptions of the seven math tasks.
- `docs/data_schema.md`: field-level schema documentation.
- `docs/privacy_audit.md`: privacy and anonymization notes.
- `scripts/validate_release.py`: pre-upload validation script.
