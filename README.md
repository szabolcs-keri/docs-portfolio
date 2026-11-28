# Documentation portfolio: verified developer docs

Independent documentation samples by Szabolcs Kéri. **Not paid client work**, and not affiliated with or endorsed by the upstream projects. Each sample documents a real open-source library (MIT-licensed) and ships with a **verification log** showing what was executed, what was read from code, and what remains an assumption.

| Sample | What it shows | Verification |
|---|---|---|
| [sample-a-xmltodict](sample-a-xmltodict/) | Docs accuracy audit (15 places where docs and code disagree), complete parameter reference, install guide, contributor setup | Upstream tests 134/134; `examples/docs_check.py` 34/34 (CPython 3.13, Windows 10) |
| [sample-b-scule](sample-b-scule/) | Complete API reference, getting started, contributor onboarding with troubleshooting | `examples/docs-check.mjs` 88/88; upstream tests 75/75 with type checking (Node 26, Windows 10) |

PDF versions: [pdf/](pdf/).

Upstream contribution from the audit: [martinblech/xmltodict#442](https://github.com/martinblech/xmltodict/pull/442).

## How these were made
Drafted with AI assistance (Claude, by Anthropic). Every command, parameter and example was checked against the upstream source at a pinned commit, and executed where feasible. The documentation text is original; upstream code remains © its authors under the MIT License (see each sample's NOTICE.md).

## Services
README and quickstart, API/CLI reference built from source, developer onboarding, and docs accuracy audits, each delivered with a verification log. Contact via Malt or Contra.


## The method as a kit
The tools and templates behind these samples (Markdown doctest runner, Python/JS check harnesses, verification-log and audit templates, AI-agent prompts) are available as a paid kit: [Docs That Run](https://fairgambler.gumroad.com/l/docs-that-run).
