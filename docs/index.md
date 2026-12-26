---
template: home.html
title: Open Health Technology Foundation
description: A neutral, long-term home for open-source health technology.
hide:
  - toc
  - footer
hero:
  title: A neutral, long-term home for open-source health software
  lead: >-
    OHTF stewards the open-source software that health care builds on:
    clinical terminology, NHS Number libraries, clinical calculators and
    observation charts. Open code, named maintainers, and an
    organisation that outlasts any one employer.
  # The first action is the primary button, the second a secondary button,
  # and any others plain text links.
  actions:
    - label: See the projects
      link: projects/
    - label: Talk to us
      link: contact/
    - label: Why OHTF exists
      link: about/why-ohtf/
  # Real output from Foundation Projects, one per tab; a random tab opens on
  # each visit. Copy each from the project page's "In action" section, never
  # mock it up. A tab has either `lines` (a terminal; `alt` describes it) or
  # an `image` (`src`, `alt`, `width`, `height`).
  showcase:
    - project: NHS Number
      page: projects/nhs-number/
      caption: Validating NHS Numbers with the nhs-number Python package.
      alt: "A terminal session installing the nhs-number Python library and validating two NHS Numbers: the first returns True and the second False."
      lines:
        - prompt: "$"
          input: "pip install nhs-number"
        - prompt: ">>>"
          input: "import nhs_number"
        - prompt: ">>>"
          input: "nhs_number.is_valid(\"943 476 5919\")"
        - output: "True"
        - prompt: ">>>"
          input: "nhs_number.is_valid(\"1234567890\")"
        - output: "False"
    - project: clincalc
      page: projects/clincalc/
      caption: A CURB-65 score from clincalc, which cites Lim et al., Thorax 2003. Illustrative values, not patient data.
      alt: "A Python session calculating a CURB-65 pneumonia severity score with clincalc for a 72-year-old with a respiratory rate of 32 and a blood pressure of 85 over 55. The result is 4."
      lines:
        - prompt: ">>>"
          input: "import clincalc"
        - prompt: ">>>"
          input: "r = clincalc.calculate(\"curb65\", {"
        - prompt: "..."
          input: "  \"confusion\": False, \"urea_mmol_l\": 8,"
        - prompt: "..."
          input: "  \"respiratory_rate\": 32, \"age\": 72,"
        - prompt: "..."
          input: "  \"systolic_bp\": 85, \"diastolic_bp\": 55})"
        - prompt: ">>>"
          input: "r[\"result\"]"
        - output: "4"
    - project: Digital PEWS
      page: projects/digital-pews/
      caption: The Digital PEWS chart, showing demonstration data for a deteriorating child.
      image:
        src: assets/projects/digital-pews-chart.png
        alt: "The Digital PEWS observation chart for a child aged 5 to 12. A red banner reads Emergency, PEWS 19, call 2222 immediately, above respiratory rate and oxygen saturation plotted against colour-coded scoring bands."
        width: 1084
        height: 945
    - project: oct
      page: projects/oct/
      caption: A concept from oct, Open Clinical Terminology. Identifiers are short and safe to say aloud.
      alt: "An oct concept: identifier r9j3jq, description Delusions of grandeur, in British English."
      lines:
        - output: "Identifier:   r9j3jq"
        - output: "Description:  Delusions of grandeur   (en-GB)"
# The band under the hero. The faces and the count come from the Advisory
# Board page's front matter (docs/about/advisers.md); {count} in `board` is
# replaced by the number of people on it.
trust:
  board: "An Advisory Board of {count} clinicians, technologists and specialists, chaired by Prof Joe McDonald."
  board_link: about/advisers/
  facts:
    - title: A community interest company
      text: Open Health Technology CIC, registered in England and Wales, company number 17544421.
      link: transparency/
      link_text: Our documents
    - title: Open for good
      text: Our Articles entrench the promise that a Foundation Project can never be closed.
      link: governance/open-source-commitment/
      link_text: The commitment
    - title: Clinical safety in the open
      text: Every Foundation Project states its Clinical Safety Officer, medical device position and safety documentation.
      link: transparency/why-we-publish/
      link_text: Why we publish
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

## Projects

<div class="ohtf-stack ohtf-projects" markdown>

### Foundation Projects

