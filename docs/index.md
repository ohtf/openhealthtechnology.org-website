---
template: home.html
title: Open Health Technology Foundation
description: A neutral, long-term home for open-source health technology.
hide:
  - toc
hero:
  eyebrow: Open Health Technology Foundation
  title: A neutral, long-term home for open-source health software
  lead: >-
    OHTF stewards the open-source software that health care runs on:
    clinical terminology, NHS Number libraries, clinical calculators and
    observation charts. Open code, named maintainers, and an
    organisation that outlasts any one employer.
  actions:
    - label: See the projects
      link: projects/
    - label: Why OHTF exists
      link: about/why-ohtf/
    - label: Join the mailing list
      link: https://openhealthhub.org/t/open-health-technology-foundation-cic-start-here-join-the-mailing-list/3094
  code:
    alt: "A terminal session installing the nhs-number Python library and validating an NHS Number, which returns True."
    caption: "nhs-number, an OHTF Foundation Project."
    lines:
      - prompt: "$"
        input: "pip install nhs-number"
      - prompt: "$"
        input: "python"
      - prompt: ">>>"
        input: "import nhs_number"
      - prompt: ">>>"
        input: "nhs_number.is_valid(\"943 476 5919\")"
      - output: "True"
      - prompt: ">>>"
        input: "nhs_number.is_valid(\"1234567890\")"
      - output: "False"
---

<!-- The front-matter title is the share title used by overrides/main.html; this heading is the page's only visible H1, so md025 does not apply. -->

<!-- pyml disable md025 -->
# Open Health Technology Foundation
<!-- pyml enable md025 -->

<div class="ohtf-belief" markdown>

Software that health care depends on should be open, free from the control of any single vendor, and maintained in public. Public money should buy public code.

</div>

## The gap OHTF fills

Health technology has standards bodies, professional bodies, policy organisations and large general-purpose software foundations. None of them is a practical, health-specific home for the open-source software that working developers and clinicians actually depend on: libraries, terminology tools, clinical calculators and record systems. That software is too important to leave in someone's personal GitHub account, or in an employer's organisation that might disappear. [More on why OHTF exists](about/why-ohtf.md).

## What OHTF looks after

OHTF accepts open-source projects that meet four tests:

<div class="ohtf-criteria" markdown>

<dl markdown>
<dt>Vendor-neutral</dt>
<dd>Useful across products, organisations and countries, not tied to one vendor or one national architecture.</dd>
</dl>

<dl markdown>
<dt>Built for implementers</dt>
<dd>Working code for developers and clinicians, rather than policy papers or standards artefacts.</dd>
</dl>

<dl markdown>
<dt>Open and maintained</dt>
<dd>Published under an open licence with named maintainers, a security contact and a clear lifecycle status.</dd>
</dl>

<dl markdown>
<dt>Worth keeping</dt>
<dd>Software the health system would find costly and risky to lose, or to keep reinventing.</dd>
</dl>

</div>

## Projects

Foundation Projects are maintained under [github.com/ohtf](https://github.com/ohtf). Partner projects are owned elsewhere and delivered with OHTF. Candidate projects are public, in active development and going through [project onboarding](projects/bring-a-project.md).

| Project | What it does | Status |
| --- | --- | --- |
| [`oct` - Open Clinical Terminology](projects/oct.md) | An open, community-owned clinical terminology. | Foundation Project |
| [NHS Number](projects/nhs-number.md) | Validate and normalise NHS Numbers in Python, JavaScript and Java. | Foundation Project |
| [clincalc](projects/clincalc.md) | Open, auditable clinical calculators, each citing primary literature and tested against published vectors. | Foundation Project |
| [Digital PEWS](projects/digital-pews.md) | A charting and scoring component for the National Paediatric Early Warning System, with SMART on FHIR. | Foundation Project |
| [SAFETY.md](projects/safety-md.md) | A repository-native convention, templates and agent skills for clinical safety documentation. | Foundation Project |
| [Turva](projects/turva.md) | A clinical safety platform that keeps hazards, risk assessments and safety cases as versioned, auditable evidence. | Partner project |
| [sct](projects/candidates.md#sct) | A local-first SNOMED CT toolchain: from RF2 release to SQL, Parquet, Markdown and fast local queries. | Candidate |
| [GitEHR](projects/candidates.md#gitehr) | A decentralised, multi-contributor electronic health record that uses Git as its storage layer. | Candidate |

[See all projects](projects/index.md){ .md-button }

## How a project joins

<ol class="ohtf-steps" markdown>
<li markdown>**Propose it.** Open a discussion on GitHub describing the project, its users and who maintains it. [How to propose a project](projects/bring-a-project.md).</li>
<li markdown>**Name the maintainers.** Every Foundation Project needs at least one named maintainer, a contribution path and a security contact.</li>
<li markdown>**Adopt the basics.** An open licence, the [code of conduct](community/code-of-conduct.md), [DCO sign-off](community/dco.md) on contributions and a [security policy](community/security.md).</li>
<li markdown>**Move it under OHTF.** The repository transfers to [github.com/ohtf](https://github.com/ohtf), with OHTF holding domains and trademarks where that protects the project's neutrality.</li>
</ol>

## Hosting, support and training

Some health organisations need more than code: a hosted API, an assured deployment, support with a named contact, or training for their team. OHTF can provide these as paid services. The income pays for maintenance, and the underlying code stays open. [About OHTF services](services/index.md).

## Get involved

- **Join the mailing list** for news about OHTF and its projects. It runs on the [Open Health Hub forum](https://openhealthhub.org/t/open-health-technology-foundation-cic-start-here-join-the-mailing-list/3094), where you can sign up and follow announcements.
- **Use the projects** and report what breaks. Issues on GitHub are the fastest route.
- **Contribute code or documentation.** Start with [contributing to OHTF projects](community/index.md).
- **Bring a project** that needs a neutral, long-term home: [propose a project](projects/bring-a-project.md).
- **Talk to us** about partnership, hosting or support: [contact OHTF](contact.md).
