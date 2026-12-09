---
description: Green Book, an experimental computable UK childhood immunisation schedule and an engine that evaluates a FHIR vaccination history against it.
---

# Green Book

Green Book is a computable version of the UK routine childhood immunisation schedule and an engine that evaluates a patient's FHIR vaccination history against it. It reports whether the patient is up to date for their age, which doses are missing, and whether every dose the schedule defines has been given.

Green Book is an experimental project: a proof of concept, not for clinical use.

[Documentation](https://ohtf.github.io/greenbook/){ .md-button .md-button--primary } [Try the demo](https://ohtf.github.io/greenbook/demo/){ .md-button } [Source code](https://github.com/ohtf/greenbook){ .md-button }

## One schedule, evaluated the same way everywhere

The UK schedule is published as PDFs in [chapter 11 of the Green Book](https://www.gov.uk/government/publications/immunisation-schedule-the-green-book-chapter-11). Every system that needs to know whether a child is up to date translates those PDFs into its own conditional logic, and has to change that logic each time the schedule changes. Every translation is another chance for a small logical error about which dose is due when.

Green Book replaces that logic with data and one evaluation engine:

- **A computable schedule.** Each schedule version is a TOML file with its source document and date, including historical schedules back to 2006, so a patient is judged against the rules that applied when they were vaccinated.
- **One deterministic answer.** Given a schedule, a product map and a FHIR R4 immunisation history, the engine returns the same report every time: up to date or behind for age, plus the status of each series.
- **Conformance-tested implementations.** A Rust reference implementation and a JavaScript implementation pass the same shared conformance suite, so they give identical answers. Implementations in other languages can join by running the same suite.

The longer-term aim is for immunisation experts to author schedule changes directly in this computable form, with the PDFs, websites and clinical systems all generated from it.

## In action

An 18-month-old who had their infant doses but missed every 12-month appointment, evaluated against the current UK schedule:

```console
$ greenbook evaluate rules/schedule-uk-2026-01-01.toml \
    rules/product-map-uk-snomed-dm.toml \
    conformance/fixtures/behind-for-age-toddler.json --evaluated-at 2026-04-29
Greenbook evaluation
====================
Patient:           toddler-1
DOB:               2024-10-29
Evaluated at:      2026-04-29
Schedule version:  2026-01-01
Up-to-date status: BEHIND_FOR_AGE
Fully vaccinated:  no (strict: every eligible series complete)

By series:
---------
  [COMPLETE   ] 6-in-1 (3/3 due, 3 total) - up to date
  [COMPLETE   ] Rotavirus (2/2 due, 2 total) - up to date
  [PARTIAL    ] MenB (2/3 due, 3 total) - BEHIND
  [PARTIAL    ] PCV (pneumococcal) (1/2 due, 2 total) - BEHIND
  [NONE       ] Hib/MenC booster (0/1 due, 1 total) - BEHIND
  [NONE       ] MMR (first dose) (0/1 due, 1 total) - BEHIND
```

Output from the Rust reference implementation, version 0.0.1, using one of the project's synthetic test patients. The individual doses listed under each series, and the teenage series not yet due, are omitted here.

## What it is not

- Not a clinical decision support tool. It does not recommend, prescribe or withhold any vaccine.
- Not deployed in any NHS setting or connected to any electronic patient record.
- Not a replacement for the published Green Book, which remains the authoritative schedule, or for clinical judgement.
- It does not check that the FHIR record it is given is correct or complete.

## Key facts

| | |
| --- | --- |
| Lifecycle status | [Experimental](../governance/project-lifecycle.md) |
| Current version | 0.0.1, unreleased |
| Maturity | Proof of concept. Not authorised for clinical use, and its results have not been independently validated against the published Green Book by a Clinical Safety Officer. |
| Licence | Code: AGPL-3.0-or-later. Written content: CC BY-SA 4.0. |
| Maintainer | Dr Marcus Baw |
| Clinical Safety Officer | Not appointed. Dr Marcus Baw is the safety owner for the proof of concept; a Clinical Safety Officer is required before any use in a clinical setting. |
| Medical device | Not considered a medical device for its current read-only research and demonstration purpose. Recorded by Marcus Baw on 7 December 2026, to be reassessed before any clinical use, integration or change of purpose. |
| Clinical safety documentation | [`SAFETY.md`](https://github.com/ohtf/greenbook/blob/main/SAFETY.md), with five open hazards |
| Standards | FHIR R4 Immunization, with products identified by SNOMED CT UK drug extension codes |
| Source | [github.com/ohtf/greenbook](https://github.com/ohtf/greenbook) |

Why is all this public? See [why we publish so much](../transparency/why-we-publish.md).

## Core team

The people who look after this project day to day:

- [Dr Marcus Baw](../about/advisers.md)

## Get involved

The specification, conformance suite and roadmap are in the [repository](https://github.com/ohtf/greenbook). Green Book particularly needs immunisation specialists to check its schedule files against the published Green Book, and developers to port the engine to other languages using the conformance suite. Report problems or suggest ideas as [issues](https://github.com/ohtf/greenbook/issues), or [contact us](../contact.md).
