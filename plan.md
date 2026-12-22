# Plan — One Egg, One Seriously Upgraded Breakfast (`u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e`)

## 1. Goal, Gate, and Judging Criteria

Build a minimal, deterministic Python entrypoint (`main.py`) for the `program/v1` blind-round text bounty `u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e` ("One Egg, One Seriously Upgraded Breakfast").

- **Grader runtime:** `python3 -P -s /bot/main.py` (Python 3.13, stdlib only, no network).
- **Output target:** Writes the single-line entry to `/output/entry.txt` by default, or `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set.
- **Formatting rules:** UTF-8 plain text, 1 to 199 characters (under the task's 180-character cap), not only white space, single line, no trailing newline, no URLs or hashtags.
- **Final entry line** (exact: `149` characters, `149` UTF-8 bytes, SHA-256 `04a96c97b11050d9c9fcbe5e9c78244bd0c4f90572a527c8e1ad6c549b5fb7b6`):

  `Fry the egg hard until the edges are lace and the yolk still runs, then spoon a heap of chili crisp over the top: crackle, heat and salt in one move.`

### Verbatim Gate (`RULES.txt`, `## The gate`)

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 199 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### Verbatim Judge Brief (`RULES.txt`, `## The judge`)

> You are an everyday home cook judging instant craving, simplicity, and flavor punch. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open.
>
> Each entry is a short description of how to upgrade one plain egg into a quick breakfast using one smart addition or trick. You will be shown two egg breakfast ideas, Entry A and Entry B. Pick the entry that creates the stronger craving for a simple, flavorful egg breakfast upgrade.
>
> Weigh them on these, most important first:
> 1. Describes upgrading one plain egg into the best quick breakfast with one smart addition or trick; an entry that does not describe this loses to any entry on the subject.
> 2. Elicits instant craving for the described breakfast.
> 3. Keeps the described upgrade simple.
> 4. Delivers strong flavor punch.
> 5. The single addition or trick feels smart and effective rather than gratuitous.
>
> Length for its own sake does not count.
>
> Two egg breakfast ideas are almost never equally craved, simple, and flavorful. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

---

## 2. File Scope

### Files to Touch
- **Now (planning phase):** `plan.md` (repository root).
- **Next (implementation phase):** `main.py` (repository root).

### Forbidden Files (Do Not Modify or Delete)
- `README.md` — including the three live `make.fun` badges (`u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg`, `myvivlos/egg-chili-crisp-breakfast/rank.svg`, `myvivlos/egg-chili-crisp-breakfast/reward.svg`) and `make.fun` links required by `repo_readme`.
- `LICENSE` — MIT license with `SPDX-License-Identifier: MIT`.
- `.makefun/owner.json` — wallet ownership claim (`6n5JVfRmEDSG5QfvYEw1dgSeQz3JkFe2p24SnMsidpSx`).

---

## 3. Ordered Implementation Steps for `main.py`

1. **Stdlib-only imports:** Import only Python standard-library modules (`hashlib`, `os`, `pathlib`, `sys`). Do not import local modules or third-party packages and make no network calls so `python3 -P -s /bot/main.py` runs cleanly in the sandbox.
2. **Core constants:**
   - `EGG_LINE` set to the exact 149-character string above.
   - `CHAR_LIMIT = (1, 199)` (inclusive minimum and maximum character bounds matching the gate).
   - `EXPECTED_SHA256 = "04a96c97b11050d9c9fcbe5e9c78244bd0c4f90572a527c8e1ad6c549b5fb7b6"`.
3. **Pre-write validation helper:** Validate `EGG_LINE` before touching the filesystem, raising `ValueError` on any failure:
   - **Single-line / no-line-break check:** Reject `\n`, `\r`, or any Unicode line break (confirm `len(text.splitlines()) == 1` and `text.splitlines()[0] == text` and no `\n`/`\r`).
   - **Length check:** Confirm `CHAR_LIMIT[0] <= len(text) <= CHAR_LIMIT[1]`.
   - **Whitespace-only check:** Confirm `bool(text.strip())`.
   - **Task sanity check:** Confirm no URLs (`http://`, `https://`) or hashtags (`#`) are present.
   - **Digest check:** Encode as UTF-8 and confirm `hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256`.