You can explore the code and join the development of these projects at [github.com/ohtf](https://github.com/ohtf).

| Project | What it does |
| --- | --- |
| [`oct` - Open Clinical Terminology](projects/oct.md) | Gives each clinical concept a short, permanent code. Clinicians can describe the same diagnosis in different languages while their records share one identifier. |
| [NHS Number](projects/nhs-number.md) | Checks NHS Numbers in Python, JavaScript and Java. The Python library can also generate synthetic numbers so developers can test a form without using patient data. |
| [clincalc](projects/clincalc.md) | Calculates clinical scores such as CURB-65 for pneumonia. You can trace each rule back to the original paper and see how the calculator performs on published examples. |
| [Digital PEWS](projects/digital-pews.md) | Turns a child's observations into a National Paediatric Early Warning System chart inside the electronic patient record. The demo shows how breathing rate and oxygen levels change over 24 hours. |
| [SAFETY.md](projects/safety-md.md) | Gives software teams a template for keeping clinical safety notes alongside the code. A developer and a Clinical Safety Officer can review a feature and its safety implications in the same pull request. |

### Partner project

The Turva team owns and governs the project. OHTF works with the team to deliver it for NHS organisations.

| Project | What it does |
| --- | --- |
| [Turva](projects/turva.md) | Helps Clinical Safety Officers build a safety case from their team's evidence. Turva records who changed each assessment and when, then generates the document from those records. |

### Candidates

Public projects going through [onboarding](projects/bring-a-project.md), still governed by their original home.

| Project | What it does |
| --- | --- |
| [sct](projects/candidates.md#sct) | Turns a release of SNOMED CT, the clinical terminology the NHS uses, into a database you can search on your laptop. You can build a list of codes without running a terminology server. |
| [GitEHR](projects/candidates.md#gitehr) | Stores an electronic health record as files in Git, the same tool developers use to track changes to software. Contributors can work offline and see who changed what in the record. |

</div>

[See all projects](projects/index.md){ .md-button }

<div class="ohtf-panel ohtf-split" markdown>

<div markdown>

## Hosting, support and custodianship

Some health organisations need more than code: a hosted API, an assured deployment, support with a named contact, or training for their team. OHTF provides these as paid services, and the income pays for maintenance while the code stays open.

Funding software that has to outlive its grant? We can quote for long-term custodianship, so maintenance is in the bid from the start.

[About OHTF services](services/index.md){ .md-button .md-button--primary } [Talk to us](contact.md){ .md-button }

</div>

<div markdown>

- [Development](services/index.md#development)
- [Hosted services](services/index.md#hosted-services)
- [Support](services/index.md#support)
- [Implementation](services/index.md#implementation)
- [Training](services/index.md#training)
- [Custodianship](services/index.md#custodianship)

</div>

</div>

<div class="ohtf-split ohtf-join" markdown>

<div markdown>

## Bring a project

OHTF accepts open-source projects that pass four tests.

<dl class="ohtf-tests" markdown>
<dt>Vendor-neutral</dt>
<dd>Useful across products, organisations and countries, not tied to one vendor or one national architecture.</dd>
<dt>Built for implementers</dt>
<dd>Working code for developers and clinicians, rather than policy papers or standards artefacts.</dd>
<dt>Open and maintained</dt>
<dd>Published under an open licence with named maintainers, a security contact and a clear lifecycle status.</dd>
<dt>Worth keeping</dt>
<dd>Software the health system would find costly and risky to lose, or to keep reinventing.</dd>
</dl>

</div>

<div markdown>

<h3 class="ohtf-join__steps-heading">How a project joins</h3>

<ol class="ohtf-steps" markdown>
<li markdown>**Propose it.** Open a discussion describing the project, its users and who maintains it. [How to propose a project](projects/bring-a-project.md).</li>
<li markdown>**Name the maintainers.** At least one named maintainer, a contribution path and a security contact.</li>
<li markdown>**Adopt the basics.** An open licence, the [code of conduct](community/code-of-conduct.md), a [security policy](community/security.md), and [DCO sign-off](community/dco.md): a line on each contribution confirming the contributor has the right to give it.</li>
<li markdown>**Move it under OHTF.** The repository transfers to [github.com/ohtf](https://github.com/ohtf) and the old address redirects. If a maintainer steps back, the project carries on, and the [open-source commitment](governance/open-source-commitment.md) means it can never be closed.</li>
</ol>

</div>

</div>

<div class="ohtf-closing" markdown>

## Talk to us

Bringing a project, planning a deployment, or writing maintenance into a grant? Email us.

[hello@openhealthtechnology.org](mailto:hello@openhealthtechnology.org){ .md-button .md-button--primary } [Other ways to reach us](contact.md){ .md-button }

<h3 class="ohtf-closing__subhead">Other ways to get involved</h3>

- **Use the projects** and report what breaks. Issues on GitHub are the fastest route.
- **Contribute code or documentation.** Start with [contributing to OHTF projects](community/index.md).
- **Follow the news** on the mailing list, which runs on the [Open Health Hub forum](https://forum.openhealthtechnology.org/t/open-health-technology-foundation-cic-start-here-join-the-mailing-list/3094).

</div>
