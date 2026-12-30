# Vive roadmap

**Start with the compiler and the libraries that have a caller.** Keep existing applications working on their pinned toolchains. Bring the next part of DefraDB across only after its reusable dependencies pass their own tests. ViveScript has its own schedule.

[Documentation](https://vive-code-lang.github.io/vive/) · [Project register](PROJECTS.md) · [All library plans](LIBRARIES.md) · [Take over on a new machine](HANDOFF.md)

## Where to start

| If you are working on… | Start with | What moves it forward |
| --- | --- | --- |
| Vive | [Surface and Core release plan](https://github.com/vive-code-lang/vive/blob/main/docs/surface-core-plan.md) | Pin a working compiler and requalify the migration and release clients. Do not advance every consumer’s pin at once. |
| A first library | [Wave 1](LIBRARIES.md#wave-1) | Pick a root and a real consumer. Build the smallest checked operation, a refusal case and a standalone client. |
| Desktop apps and forms | [Vive GUI](PROJECTS.md#vive-gui) · [Integration order](#vive-gui-integration-order) | Try the native editor or use one form from another language. Qualify each host separately; the toolkit does not have to wait for the Bay libraries. |
| Persistence | [SQLite](https://github.com/vive-code-lang/sqlite) → [store.vive](https://github.com/vive-code-lang/store.vive) | Prove cleanup, consistency and recovery before replacing any application storage path. |
| The database | [DefraDB integration order](#defradb-integration-order) | Keep the working port as the baseline. Compare one dependency-backed path with the same upstream version at a time. |
| Private development workspaces | [Bay in Vive](https://github.com/vive-code-lang/bay.vive/blob/main/PLAN.md) | Begin with read-only project inspection. Require a working process boundary and recovery before any writable launch. |
| Independent work | [ViveScript](PROJECTS.md#vivescript) · [skills](PROJECTS.md#skills) · [vivempeg](https://github.com/vive-code-lang/vivempeg) | Each has its own review or application work. None is a release prerequisite for the others. |

## Order of work

```mermaid
flowchart TD
  V[Vive: qualify a pinned build] --> R[Root libraries]
  V --> Q[SQLite reference client]
  V --> M[vivempeg regression fixtures]
  V --> G[Vive GUI: native editor and portable forms]
  G --> A[Independent caller and target acceptance]
  R --> L[Local data and I/O contracts]
  Q --> L
  L --> D[DefraDB: local parity]
  R --> P[PINC interoperability]
  D --> X[DefraDB: peer parity]
  P --> X
  L --> B[Bay: local workspace and recovery]
  X --> T[Bay: optional replication]
  B --> T
  S[ViveScript: independent review] --> I[Interpreter acceptance]
```

1. **Keep the baseline runnable.** Establish compiler, platform, ABI and fixture revisions. Check real clients for SQLite, media conversion and the existing database without changing their storage formats. Record gaps, not blanket compatibility claims.
2. **Build the shared roots.** Prefer `test`, `serde`, `io`, `sync`, `hash`, `crypto` and `cli` in parallel. Implement contracts already present in Vive as thin reusable packages or standard-library contributions, not competing implementations. Use existing tests to bootstrap `test.vive` itself.
3. **Follow the edges, not a calendar.** The [five library waves](LIBRARIES.md) are the earliest integration order. Prioritize the local data path, filesystem safety and transport. Packages with no shared prerequisites can proceed independently. A wave number does not assert that its dependencies are released.
4. **Qualify the first consumers.** Keep tests on copies. DefraDB and local Bay can work in parallel as their respective prerequisites become available. Never require a network node for a local shell or a full UI for database conformance.
5. **Integrate across machines last.** Verify disconnect, duplicate delivery, revoked grants and restore on a second machine. Release only the platforms and protocols that pass. Optional tooling can follow the first usable slice; the full Bay program still has [51 package contracts](https://github.com/vive-code-lang/bay.vive/blob/main/LIBRARIES.md).

## Vive GUI integration order

[Vive GUI](PROJECTS.md#vive-gui) is a working **prototype**, not a new prerequisite for Bay, DefraDB or the compiler. The first dependency is a compatible Vive compiler and its standard library. Native builds also need the chosen host's toolchain and system libraries. The GTK-free form engine does not require a desktop session, a TUI or a task scheduler.

| Work to qualify | Start with | Evidence before changing a working path |
| --- | --- | --- |
| Independent caller | Installed form helper or generated C ABI | Render a multilingual form, reject a malformed reply without leaking input, correct a field and cancel without returning a draft. Compare accepted values across callers. |
| Live streams | [io.vive](https://github.com/vive-code-lang/io.vive/blob/main/PLAN.md) | Stop reading partway through a frame, resume without duplication and close during a pending operation. Verify that the UI remains responsive. |
| Editor workers | [io.vive](LIBRARIES.md#wave-1) and [sync.vive](LIBRARIES.md#wave-1) before [async.vive](LIBRARIES.md#wave-2) | Cancel an obsolete check after switching documents. An already committed save must still reach its original owner exactly once. |
| File replacement | [io.vive](LIBRARIES.md#wave-1) before [fs.vive](https://github.com/vive-code-lang/fs.vive/blob/main/PLAN.md) | Interrupt a save before replacement and after replacement but before directory sync. Distinguish a failed write from uncertain durability on reopen. |

These are **candidate integrations**, not imports. Build a shared package first only when replacing that specific path. Keep the existing implementation as the control until the standalone library and the GUI consumer both pass. Physical input, accessibility, installation and rollback are separate checks on each destination.

## DefraDB integration order

The repository is [vive-code-lang/defradb](https://github.com/vive-code-lang/defradb), not a second `defradb.vive` checkout. It already contains a local service and selected native operations integrated with Rust. **Dependency-first applies to new replacements, not to deleting or blocking the working port.** These are proposed integration gates, not assertions about what the existing binary imports.

| Gate | Qualify before integration | Required evidence |
| --- | --- | --- |
| D0 · freeze | [Compiler](https://github.com/vive-code-lang/defradb/blob/main/docs/compiler.md), upstream Rust revision, independent fixtures | Exercise create, update, ordered duplicate results, cursor pagination, restart and refusal on both builds. Preserve exact baseline outputs. |
| D1 · bytes | `serde.vive`, `hash.vive`, `property.vive` | Compare canonical stored bytes, key ordering and content identifiers against existing vectors. Test malformed and unknown versions. A changed digest is a format change, not an optimization. |
| D2 · local persistence | `fs.vive`, `store.vive`, SQLite client evidence, `simulate.vive` | Check snapshot isolation, failed writes, reopen and crashes at commit boundaries. Use a shadow copy and a verified rollback. Never dual-write the active database. |
| D3 · serving | `io.vive`, `async.vive`, `http.vive` and, for typed requests, `rpc.vive` | Compare public requests, streaming, backpressure and cancellation with the [service](https://github.com/vive-code-lang/defradb/blob/main/ports/defradb/natural_rest_server/README.md). No unintended change to public wire formats. |
| D4 · peer identity | `crypto.vive`, `identity.vive`, `pinc.vive`; verify authorization separately | Run both Rust/Vive directions and denied peers. Begin on loopback. Keep the database adapter above the transport, and preserve document access rules. |
| D5 · replication | D1–D4, deterministic simulation and real paired nodes | Reconcile offline edits, retries and invalid histories. Check revocation, convergence and absence of unauthorized disclosure. Repeat on real hosts before publishing compatibility. |
| D6 · acceptance | `bench.vive` and matched complete installations | Compare ordered results, writes, recovery and concurrent commits first. Then measure complete deployed bytes, startup, memory and throughput against the same stock CLI. Report regressions and exclusions. |

Use [the integration guide](https://github.com/vive-code-lang/defradb/blob/main/ports/defradb/integration.md) for the existing port. Keep each adapter reversible until parity is recorded. Do not make profile UIs, plugin tooling or unrelated codecs prerequisites of a database release.

## How status changes

[registry.json](registry.json) is the coordination record, not a release index. The owning repository’s implementation, tests and published releases are authoritative. A planned repository containing a README and design is **not** implemented. Advance individual rows with linked evidence, regenerate the [library register](LIBRARIES.md) and review downstream changes. See [handoff rules](HANDOFF.md) before picking a task. No public roadmap entry grants repository access.
