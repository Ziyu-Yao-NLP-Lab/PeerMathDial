# Privacy Audit

PeerMathDial was anonymized before the release files were added to this
repository.

The anonymization process used private internal files that are not included in
this repository, including the original survey roster, student profile files,
transcript speaker labels, and internal speaker/name mapping files. These files
were used to replace raw participant names and speaker labels with anonymous
identifiers such as `student_XXX`, `teacher_XXX`, and `unknown_XXX`.

The released dataset excludes:

- original transcript files;
- audio/video files;
- raw survey/profile files;
- raw-name mapping files;
- anonymization keys;
- local source paths;
- raw `.docx` and `.xlsx` files.

To verify anonymization, the released files were checked against a private
sensitive-name list built from the original roster, student profiles, and
internal mapping files. This check covered known participant full names, first
names, and raw speaker aliases. No known raw participant names or aliases were
found in the released files.

As an additional safeguard, the release was also reviewed with Microsoft
Presidio, an open-source PII detection framework, to flag possible name-like
mentions not covered by the private sensitive-name list. Residual name-like
tokens flagged by this secondary scan were reviewed in context and replaced with
generic placeholders.

The release was also checked for common leakage patterns, including teacher
title/name forms, email-like strings, phone-like strings, local filesystem
paths, transcript filenames, Otter links, raw mapping keys, and raw source
metadata fields.

The script in `scripts/validate_release.py` is a release-side sanity check. It
validates file structure, JSONL row counts, checksums, and obvious forbidden
patterns. It is not the original anonymization pipeline and cannot reproduce the
private raw-name audit without the non-released mapping/name files.

Before sharing access outside the project team, confirm that the repository
access policy and license match the applicable IRB and institutional
requirements.
