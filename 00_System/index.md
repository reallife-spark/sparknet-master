---
title: sparknet master-node — vault index
updated: 2026-10-18
---

# master-node vault index

The Master role's knowledge vault, in the numbered layout. Every legacy category
name at the role root (`concepts/`, `references/`, `_raw/`, …) is a symlink
into these directories — one file, two names. The rules are in [[alpha-admin]];
the charter is `AGENTS.md` at the role root.

Links on this page are wikilinks so they resolve whether the page is opened as
`00_System/index.md` or through the root `index.md` shim.

## Directories

| Dir | Holds |
|---|---|
| `00_System/` | governance: [[alpha-admin]], [[user]], `schema.yaml`, `secrets-index.json`, this index, `log.md` |
| `01_Inbox/` | capture-first intake — read-only until accepted |
| `02_Daily/` | dated entries and per-session memory (`YYYY-MM-DD.md`) |
| `03_Sources/` | external material and raw captures — immutable |
| `04_Evergreen/` | permanent atomic notes refined from sources |
| `05_Knowledge/` | the compiled wiki: `concepts/`, `entities/`, `skills/`, `synthesis/` |
| `06_Projects/` | per-project knowledge |
| `07_Archives/` | snapshots and superseded material |

## Commands

| Command | Does |
|---|---|
| `make provenance-verify` | per-note outcome + exit code (0 clean, 1 invalid, 2 stale) |
| `make user-init` | fill `user.md` once: keypair, 0600 private key, `.user.lock` |
| `make provenance-append` | the only way to build a ledger block |
| `make precommit` | `--strict` verification for the hook |
| `make wiki-preflight` | prove the wiki skills resolve *this* vault |
| `make help` | the full list |

## Where to start

- Why this role exists: [[MISSION]]
- The design contract and first-deployment expectations: [[INTENT]]
- The operating context loaded by every AI surface: [[CONTEXT]]
- Charter and guide: [[AGENTS|AGENTS.md]], [[USER_MANUAL|USER_MANUAL.md]], [[GLOSSARY|Glossary]].
- Session memory: `MEMORY.md`, then `02_Daily/<today>.md`.
- Work in flight: [[PLAN]] — `PLAN.md`'s `current:` names the step.
  `plans/MASTER_BUILD_PLAN.md` is a compatibility symlink. The Master is
  elected, not assumed: the election/signer arc is proven live (2026-10-07).
- Infrastructure administration: [[MASTER_ADMIN_PLAN]] — the admin
  federation (`admin-supervise`) ran live on the pair 2026-10-12; git, file
  share, NAT and the vector DB remain spec-only.
- The rules: [[alpha-admin]].
- The contract (single source of truth): `contracts/tracking-schema.json`.

## Role docs

- Control and identity: [[docs/master-control-plane|Master control plane]], [[docs/memory|Memory]], [[docs/registry-protocol|Registry protocol]], [[docs/role-transition|Role transition]], [[docs/signer-isolation|Signer isolation]], [[docs/share-ratification-live|Share ratification]], [[docs/unverifiable-claims|Unverifiable claims]], [[docs/killswitch-template|Killswitch template]].
- Agents: [[docs/agents/domain|Domain docs]], [[docs/agents/issue-tracker|Issue tracker]], [[docs/agents/triage-labels|Triage labels]].
- Decisions: [[docs/adr/README|Master ADRs]] ([[docs/adr/0001-local-markdown-issue-tracker|ADR 0001]]).
- Working trees: [[blockchain/README|Blockchain]], [[configs/identity/README|Identity config]], [[manifests/README|Manifests]], [[security/key-management|Key management]], [[systemd/README|systemd units]].
- Plans: [[plans/MASTER_ADMIN_PLAN|Master admin plan]], [[plans/GITHUB_PUSH_BLOCKER|GitHub push blocker]], [[plans/NOCTURNAL_BATCH_DESIGN|Nocturnal batch design]], [[plans/PAIR_REFORMATION_DESIGN|Pair reformation design]], [[plans/PHASE_VIABILITY_REPORT|Phase viability report]], [[plans/compliance-eu-ai-act|Compliance — EU AI Act]], [[plans/scenarios-and-boms|Scenarios and BOMs]], [[plans/Sparknet_Master_Architecture_Deployment_Summary|Architecture deployment summary]].
- Plan archive: [[plans/archive/MASTER_BUILD_PLAN_FULL_2026-10-30|Master build plan full]], [[plans/archive/Sparknet_Master_Architecture|Sparknet Master architecture]], [[plans/archive/Sparknet_Node_Template_Planning_2026-10-03|Node template planning]], [[plans/archive/TODO|TODO]], [[plans/archive/implementation-checklist|Implementation checklist]].
- Start template: `deployment/vault-template/` (kept outside link scanning because its placeholder pages share stems with the live vault).