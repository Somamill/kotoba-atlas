# Agent instructions

Kotoba Atlas is a Japanese dictionary data resource. Preserve schemas, source licenses, formats and intended definition languages.

<!-- connected-requirements:start -->
## Connected agent requirements and project design ownership

Before work, run `python3 .agent-tools/run.py requirements`; if approved shared requirements changed, run it with `--update`, review and commit the managed diff. Read `.agent-tools/requirements/AGENT_DEVELOPMENT.md`, `TOOL_CATALOG.md` and `.agent-tools/PROJECT_CONTEXT.md`, then the applicable local design/native/Store instructions. The updater downloads documentation/data only and must preserve local edits; no Actions or permanent service is introduced.

Agents working on this repo maintain PROJECT_CONTEXT.md and the actual design sources in the same PR when behavior, UI, tools, localization or acceptance constraints change. Use the strongest relevant compatible background tools, install/configure missing official tools when needed, exploit local hardware where useful, and verify actual output/quality. Do not run every tool unnecessarily or replace native/visual validation with a browser/compile check.

UI/release work must read `LOCALIZATION.md` and `LANGUAGES.json`: future system/per-app language defaults and twelve-language coverage are release requirements, not proof of implementation. Dictionary/media/learning content is separate. Store work also reads `APP_STORE_PLAYBOOK.md` and `TREND_RESEARCH.md`: refresh current cross-category/financial-vs-popularity evidence and keywords, and inspect continuous feature-card seams/standalone readability where used. Missing required coverage/evidence must be reported, not silently waived. Preserve existing owner authorization, privacy, project identity and Actions-off policy.
<!-- connected-requirements:end -->

## Open lexical quality backlog (owner-requested)

Before any dictionary-data, definition, lookup, or release-quality task, read [issue #24 — contemporary Japanese lexical quality](https://github.com/Somamill/kotoba-atlas/issues/24) and its [pinned audit evidence](https://github.com/Somamill/kotoba-atlas/blob/5627713f8522f1e08abc864359f0b7a7d3048d6c/docs/validation/contemporary-japanese-audit-2026-12-31.md). The issue tracks 21 individually verified remediation cases; use its unchecked items to prioritize relevant future work, first reproducing against the current artifact and checking licensed sources. Do not treat absent exact forms as automatic new headwords, add unverified definitions, or silently overwrite established senses. Keep the issue checklist current with implementation PRs and actual regression evidence (native EN/DE/JA and browser forms/senses, fallback, notices and hashes); leave unresolved items open. This is a standing project backlog, not authorization to change unrelated code, release new dictionaries, or enable Actions.
