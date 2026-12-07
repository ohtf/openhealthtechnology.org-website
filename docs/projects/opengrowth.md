---
description: opengrowth, an experimental open-source growth calculation engine for children, with a command-line tool and an HTTP API.
---

# opengrowth

opengrowth is an open-source growth calculation engine for children. It calculates standard deviation scores (SDS), centiles, centile bands and chart coordinates against the UK-WHO, WHO, CDC, Trisomy 21 and Turner syndrome growth references. One Rust program provides the library, a command-line tool and an HTTP API.

opengrowth is an experimental project: it is not for clinical use.

[Documentation](https://ohtf.github.io/opengrowth/){ .md-button .md-button--primary } [Source code](https://github.com/ohtf/opengrowth){ .md-button }

## One engine for every growth calculation

Calculating a child's centile correctly means choosing the right reference for their age and sex, correcting for prematurity, and handling the boundaries between references. Today that logic is spread across separate packages, servers and wrappers. opengrowth puts it in one engine and drives every surface from it, so a result is the same wherever it is calculated.

- **Compatible with existing integrations.** Its HTTP API is compatible with the RCPCH Digital Growth Charts API, so existing clients can call it without changes. It returns the same results as the RCPCH server for every captured request apart from a [documented list of differences](https://ohtf.github.io/opengrowth/differences/).
- **Local and dependency-free.** The command-line tool runs growth calculations on your own computer, for people and for AI agents, with nothing else to install.
- **Traceable.** Every table records its own provenance and terms, and every result can report the engine version and the checksum of each reference table it used.

opengrowth is an independent derivative of [`rcpchgrowth`](https://github.com/rcpch/rcpchgrowth-python), the growth engine published by the Royal College of Paediatrics and Child Health under AGPL-3.0-or-later. It is not an RCPCH project, and is not affiliated with or endorsed by RCPCH.

## Key facts

| | |
| --- | --- |
| Lifecycle status | [Experimental](../governance/project-lifecycle.md) |
| Current version | 0.1.0 |
| Maturity | Experimental. All six references work in the command-line tool and the HTTP API; the MCP server is not built. Not for clinical use. |
| Licence | Code: AGPL-3.0-or-later. Written content: CC BY-SA 4.0. The reference datasets carry their own terms, which take precedence. |
| Reference data | The UK90 reference, which UK-WHO depends on, is owned by UK Research and Innovation and is included for research and development only while a licence application is pending. |
| Maintainer | Dr Marcus Baw |
| Clinical Safety Officer | Dr Marcus Baw. The project is seeking an independent clinical reviewer, because the author and the Clinical Safety Officer are currently the same person. |
| Medical device | Intended as a Class I medical device in Great Britain under the UK MDR 2002, with Open Health Technology CIC as manufacturer. Not registered, and no declaration of conformity yet. |
| Clinical safety documentation | [`SAFETY.md`](https://github.com/ohtf/opengrowth/blob/main/SAFETY.md). No clinical review or hazard log entries yet. |
| Source | [github.com/ohtf/opengrowth](https://github.com/ohtf/opengrowth) |

Why is all this public? See [why we publish so much](../transparency/why-we-publish.md).

## Core team

The people who look after this project day to day:

- [Dr Marcus Baw](../about/advisers.md)

## Get involved

opengrowth needs a second maintainer and an independent clinical reviewer, such as a paediatrician or growth specialist. If you can help, [contact us](../contact.md) or open an [issue](https://github.com/ohtf/opengrowth/issues).
