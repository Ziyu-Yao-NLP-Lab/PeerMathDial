# PeerMathDial Dataset Card

## Dataset Summary

PeerMathDial is an anonymized classroom dialogue corpus for studying
peer-to-peer collaborative mathematical problem solving. It contains
speaker-labeled dialogue turns, task metadata, survey-linked anonymous student
profiles, and fine-grained action annotations.

## Data Scope

- 55 transcript sessions
- 7 collaborative mathematics tasks
- 6,406 speaker-labeled utterance turns
- 74,197 whitespace-split words in the public release
- 137 anonymous speaker IDs
- 27 anonymous students with both survey responses and matched dialogue history
- 20 action categories

## Tasks

The release includes cleaned task descriptions for:

- Baker's Cake
- Ice Cream
- Znorlian
- 1--100
- 1001 Pennies
- Tax Collector
- Traffic Jam

The task descriptions are reconstructed public-safe problem statements from the
available transcripts. They should be treated as dataset documentation rather
than verbatim copies of original classroom handouts.

## Intended Uses

- Educational dialogue analysis
- Peer collaboration modeling
- Fine-grained discourse action classification
- Student profile and survey-aligned behavior analysis
- Qualitative or mixed-methods classroom research

## Out-of-Scope Uses

- Re-identification of participants or sites
- High-stakes evaluation of individual students or teachers
- Commercial deployment without explicit permission
- Claims about all mathematics classrooms without appropriate external validation

## Privacy

The public release removes local file paths, raw speaker names, raw-name mapping
files, and source transcript filenames. Speaker IDs are anonymous and no mapping
from anonymous IDs to original names is included. Dialogue text and annotation
explanations receive a second-pass scrub for known residual names and teacher
titles. See `data/privacy_audit.json` and `docs/privacy_audit.md`.

## Known Limitations

- `turn_id` is a transcript utterance segment, not a sentence boundary.
- Some task statements are reconstructed from spoken instructions rather than
  original worksheet files.
- Audio/video and original raw transcripts are not part of this release.

