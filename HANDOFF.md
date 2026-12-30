# Taking over on another machine

Start from an empty working directory with Git and Python 3.10 or later. Public plans require no organization token. Do not put keys, chat exports, local paths or customer data in the register.

```sh
git clone https://github.com/vive-code-lang/roadmap.git
cd roadmap
python3 order.py --check
python3 order.py
```

The second command lists *unclaimed planned libraries whose direct inputs have qualified*. It does not install software, assume a working compiler or reserve a task. A root has no library prerequisites. Check the [project register](PROJECTS.md) for independent work and existing applications; use [Bay’s handoff](https://github.com/vive-code-lang/bay.vive/blob/main/HANDOFF.md) for bulk checkout. No need to clone the entire organization.

## One work cycle

1. Read the owning project’s instructions, plan, open issues and current handoff. Check whether a newer decision supersedes the roadmap. Choose one operation, one consumer and one refusal case. For example, for `io.vive` start with a bounded local stream and a peer that stops reading. Confirm the toolchain revision, supported host and test entry point before accepting work.
2. Claim the slice in its issue tracker. Set `state` to `active`, add `owner` and an `issue` URL in `registry.json`, and name the next observable outcome in `next`. Pull current work before editing; do not duplicate another machine’s claim. For public coordination use handles, not device or credential information.
3. Implement in the owning repository. Keep a minimal external client and independent expected output. Record the exact revision, platform, dependency pins, command, outcome and known limitations alongside that project. Keep failure examples synthetic. A passing local build does not qualify a consumer.
4. Update the record here with `evidence` pointing to a public immutable result. For a failure use `blocked` and `blocker`, including a safe reproduction and the upstream issue. If leaving before completion, record the tested revision, the next command and outstanding failure, and hand off ownership explicitly.
5. Run the commands below and review the resulting order. Submit the source and generated index together. Recheck the downstream client when changing a dependency pin. If a change invalidates a qualified dependent, mark that dependent blocked until requalified. Never treat a release tag alone as evidence.

```sh
python3 order.py --write
python3 order.py --check
python3 order.py
```

## Interpreting a record

| State | Meaning |
| --- | --- |
| `planned` | Scope exists, not yet claimed. A package can be picked only when all direct inputs qualify. |
| `active` | A maintainer or issue owns current work. |
| `prototype` | Some implementation exists; compatibility is incomplete. |
| `blocked` | Record what must change and who can clear it. |
| `qualified` | Independent consumer, negative cases and compatibility evidence have been reviewed for a specific pin. |
| `released` | The qualified pin is published with installation and rollback instructions. |
| `independent` | Separate project queue outside the library graph. Follow the owner’s plan. |

`projects` tracks applications and coordination repositories. `libraries` tracks the directed prerequisite graph. Never infer public visibility from a successful authenticated clone. Keep member-only plans in their owning repositories. The registry owns coordination status, **not** the package manager or API.

`library_source` identifies [Bay’s 51 contracts](https://github.com/vive-code-lang/bay.vive/blob/main/libraries.json), not every library in the organization. Reconcile changes to that subset with Bay and the affected library plans. [Vive GUI](PROJECTS.md#vive-gui) has its own consumers and no required package in that graph today. Record possible extractions in the [integration order](README.md#vive-gui-integration-order), not in `requires`. A demonstration client alone is not a build prerequisite.
