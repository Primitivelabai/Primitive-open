# Primitive Genesis seed

A public starting map for the Primitive tool family, with a dependency-free catalog checker.

**Status: catalog and validation tool.** The distributed runtime and product integrations are not shipped by this folder. Existing public work is linked at an immutable revision; missing implementation sources are explicitly marked.

## Try it

Node.js 20 or newer. No install, account, key or network required.

```sh
cd genesis
node --test
node seed.mjs
```

The command validates the catalog structure, source-pin syntax and dependency graph, then prints a dependency order and pending components. It does not download the source or establish its correctness. Exit 0 means the catalog is valid, not that a runtime is ready. The report always says `runtimeReady: false` for this seed.

## Component map

| Component | Purpose | Current publication state |
| --- | --- | --- |
| [agentproof](../agentproof) | Agent skills and reproducible evaluation cases | Existing public reference; standalone packaging proposed |
| primitive-replay | Show incremental computation beside an exact baseline | Proposed release |
| primitive-handoff | Carry project state between agents with provenance | Proposed release |
| labs | Holon extension for experiments, run controls and evidence review | Exact extension integration source required |
| keys | Holon extension for Pass-brokered credential use and scoped connections | Exact extension integration source required; no secrets in this repository |
| paper | Holon extension for shared documents and artefacts using the existing Paper application | Exact extension integration source required |
| restills-runtime | Execution placement, bounded jobs, cancellation and receipts | Exact implementation source required |
| taste-lab | Inspectable, editable personal design preferences | Exact implementation source required |
| distributed-holon-ohio | Compose workers and independently check their evidence | Proposed integration; [public Ohio research](../research/ohio-weighted-quotients-2026-11-17) is a reference |

**Holon extensions are Keys, Labs and Paper.** Restills is the execution runtime; taste-lab is personalisation; the distributed holon/Ohio work composes the system. These are general application extensions, not a browser-extension project. The pending source is the exact holon integration, not a claim that the underlying Paper or Pass application is absent.

These are release units, not a replacement identity model. Existing applications retain their own records, grants and execution authority. A catalog entry never grants permission.

## First distributed demonstration to build

1. Enrol two explicitly selected local workers through the existing identity/runtime interfaces.
2. Submit a small fixed workload with a bounded lifetime, concurrency and zero external spend.
3. Divide it between the workers; produce result receipts tied to the same input and code revision.
4. Compare the combined result against an independently implemented serial reference.
5. Kill a worker, retry an operation, send a stale result and revoke a child; show reconciliation and refusal without duplicate effects.
6. Move to two machines only after the local acceptance run, with authenticated transport, leases and fencing implemented and tested.

Ohio checks results and provenance. Pass and the existing authority system control permission. Similar outputs, a hash match or a successful lab experiment cannot grant access.

## Adding a real component

Locate its actual repository/branch, inspect its licence and files, pin a revision, and preserve its original owner. Use a clean release tree with code, a runnable example, meaningful tests and clear installation instructions. Keep personal profiles, vault exports, provider credentials and private conversation material out of it. Publish each component's actual limitations and tests.

The catalog currently accepts `reference`, `source-required` and `proposed`. It deliberately has no `ready` state: runtime qualification belongs to the actual release process. The source URL allowlist is a syntactic check, not proof a repository is public. Inspect visibility before adding a reference.

Apache-2.0, as in the parent repository.
