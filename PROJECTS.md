# Project register

[Build order](README.md) · [Library status](LIBRARIES.md) · [Machine handoff](HANDOFF.md)

The current status and next step for each lane live in [registry.json](registry.json). This guide points to the owning plans and explains which work is independent. **Prototype** means a bounded working example is documented, not production parity. **Independent** means a separate work queue, not a dependency of the core build.

## Vive

Start with the [release sequence](https://github.com/vive-code-lang/vive/blob/main/docs/surface-core-plan.md) and [current handover](https://github.com/vive-code-lang/vive/blob/main/HANDOVER.md). Read the [Surface plan](https://github.com/vive-code-lang/vive/blob/main/surface/PLAN.md), [Surface state](https://github.com/vive-code-lang/vive/blob/main/surface/STATE.md) and [Core plan](https://github.com/vive-code-lang/vive/blob/main/core/PLAN.md) before proposing syntax or runtime changes. The [documentation](https://vive-code-lang.github.io/vive/) is for users; plans describe work that may not yet ship.

Keep approved consumers pinned. Reproduce migration behavior, native results, cleanup and refusal cases on the candidate revision before upgrading any application. In parallel, freeze independent authoring tasks and measure complete application behavior. Do not infer compatibility from a compiler build alone.

## Vive GUI

[gui.vive](https://github.com/vive-code-lang/gui.vive) is a [Wave 1 library](LIBRARIES.md#wave-1), not part of Bay’s required package set. **Member access:** [implementation plan](https://github.com/vive-code-lang/gui.vive/blob/main/PLAN.md) · [form and caller guide](https://github.com/vive-code-lang/gui.vive/blob/main/FORMS.md). GitHub may return 404 without access. The [integration order](README.md#vive-gui-integration-order) is public.

| Route | Prototype evidence | Not established |
| --- | --- | --- |
| Linux x86-64 | GTK 4 editor with two windows, independent drafts, background checks and save receipts. Native forms, live sessions and host embedding. | Physical display, input and assistive technology coverage across desktops. |
| Other languages and browsers | Process and C callers, script-free hosted forms and an offline WebAssembly form engine. | A native phone application or a general-purpose browser runtime. |
| Additional targets | Linux arm64 under QEMU. Windows x64 form tools, DLL and one-shot Win32 dialog under Wine. | Device qualification, a Windows port of the full editor, macOS or native mobile support. |

**Reproduction baseline (member access):** [GUI `ba06b7158c`](https://github.com/vive-code-lang/gui.vive/tree/ba06b7158ce9b313edc2f185487977f57967574a) with [Vive `578b8cbd47`](https://github.com/vive-code-lang/vive/tree/578b8cbd47a40c5ce46f0ed8293ec93e4bf4254b). The GTK and Wine trials returned the same 59-byte workshop booking. This compares one submission, not platform support.

Start with `make test-web` and `make test-live` on the pinned toolchain, then use a separately installed helper from an independent application. Verify one real edit, one rejected reply and one cancellation. Keep the status at **prototype** until the caller and target evidence have been reviewed.

## SQLite

[SQLite statements](https://github.com/vive-code-lang/sqlite) exercises the connection/statement lifecycle with checked clients and system SQLite. It is an existing integration, **not** a complete transactional store. Test the statement refusal and subsequent reuse before extracting a general adapter. [store.vive](https://github.com/vive-code-lang/store.vive/blob/main/PLAN.md) must separately establish revision checks, scans and transaction recovery.

## DefraDB

[DefraDB in Vive](https://github.com/vive-code-lang/defradb) maintains the database port. The [operation map](https://github.com/vive-code-lang/defradb/blob/main/ports/defradb/README.md) and [Rust integration](https://github.com/vive-code-lang/defradb/blob/main/ports/defradb/integration.md) are the starting points. Follow the [dependency-first sequence](README.md#defradb-integration-order) rather than rebuilding every dependency inside the database. The existing adapter is the control for the next replacement, not proof of a complete rewrite.

## vivempeg

[vivempeg](https://github.com/vive-code-lang/vivempeg) is a separate media workload. Compare known PCM, WAVE, image and Y4M fixtures, short input and failure behavior on the same pinned compiler before changing its pin. A rendering device or media library is not a dependency of the database or compiler release unless the owning plan explicitly says so.

## ViveScript

**Independent track.** ViveScript is the scripting counterpart to compiled Vive. Its sequencing belongs to that project. It can make progress on language design, interpreter ergonomics and application evidence without waiting on the library waves. Introduce a dependency only at an explicit integration test. Conversely, no Vive, Bay or DefraDB milestone requires ViveScript.

**Member access:** [ViveScript repository](https://github.com/vive-code-lang/vivescript) · [Plan](https://github.com/vive-code-lang/vivescript/blob/main/PLAN.md) · [Handover](https://github.com/vive-code-lang/vivescript/blob/main/HANDOVER.md). GitHub may return 404 unless you are signed in with access. For a public starting point, see [the compiled language](https://github.com/vive-code-lang/vive).

## Skills

**Independent track.** This is the home for reusable guidance for agents. Keep instructions tied to a tested language revision, use complete small examples and disclose prerequisites. Treat a missing skill as a missing optional aid, never a compiler failure. For public guidance, start with [Writing Vive](https://github.com/vive-code-lang/vive/blob/main/docs/agent-guide.md).

**Member access:** [Skills repository](https://github.com/vive-code-lang/skills). GitHub may return 404 unless you are signed in with access. No public release is assumed.

## Bay in Vive

[bay.vive](https://github.com/vive-code-lang/bay.vive) owns its [product gates](https://github.com/vive-code-lang/bay.vive/blob/main/PLAN.md), [library inventory](https://github.com/vive-code-lang/bay.vive/blob/main/LIBRARIES.md) and [machine handoff](https://github.com/vive-code-lang/bay.vive/blob/main/HANDOFF.md). Keep the native work separate from [the practical Bay project](https://github.com/shahzadlone/bay).

1. **Read-only:** qualify the CLI, filesystem, configuration and serialization contracts. Test list/status with synthetic data and no running guests.
2. **First private shell:** qualify workspace creation, native process isolation, supervision and a protected first snapshot. Verify safe refusal before adding a live agent.
3. **Continuity:** attach without duplicating the program, test interrupted writes, reconcile changes and rehearse a restore before new providers.
4. **Optional integrations:** qualify each container and VM runtime separately. Add verified peer exchange only after local operation survives missing catalogs and disconnected devices.
5. **Complete program:** qualify optional integration and development tools too. Package the host and guest without a hidden dependency on the existing Go product.

## Coordination

[roadmap](https://github.com/vive-code-lang/roadmap) tracks dependencies and progress. [The organization profile](https://github.com/vive-code-lang/.github/blob/main/profile/README.md) routes readers to public starting points. Keep both independent of compiler builds. If a repository moves, update its register entry, cross-links and anonymous navigation together.