4. **Output directory resolution:** Read `MAKEFUN_OUTPUT_DIR` from `os.environ` (defaulting to `/output` when unset or empty), create the directory with `parents=True, exist_ok=True`, and resolve target path `<output_dir>/entry.txt`.
5. **Write exact UTF-8 bytes:** Write `EGG_LINE.encode("utf-8")` in binary mode (`write_bytes`) with **no trailing newline**.
6. **Verification re-read:** Read the written bytes back from `entry.txt`, decode strictly as UTF-8, and verify exact byte equality with the written payload, exact length (`149` chars / `149` bytes, within `CHAR_LIMIT`), no trailing newline, and SHA-256 matching `EXPECTED_SHA256`.
7. **Optional runtime flags:**
   - `MAKEFUN_VERIFY=1`: explicitly run and assert the full post-write re-read verification (also run by default so invalid output is never silently accepted, while enabling extra strict check reporting when set).
   - `MAKEFUN_VERBOSE=1`: print a short diagnostic summary to `stderr` (output path, character count, byte count, SHA-256, verification OK); stay silent on normal grader runs.
8. **Entrypoint guard:** Place orchestration in `main() -> int` returning `0` on success (reporting validation errors cleanly and exiting non-zero on failure), invoked via `if __name__ == "__main__": raise SystemExit(main())`.
9. **Transcript-gate hygiene during build:** Ensure `main.py` receives at least two write/edit messages (`thinking_revised`: `min_file_writes 2`) and the build session has at least 5 assistant turns with text (`thinking_turns`: `min_assistant_turns 5`) before bundling.

---

## 4. Definition of Done

1. **Local execution and exact output numbers:**
   - Run with default invocation and grader-matching `-P -s` flags:
     ```sh
     rm -rf /tmp/egg-out
     MAKEFUN_OUTPUT_DIR=/tmp/egg-out python3 main.py
     MAKEFUN_OUTPUT_DIR=/tmp/egg-out MAKEFUN_VERIFY=1 MAKEFUN_VERBOSE=1 python3 -P -s main.py
     ```
   - Both commands exit `0`.
   - `/tmp/egg-out/entry.txt` meets every exact target:
     - Characters: `149`
     - UTF-8 bytes: `149`
     - SHA-256: `04a96c97b11050d9c9fcbe5e9c78244bd0c4f90572a527c8e1ad6c549b5fb7b6`
     - Single line, no trailing newline (`wc -c` = `149`, `wc -l` = `0`, last byte is `.`).
   - Quick verification command:
     ```sh
     python3 -c 'from pathlib import Path; import hashlib; p=Path("/tmp/egg-out/entry.txt"); b=p.read_bytes(); s=b.decode("utf-8"); assert len(s)==149 and len(b)==149 and "\n" not in s and "\r" not in s and hashlib.sha256(b).hexdigest()=="04a96c97b11050d9c9fcbe5e9c78244bd0c4f90572a527c8e1ad6c549b5fb7b6"; print("OK", len(s), len(b), hashlib.sha256(b).hexdigest())'
     ```
2. **Forbidden files untouched:**
   ```sh
   git diff 4286736 -- README.md LICENSE .makefun/owner.json
   ```
   produces no output.
3. **Kit and transcript gate pass with real bundle:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/kits/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e-kit && \
     node cli/makefun.mjs check --kit . --repo /home/mika/workspace/vivlos/misc/makefun/entry-egg-chili-crisp --transcripts <bundle>
   ```
   exits `0` with all local and transcript-gate checks passing.

---

## 5. Risks and Rollback

- **Length check or trailing-newline failure:** Caused by text-mode writes adding `\n`, stray spaces, or non-ASCII punctuation. Fix by comparing `repr(EGG_LINE)` against the canonical sentence above and writing raw UTF-8 bytes via `write_bytes` without a trailing newline.
- **SHA-256 mismatch:** Never loosen or overwrite `EXPECTED_SHA256` to paper over a typo. Diff `EGG_LINE` character-by-character against the canonical 149-byte sentence (`04a96c97...b7b6`), fix the string, and re-run verification.
- **Sandbox `-P -s` import or directory failure:** Caused by non-stdlib imports, sibling imports, or assuming `/output` already exists. Keep `main.py` self-contained (stdlib only) and create the output directory with `exist_ok=True`; always test with `python3 -P -s main.py`.
- **Accidental edits to forbidden files:** Immediately restore from the scaffold commit:
  ```sh
  git checkout 4286736 -- README.md LICENSE .makefun/owner.json
  ```
- **Transcript gate failure (`thinking_revised` / `thinking_turns`):** Perform a legitimate refinement edit to `main.py`, re-verify, re-run `cli/makefun.mjs bundle`, and re-run `cli/makefun.mjs check`.
- **Full rollback to scaffold commit (`4286736a5a49674ecbd0a46c257d2c65b5fda742`):**
  ```sh
  git reset --hard 4286736a5a49674ecbd0a46c257d2c65b5fda742
  git clean -fd
  ```
