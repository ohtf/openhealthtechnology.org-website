---
description: Turva, an open-source clinical safety platform that OHTF delivers for NHS organisations as a partner project.
---

# Turva

Turva is an open-source platform for managing clinical safety evidence: hazards, risk assessments, mitigations and safety cases, with an audit trail that can withstand regulatory scrutiny. It is built for Clinical Safety Officers and the development and deployment teams they work with in NHS and NHS-adjacent organisations, and supports the DCB0129 and DCB0160 processes.

Turva is an OHTF **partner project**. The Turva team owns and governs it, and its code lives in the team's own repository rather than under github.com/ohtf. OHTF works with the team to deliver Turva for NHS organisations, and is currently delivering it for an NHS GP federation to run on its own infrastructure.

[Turva website](https://turva.org){ .md-button .md-button--primary } [Documentation](https://turva-uk.github.io/turva/){ .md-button } [Source code](https://github.com/turva-uk/turva){ .md-button }

## Safety evidence as structured, versioned data

Clinical risk management usually runs on Word documents, spreadsheets and email threads, with no reliable version history and no record of who decided what, or when. Turva keeps each Clinical Safety Management File as its own Git repository, so the commit history is the audit trail. The web application performs the Git operations, so a Clinical Safety Officer never has to see a commit.

- **Risk is derived, not chosen.** A hazard's risk level is calculated from its severity and likelihood.
- **Attributable and timestamped.** Every change records who made it and when.
- **Safety cases from the evidence.** Turva generates the safety case document from the evidence it holds.
- **Self-hosted.** Organisations can run Turva on their own infrastructure.

Turva does not make clinical decisions, does not process patient data, and does not replace a Clinical Safety Officer or certify that a system is safe. It helps a Clinical Safety Officer build and evidence that argument; the accountability stays with them.

## Key facts

| | |
| --- | --- |
| Status | Partner project: owned and governed by the Turva team, delivered with OHTF |
| Maturity | Pre-release, under active development. Not yet suitable for a safety case an organisation will rely on. |
| Licence | AGPL-3.0 |
| Clinical safety owner | Not yet named; recorded as a known gap to close before release |
| Medical device | Not clinical decision support and processes no patient data; no formal assessment recorded |
| Clinical safety documentation | [`SAFETY.md`](https://github.com/turva-uk/turva/blob/main/SAFETY.md), with a draft hazard log not yet reviewed by a Clinical Safety Officer |
| Source | [github.com/turva-uk/turva](https://github.com/turva-uk/turva) |

Why is all this public? See [why we publish so much](../transparency/why-we-publish.md).

## Core team

The Turva team:

- [Dr Mark Bailey](../about/advisers.md)
- [Dr Marcus Baw](../about/advisers.md)
- [Nadia Kuftinoff Baw](../about/advisers.md)
- [Dr Grant Vallance](../about/advisers.md)

## Get involved

To use Turva in your organisation, or to have OHTF deliver and support it, [contact us](../contact.md). Report problems or suggest improvements as [issues on the Turva repository](https://github.com/turva-uk/turva/issues).
