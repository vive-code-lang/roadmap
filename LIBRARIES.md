# Library build order

[Roadmap](README.md) · [Handoff](HANDOFF.md) · [Source](registry.json)

Each name opens its own plan. Dependencies are design prerequisites, not installed packages. Work within a wave can run in parallel once its direct inputs qualify. The final column gives one consumer check, not the full release test. [Vive GUI](PROJECTS.md#vive-gui) is independent of the Bay package graph.

## Wave 1

| Library | Status | Requires | Consumer check |
| --- | --- | --- | --- |
| [cli.vive](https://github.com/vive-code-lang/cli.vive/blob/main/PLAN.md) · Command-line interfaces | planned | — | Keep command flags and help consistent without loading the dashboard. |
| [crypto.vive](https://github.com/vive-code-lang/crypto.vive/blob/main/PLAN.md) · Cryptographic interfaces | planned | — | Sign a release or seal an archive through a reviewed backend. |
| [gui.vive](https://github.com/vive-code-lang/gui.vive/blob/main/PLAN.md) (member access) · Vive GUI · native controls and portable forms | prototype | — | Run the same form from an independent caller on Linux and Windows. Compare Unicode, refusal, correction and cancellation on the installed builds. |
| [hash.vive](https://github.com/vive-code-lang/hash.vive/blob/main/PLAN.md) · Content fingerprints | planned | — | Verify content during restore and keep algorithm identifiers explicit. |
| [io.vive](https://github.com/vive-code-lang/io.vive/blob/main/PLAN.md) · Readiness and bounded I/O | planned | — | Service a local control socket and a guest stream without busy polling. |
| [serde.vive](https://github.com/vive-code-lang/serde.vive/blob/main/PLAN.md) · Typed serialization | planned | — | Keep JSON inspection and binary controller messages consistent. |
| [sync.vive](https://github.com/vive-code-lang/sync.vive/blob/main/PLAN.md) · Concurrency primitives | planned | — | Bound the queue between hashing workers and the snapshot writer. |
| [test.vive](https://github.com/vive-code-lang/test.vive/blob/main/PLAN.md) · Vive test runner | planned | — | Exercise the CLI with a disposable home and deterministic fixtures. |

## Wave 2

| Library | Status | Requires | Consumer check |
| --- | --- | --- | --- |
| [async.vive](https://github.com/vive-code-lang/async.vive/blob/main/PLAN.md) · Cancellable task runtime | planned | io.vive, sync.vive | Cancel a pending open while allowing a committed save to finish. |
| [bench.vive](https://github.com/vive-code-lang/bench.vive/blob/main/PLAN.md) · Performance experiments | planned | test.vive | Compare a native Git operation with its confined equivalent. |
| [compress.vive](https://github.com/vive-code-lang/compress.vive/blob/main/PLAN.md) · Streaming compression | planned | io.vive | Bound the cost of expanding a stored workspace chunk. |
| [fs.vive](https://github.com/vive-code-lang/fs.vive/blob/main/PLAN.md) · Filesystem operations | planned | io.vive | Commit a lock revision without depending on the caller’s working directory. |
| [log.vive](https://github.com/vive-code-lang/log.vive/blob/main/PLAN.md) · Structured diagnostics | planned | io.vive | Explain a launch refusal without storing prompts, paths or credentials. |
| [property.vive](https://github.com/vive-code-lang/property.vive/blob/main/PLAN.md) · Generative testing | planned | test.vive | Shrink a divergent three-way comparison into a permanent regression case. |
| [release.vive](https://github.com/vive-code-lang/release.vive/blob/main/PLAN.md) · Release assembly | planned | hash.vive, crypto.vive, serde.vive | Build platform bundles, provenance and signed component manifests. |
| [store.vive](https://github.com/vive-code-lang/store.vive/blob/main/PLAN.md) · Local transactions | planned | serde.vive | Persist a recovery receipt and outbox event even if DefraDB is offline. |
| [terminal.vive](https://github.com/vive-code-lang/terminal.vive/blob/main/PLAN.md) · Terminal devices and screens | planned | io.vive | Drive a PTY and restore input mode after a disconnected client. |
| [toml.vive](https://github.com/vive-code-lang/toml.vive/blob/main/PLAN.md) · Lossless TOML editing | planned | serde.vive | Update a workspace preference without reformatting someone’s config. |
| [transfer.vive](https://github.com/vive-code-lang/transfer.vive/blob/main/PLAN.md) · Resumable transfers | planned | hash.vive, io.vive | Verify a cold artifact at the destination before an ownership change. |

## Wave 3

| Library | Status | Requires | Consumer check |
| --- | --- | --- | --- |
| [audit.vive](https://github.com/vive-code-lang/audit.vive/blob/main/PLAN.md) · Verifiable event journals | planned | hash.vive, crypto.vive, store.vive | Tie a policy revision and operation ID to a minimal signed receipt. |
| [config.vive](https://github.com/vive-code-lang/config.vive/blob/main/PLAN.md) · Layered configuration | planned | toml.vive, fs.vive | Resolve defaults, ordered profiles and overrides into a reviewed lock. |
| [converge.vive](https://github.com/vive-code-lang/converge.vive/blob/main/PLAN.md) · Three-way reconciliation | planned | fs.vive, hash.vive | Review Apply and Absorb against the last agreed version of each file. |
| [http.vive](https://github.com/vive-code-lang/http.vive/blob/main/PLAN.md) · HTTP client and server | planned | async.vive, io.vive, crypto.vive | Stream an approved model response with backpressure and cancellation. |
| [identity.vive](https://github.com/vive-code-lang/identity.vive/blob/main/PLAN.md) · Principal identities | planned | crypto.vive, store.vive | Pair devices and distinguish workspace IDs from display names. |
| [observe.vive](https://github.com/vive-code-lang/observe.vive/blob/main/PLAN.md) · Metrics and tracing | planned | log.vive | Measure cold opens, checkpoints and restores without external telemetry. |
| [pinc.vive](https://github.com/vive-code-lang/pinc.vive/blob/main/PLAN.md) · Peer transport | planned | crypto.vive, io.vive, async.vive | Deliver an approved offer to a paired controller over a tested stream. |
| [resource.vive](https://github.com/vive-code-lang/resource.vive/blob/main/PLAN.md) · Resource accounting | planned | fs.vive | Distinguish a cold VM admission check from a live reattachment. |
| [rpc.vive](https://github.com/vive-code-lang/rpc.vive/blob/main/PLAN.md) · Typed request streams | planned | serde.vive, async.vive | Carry a typed operation over a Unix socket or guest VSOCK. |
| [simulate.vive](https://github.com/vive-code-lang/simulate.vive/blob/main/PLAN.md) · Deterministic simulation | planned | property.vive | Interrupt a handoff between two machines and prove only one can write. |
| [snapshot.vive](https://github.com/vive-code-lang/snapshot.vive/blob/main/PLAN.md) · Content-addressed snapshots | planned | fs.vive, hash.vive, compress.vive, crypto.vive | Protect Beginning, pin milestones and restore a selected path. |
| [supervisor.vive](https://github.com/vive-code-lang/supervisor.vive/blob/main/PLAN.md) · Process supervision | planned | io.vive, async.vive | Keep a build alive when the shell exits and report its actual status. |
| [tui.vive](https://github.com/vive-code-lang/tui.vive/blob/main/PLAN.md) · Reactive terminal interfaces | planned | terminal.vive | Render workspace choices and the single-controller join menu. |
| [update.vive](https://github.com/vive-code-lang/update.vive/blob/main/PLAN.md) · Verified updates | planned | release.vive, transfer.vive | Keep live runtimes pinned and reject incompatible state upgrades. |
| [vault.vive](https://github.com/vive-code-lang/vault.vive/blob/main/PLAN.md) · Protected storage | planned | crypto.vive, store.vive | Keep private values separate from portable recipes and profile locks. |
| [watch.vive](https://github.com/vive-code-lang/watch.vive/blob/main/PLAN.md) · Filesystem notifications | planned | fs.vive, async.vive | Invalidate a Draft index after overflow and verify before writing. |
| [workspace.vive](https://github.com/vive-code-lang/workspace.vive/blob/main/PLAN.md) · Independent working trees | planned | fs.vive, hash.vive | Select reflinks, stable snapshots or verified copies for Draft mode. |

## Wave 4

| Library | Status | Requires | Consumer check |
| --- | --- | --- | --- |
| [backup.vive](https://github.com/vive-code-lang/backup.vive/blob/main/PLAN.md) · Portable recovery | planned | snapshot.vive, crypto.vive | Restore selected files and history into an offline, independent fork. |
| [container.vive](https://github.com/vive-code-lang/container.vive/blob/main/PLAN.md) · OCI runtime management | planned | supervisor.vive, fs.vive, hash.vive | Prepare a rootless or sandboxed container without a Docker daemon. |
| [git.vive](https://github.com/vive-code-lang/git.vive/blob/main/PLAN.md) · Repository observations | planned | supervisor.vive | Classify local changes and ahead or behind counts without a fetch. |
| [microvm.vive](https://github.com/vive-code-lang/microvm.vive/blob/main/PLAN.md) · MicroVM lifecycle | planned | supervisor.vive, rpc.vive | Start a private kernel only when the selected barrier requires it. |
| [network.vive](https://github.com/vive-code-lang/network.vive/blob/main/PLAN.md) · Controlled egress | planned | http.vive | Translate offline, balanced and open policies into provider requirements. |
| [package.vive](https://github.com/vive-code-lang/package.vive/blob/main/PLAN.md) · Verified package artifacts | planned | fs.vive, hash.vive, http.vive | Cache immutable developer tools by platform and digest. |
| [plugin.vive](https://github.com/vive-code-lang/plugin.vive/blob/main/PLAN.md) · Confined extensions | planned | rpc.vive, supervisor.vive | Expose approved events without giving a plugin the host controller. |
| [sandbox.vive](https://github.com/vive-code-lang/sandbox.vive/blob/main/PLAN.md) · Linux process isolation | planned | supervisor.vive, fs.vive | Confine a shell, its tools and descendants under the same policy. |
| [scheduler.vive](https://github.com/vive-code-lang/scheduler.vive/blob/main/PLAN.md) · Workload admission | planned | resource.vive, async.vive | Defer compression under pressure and explain the queue decision. |
| [session.vive](https://github.com/vive-code-lang/session.vive/blob/main/PLAN.md) · Persistent terminal sessions | planned | terminal.vive, supervisor.vive | Allow multiple viewers but only one keyboard controller per terminal. |
| [websocket.vive](https://github.com/vive-code-lang/websocket.vive/blob/main/PLAN.md) · WebSocket sessions | planned | http.vive | Offer an optional event channel for a separately enabled viewer. |

## Wave 5

| Library | Status | Requires | Consumer check |
| --- | --- | --- | --- |
| [environment.vive](https://github.com/vive-code-lang/environment.vive/blob/main/PLAN.md) · Reproducible toolchains | planned | config.vive, package.vive | Provision approved tools and private writable caches across barriers. |
| [grant.vive](https://github.com/vive-code-lang/grant.vive/blob/main/PLAN.md) · Delegated operations | planned | identity.vive, vault.vive, network.vive | Permit a time-limited model request without exporting its upstream key. |
| [harness.vive](https://github.com/vive-code-lang/harness.vive/blob/main/PLAN.md) · Agent and shell adapters | planned | session.vive, serde.vive | Launch any executable and use a versioned adapter for OMP or Pi. |
| [worker.vive](https://github.com/vive-code-lang/worker.vive/blob/main/PLAN.md) · Isolated workloads | planned | supervisor.vive, scheduler.vive, workspace.vive, converge.vive | Bind an incoming patch to its parent revision and exact input selection. |
| [workflow.vive](https://github.com/vive-code-lang/workflow.vive/blob/main/PLAN.md) · Durable workflows | planned | store.vive, scheduler.vive | Require a reviewed test result before proposing a transfer. |
