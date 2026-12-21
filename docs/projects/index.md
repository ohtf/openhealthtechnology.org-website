---
description: Foundation Projects, candidate projects and experimental projects at the Open Health Technology Foundation.
---

# Projects

**Foundation Projects** live at [github.com/ohtf](https://github.com/ohtf), with named maintainers and OHTF's [governance](../governance/index.md). **[Candidate projects](candidates.md)** are public, open-source projects going through [onboarding](bring-a-project.md); until they join, each is governed by its original home. When a project joins, its repository transfers to github.com/ohtf and the old address redirects. **Partner projects** are open-source projects owned and governed elsewhere that OHTF works with and delivers for customers. **Experimental projects** are owned by OHTF but at an early, exploratory stage, ready for feedback, iteration, learning and research rather than production use.

Each project's stage is defined in the [project lifecycle](../governance/project-lifecycle.md). Every Foundation Project is currently **Incubating**: accepted and moving under OHTF, with interfaces and processes that may still change. Incubating says nothing about clinical readiness: each project page's Key facts say whether it is ready for clinical use. Each Foundation Project has its own page with key facts, including its clinical safety and medical device position; see [why we publish so much](../transparency/why-we-publish.md).

## Foundation Projects

### `oct` - Open Clinical Terminology

<span class="ohtf-tag">Incubating</span> Not yet ready for clinical systems.

An open, community-owned clinical terminology, developed clean-room from contributions by clinicians, developers and others. `oct` defines concept identifiers and internationalised descriptions; hierarchies are left to separate ontologies that reference `oct` identifiers.

[Project page and key facts](oct.md) · [Website](https://openterminology.org/) · [Source](https://github.com/ohtf/oct)

### NHS Number

<span class="ohtf-tag">Incubating</span>

Libraries that validate and normalise NHS Numbers, including the Scottish CHI and Northern Irish H&C ranges, with region checks: the `nhs-number` Python package, which also formats and generates numbers, `@ohtf/nhs-number-js` for JavaScript and TypeScript, and a prototype Java library. All three are tested against the same language-agnostic set of test vectors, which any port to another language can use to prove it gives the same answers.

[Project page and key facts](nhs-number.md) · [Python documentation](https://ohtf.github.io/nhs-number-py/) · [Python source](https://github.com/ohtf/nhs-number-py) · [PyPI](https://pypi.org/project/nhs-number/) · [JavaScript source](https://github.com/ohtf/nhs-number-js) · [npm](https://www.npmjs.com/package/@ohtf/nhs-number-js) · [Java source](https://github.com/ohtf/nhs-number-java)

### clincalc

<span class="ohtf-tag">Incubating</span> Not a finished medical device.

Open, community-auditable clinical calculators. A single Rust engine computes every score, and every surface (command line, Python package, MCP tool, REST API, desktop and web interfaces) is driven from it, so a result is identical wherever it appears. Each calculator cites primary literature, is tested against published vectors and records its licence. It is published for software development, research, education and evaluation, not for making decisions about an individual patient's care on its own.

[Project page and key facts](clincalc.md) · [Documentation](https://ohtf.github.io/clincalc/) · [Source](https://github.com/ohtf/clincalc)

### Digital PEWS

<span class="ohtf-tag">Incubating</span> Not approved for direct patient care.

A charting and scoring component for the NHS National Paediatric Early Warning System (NPEWS) observation chart, built in plain HTML, CSS and JavaScript with no framework or build step, and integrating with electronic patient records through SMART on FHIR. It is a bounded component for a wider clinical system, not a complete EPR workflow. OHTF continues the project independently following the Royal College of Paediatrics and Child Health's indefinite pause of its PEWS work; existing attribution is retained. No clinically approved release has been designated; its clinical safety status is set out in the project's [`SAFETY.md`](https://github.com/ohtf/digital-pews/blob/main/SAFETY.md).

[Project page and key facts](digital-pews.md) · [Demo](https://ohtf.github.io/digital-pews/demo) · [Source](https://github.com/ohtf/digital-pews)

### SAFETY.md

<span class="ohtf-tag">Incubating</span> Draft specification.

A repository-native convention for clinical safety documentation, with a specification, starter templates, crosswalks to NHS DCB0129 and DCB0160, and user-invoked agent skills. A root `SAFETY.md` puts the information reviewers, Clinical Safety Officers and tools need next to the code, issues and releases that affect patient safety. The specification is a draft.

[Project page and key facts](safety-md.md) · [Specification](https://github.com/ohtf/SAFETY.md/blob/main/spec/specification.md) · [Source](https://github.com/ohtf/SAFETY.md)

## Partner projects

### Turva

An open-source platform for managing clinical safety evidence: hazards, risk assessments, mitigations and safety cases, with a Git-based audit trail. Turva is owned and governed by the Turva team; OHTF delivers it for NHS organisations. It is pre-release and not yet suitable for a safety case an organisation will rely on.

[Project page and key facts](turva.md) · [Website](https://turva.org) · [Source](https://github.com/turva-uk/turva)

## Candidate projects

Public, open-source projects proposed or invited to join OHTF and going through onboarding: NHS Number for Rust, sct, GitEHR, anarchie, Medical Markdown and Clinicians Who Code: The Opinionated Handbook.

[See the candidate projects](candidates.md)

## Experimental projects

Projects owned by OHTF at an early, exploratory stage, whether they started inside OHTF or elsewhere, and not yet proposed as Foundation Projects. They are ready for feedback, iteration, learning and research, not for production or clinical use, and may change completely or stop.

### Green Book

<span class="ohtf-tag">Experimental</span>

A computable version of the UK routine childhood immunisation schedule, with an engine that evaluates a patient's FHIR vaccination history against it and reports whether they are up to date for their age. A proof of concept, not for clinical use.

[Project page and key facts](greenbook.md) · [Documentation](https://ohtf.github.io/greenbook/) · [Source](https://github.com/ohtf/greenbook)

### opengrowth

<span class="ohtf-tag">Experimental</span>

An open-source growth calculation engine for children: SDS, centiles and chart coordinates against the UK-WHO, WHO, CDC, Trisomy 21 and Turner syndrome references, with a command-line tool and an HTTP API compatible with the RCPCH Digital Growth Charts API. Not for clinical use.

[Project page and key facts](opengrowth.md) · [Documentation](https://ohtf.github.io/opengrowth/) · [Source](https://github.com/ohtf/opengrowth)

### Panic Button

<span class="ohtf-tag">Experimental</span>

An open-source, LAN-first staff panic alarm for GP practices and other small workplaces. Pre-alpha, and not yet suitable for use as a practice's panic alarm.

[Project page and key facts](panic-button.md) · [Source](https://github.com/ohtf/panic-button)

## Not listed here?

If you maintain open-source health software that needs a neutral, long-term home, see [bring a project](bring-a-project.md).

Looking for something worth building? [Awesome Missing NHS Things](../about/awesome-missing-nhs-things.md) lists the software, data and infrastructure that NHS and UK health and care work needs but doesn't have.
