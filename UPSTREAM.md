# Upstream and adopted work (`local` branch)

Primary upstream: `sgl-project/sglang` (GitHub fork parent). Secondary upstreams tracked: none.

`main` mirrors `sgl-project/sglang` `main` (fast-forward only, never edited). `local` is `main`
plus the `topic/*` branches below, merged with `--no-ff`. Port `py-sglang-devel` in
`eejd/macports-ports-local` builds `main` pinned by commit (no local patches); port
`py-sglang-local` builds the tags `v<base>-local<NN>` on `local`, `<base>` being the last upstream
release `local` contains (ADR-0008). The current base is `v1.0.1` (section below, on
`integrate/v1.0.1`, tagged `v1.0.1-local01`; the latest tag is `v1.0.1-local02`). The previous base was `v1.0.0` (`v1.0.0-local01` at
`54ad31c6bd`); older tags are in the table below, starting at `v0.5.22` (published 2026-10-19).
Upstream cuts a release from a release branch, so no release tag
is an ancestor of `main`; `local` contains v0.5.22 by content: the branch point (`684fea8af3`,
`main` of 2026-10-13) is an ancestor of `main`, and the two cherry-picks on the release branch are
on `main` (`git cherry`: `7ca4cbfcef`, `ff8d964cf5`). `local` was 485 commits past that branch
point (`f0b6590722`, `main` of 2026-10-20). v0.5.22 already carries the MLX start-up fix
(sgl-project/sglang#41314) that v0.5.21 lacked.

## Release base v1.0.1 (`integrate/v1.0.1`, tagged `v1.0.1-local01`)

Release base: `sgl-project/sglang` tag `v1.0.1` (annotated tag object `a9f9d96338`, published 2026-12-18), commit `48602b700b00aab999a28a1925c8012bec4c604a`.

Source: sgl-project/sglang@48602b700b00aab999a28a1925c8012bec4c604a

Integration: `integrate/v1.0.1` = `origin/local` (`54ad31c6bd`) + `git merge --no-ff v1.0.1` (merge `4af00a6c20`) + four follow-up commits on top (`7ba97d6912` grammar population, `f78f9403d2` sampling batch fixture, `5c2368024f` row_width rename, `12cefb24e2` superseded stub test drop). Non-fork paths take v1.0.1; the 34 fork-touched paths were replayed per file with a 3-way merge (base v1.0.0, ours `origin/local`, theirs v1.0.1). Tag: `v1.0.1-local01`.

Conflicts (5), resolved:
- `python/sglang/srt/arg_groups/overrides.py`: kept the MLX gate; dropped the fork's XPU early return (upstream moved XPU handling).
- `python/sglang/srt/hardware_backend/mlx/tp_worker.py` `_build_logit_edit_rows`: upstream structure; grammar mask applies with or without sampling; `logit_bias` only when sampling; the fork's grammar population is kept but only when `sinfo.grammars` is unset (upstream contract); unused import dropped.
- `python/sglang/srt/managers/scheduler.py`: upstream `token_ids_logprob_rows` block, then the fork's `mlx_logprob_refusal(...)` call.
- `test/registered/unit/hardware_backend/mlx/test_max_running_requests.py`: upstream `ReqKvInfo` import; unused `reset_context` dropped.
- `test/registered/unit/test_model_overrides.py`: upstream file plus the fork's `test_mamba_radix_cache_resolution_on_mlx_never_picks_extra_buffer`.

Patch disposition (fork topics on `origin/local` since v1.0.0):

| Topic / PR | Merge | Disposition | Evidence |
|---|---|---|---|
| `topic/mlx-hybrid-radix-auto-no-buffer` (#7) | `5c67965e10` | kept | replayed; MLX suite passes |
| `topic/mlx-non-overlap-relay-device` (#8) | `dc59641d8a` | kept | replayed; MLX suite passes |
| `topic/tools-block-as-sent` (#9) | `bd3fedaac1` | superseded | delta removed on `origin/local` by `cd395d90e4` ("use upstream 1.0's as-sent tool serialization": `to_template_dict` and its tests removed); v1.0.1 has no `to_template_dict` |
| `topic/mlx-grammar-requires-sampling` (#10) | `8a6c06cfb8` | superseded by #32 | grammars enforced without the flag; refusal removed |
| `topic/mlx-hybrid-aux-state-budget` (#12) | `def3066a4a` | kept | replayed; MLX suite passes |
| `topic/mlx-hybrid-prefix-hit` (#14) | `404f02a785` | kept | replayed; MLX suite passes |
| `topic/mlx-private-cache-admission` (#18) | `39fee03b27` | kept | replayed; `test_private_cache_admission.py` passes |
| `topic/mlx-logprob-requires-sampling` (#17) | `7b8608d8a3` | kept | upstream refuses only the sampling-path prompt-logprob case; fork's refusal still needed (`test_mlx_logprob_refusal.py`) |
| `topic/mlx-stub-model-context` (#21) | `d5672f7971` | superseded | upstream `model_context()` is `get_model().override(**entry_leaf_values(...))`; `model.shared_experts_config` no longer read; merged stub carries no `shared_experts_config`; fork test dropped (`12cefb24e2`) |
| `topic/mlx-stub-model-context-test` (#23) | `59af245904` | superseded | tests the #21 layout; dropped with it |
| `topic/gloo-loopback` (#30) | `edbb80e06f` | kept | replayed |
| `topic/mlx-wired-limit-env` (#31) | `5111c317b8` | kept | `SGLANG_MLX_WIRED_LIMIT_GB` present (`environ.py`, `model_runner.py`) |
| `topic/mlx-grammar-greedy-mask` (#32) | `92e4efccb4` | kept | grammar test ported to upstream `build_grammar_mask` (`test_grammar_greedy_mask.py`) |
| `topic/mlx-lfm2-attention` (#33) | `69f9878815` | kept | replayed |
| `topic/mlx-refuse-speculative` (#34) | `ae278e1eda` | kept | replayed |
| `topic/mlx-dense-pool-eval` (#35) | `0c98dbe099` | kept | replayed; `take_pool_eval_arrays` kept in tp_worker |
| `topic/mlx-dense-private-cache-budget` (#36) | `d64fe353c9` | kept | replayed |
| `topic/ledger-tranche` (#37) | `1ed04f8485` | docs history | `UPSTREAM.md` tag notes only, no code; an ancestor of HEAD via `origin/local` |
| `update/2094-v1.0.0` (#38) | `54ad31c6bd` | base | `origin/local` head; integration parent |
| `topic/mlx-torch-2.14-1.0` (runtime gate) | merged into `update/2094-v1.0.0` as `8ea575b035`, then #38 (`54ad31c6bd`) | kept, open decision | `python/sglang/srt/hardware_backend/mlx/runtime.py` `_SUPPORTED_TORCH_SERIES = (2, 14)` (commit `346e523434`); upstream v1.0.1 has `(2, 13)`; release pins torch 2.15.0, cohort runs 2.14.1 |

Dependency bounds declared by v1.0.1 `pyproject.toml` (v1.0.0 to v1.0.1 changes):
- `tokenizers==0.23.2`, `transformers==5.19.0` (not 1.0.0 / 5.27.1 of the cohort)
- `torch==2.15.0` (was 2.14.1), `torchaudio==2.11.1`, `torchvision==0.29.2` (new; Linux cu134 sources only)
- `xgrammar==0.2.9` (was 0.2.7), `mistral_common>=1.13.0`, `urllib3>=2.3`, `torchcodec==0.17.0`, `sglang-kernel==0.4.12`, `flashinfer_python[cu13]==0.7.7` (CUDA only)
- MLX (Apple) installs through the `srt_mps` extra (`python/pyproject_other.toml:234-242`), not the CUDA pins above: `mlx>=0.32.4`, `mlx-lm`, `torch==2.13.0`, `torchaudio==2.11.0`, `torchvision==0.28.0`, `torchcodec==0.15.0`.
- Conflict, not changed here: the fork's torch gate `_SUPPORTED_TORCH_SERIES = (2, 14)` (`python/sglang/srt/hardware_backend/mlx/runtime.py:11`, pre-existing on `local`) contradicts the extra (torch 2.13.0), upstream v1.0.1's gate `(2, 13)`, and `docs/docs/hardware-platforms/apple_metal.mdx` ("stable PyTorch 2.13.x"). `pip install 'sglang[srt_mps]'` would therefore fail at startup on the gate. Decision owed.
- Cohort test overlay (not an upstream bound): transformers 5.27.1 with tokenizers 0.23.3 on the MacPorts interpreter (`/tmp/llm1127/tok0233`); installed tokenizers 1.0.0 is blocked.

Tested: `registered/unit/hardware_backend/mlx` on the MacPorts interpreter (`/opt/local/bin/python3.14`, PYTHONPATH overlay) and in the venv: 315 passed, 1 skipped, 2 failed (both `test_metal_profiler.py` 'device' namespace order dependence, also present on pure v1.0.1 when paired with `test_max_running_requests.py`).

## Tags

| Tag | Commit | Contains |
|---|---|---|
| `v0.5.22-local01` | `7b8608d8a3` (`local` after the merge of eejd/py-sglang#17, 2026-10-21) | upstream `main` `f0b6590722` (v0.5.22 content, see above) + all eight topics below (eejd/py-sglang#7, #8, #9, #10, #12, #14, #17, #18). **Does not start any MLX model** (eejd/py-sglang#20: upstream sgl-project/sglang#44913 made `BaseRunner.model_context()` read `model.shared_experts_config`, which the stub's dummy model lacked); fixed in `v0.5.22-local02` |
| `v0.5.22-local02` | `d5672f7971` (`local` after the merge of eejd/py-sglang#21, 2026-10-21) | `v0.5.22-local01` + `topic/mlx-stub-model-context` (eejd/py-sglang#21, fixes #20): MLX models start again. Differs from local01 by the stub fix, its test and `UPSTREAM.md` only (`git diff v0.5.22-local01 v0.5.22-local02 --stat`). The `UPSTREAM.md` inside this tag predates this row and the merged status of #21. The port `py-sglang-local` takes `0.5.22-local02`; do not use local01 |
| `v0.5.23-local01` | `fd119bee30` (`local` after the merge of eejd/py-sglang#28, 2026-11-15) | upstream `v0.5.23` merged into `local` (see "Merge of upstream v0.5.23") + the topics below up to eejd/py-sglang#23 |
| `v0.5.23-local02` | `edbb80e06f` (`local` after the merge of eejd/py-sglang#30, 2026-11-15) | `v0.5.23-local01` + `topic/gloo-loopback` (eejd/py-sglang#30: single-process MLX defaults gloo to loopback) |
| `v0.5.23-local03` | `local` after the merge of eejd/py-sglang#37 (the `UPSTREAM.md` update that adds this row) | `v0.5.23-local02` + the six tranche topics below (eejd/py-sglang#31, #32, #33, #34, #35, #36): dense KV-pool scatter evaluated with its chunk (#25), dense private-cache budget (#24), `SGLANG_MLX_WIRED_LIMIT_GB` (#26), grammars enforced without `--mlx-enable-sampling` (#6), LFM2 loads, speculative decoding refused on MLX (#1). The `UPSTREAM.md` inside this tag is this one |
| `v1.0.0-local01` | `54ad31c6bd` (`origin/local` before this integration) | `v1.0.0` + the MLX topics kept above and the torch 2.14 gate (#38) |
| `v1.0.1-local01` | `826621d52d` (`local` after the merge of eejd/py-sglang#40) | upstream `v1.0.1` merged into `local` (see "Release base v1.0.1") |
| `v1.0.1-local02` | `98ecf9a852` (`local` after the merge of eejd/py-sglang#41, 2026-12-26) | `v1.0.1-local01` + `topic/mlx-request-seed` |


## Merge of upstream v0.5.23 (2026-11-14)

`local` now contains upstream `v0.5.23` (published 2026-11-02) by a merge commit (branch `merge/upstream-v0.5.23`, history preserved, no force-push). Three conflicts, all resolved in favour of keeping the topic behaviour on top of upstream's new structure:
- `model_runner_stub.py`: same code both sides (`shared_experts_config`); upstream wording kept (upstream #45419).
- `serving_chat.py`: `Tool.to_template_dict()` (`topic/tools-block-as-sent`) kept together with upstream's muse `_template_tools` override.
- `overlap_utils.py`: upstream's relay-bonus branch kept; its `else` still copies the bonus tokens with a dtype-only cast, so the device move of `topic/mlx-non-overlap-relay-device` is re-applied there (upstream PRs #43099 and #39222 for the same defect are open).
Checked: the unit tests under `test/registered/unit/hardware_backend/mlx`, `entrypoints/openai/test_protocol.py` and the topic test files passed on this tree (see the PR). No tag is cut here; the next tag would be `v0.5.23-local01`.

## Adopted from other repos

None.

## Topic branches

Topics are opened as draft PRs into `local` and carried here once reviewed and merged. Nothing is
posted to `sgl-project/sglang` before the quantbench + agentbench soak (ADR-0008).

| Topic | Upstream PR | Status |
|---|---|---|
| `topic/mlx-hybrid-radix-auto-no-buffer` | none yet | merged into `local` as eejd/py-sglang#7 (`5c67965e10`; eejd/py-sglang#3); stacked on `topic/mlx-non-overlap-relay-device` (#8). Starts hybrid models with the radix cache; sustained serving needs `topic/mlx-hybrid-aux-state-budget` (#12, eejd/py-sglang#11) |
| `topic/mlx-non-overlap-relay-device` | none yet | merged into `local` as eejd/py-sglang#8 (`dc59641d8a`; eejd/py-sglang#5) |
| `topic/tools-block-as-sent` | none yet | merged into `local` as eejd/py-sglang#9 (`bd3fedaac1`; eejd/py-sglang#4). **Superseded** by upstream; not in v1.0.1-based tags |
| `topic/mlx-grammar-requires-sampling` | none yet | merged into `local` as eejd/py-sglang#10 (`8a6c06cfb8`; eejd/py-sglang#6). **Superseded** by `topic/mlx-grammar-greedy-mask` (eejd/py-sglang#32): grammars are enforced with or without the flag, the refusal is gone |
| `topic/mlx-hybrid-aux-state-budget` | none yet | merged into `local` as eejd/py-sglang#12 (`def3066a4a`; eejd/py-sglang#11): snapshots keep their ratio share (402 slots), the rest of the mem_fraction_static budget bounds running requests (24) and live tokens (131738) for Qwen3.5-4B on a 64 GB M5 Pro; stacked on `topic/mlx-hybrid-radix-auto-no-buffer` (#7); also replaces the self-referencing array collectors of `auxiliary_state.py` and `model_runner.py` (reference cycles kept snapshots and request caches allocated, eejd/py-sglang#15) |
| `topic/mlx-hybrid-prefix-hit` | none yet | merged into `local` as eejd/py-sglang#14 (`404f02a785`; eejd/py-sglang#13): the MLX worker performs the scheduler's deferred copy-on-write of a radix-matched auxiliary state, so a prefix hit restores its state and runs only its suffix; stacked on `topic/mlx-hybrid-aux-state-budget` (#12). Concurrent hits are bounded by `topic/mlx-private-cache-admission` (#18) |
| `topic/mlx-private-cache-admission` | none yet | merged into `local` as eejd/py-sglang#18 (`39fee03b27`; eejd/py-sglang#15): the running requests' private attention caches are bounded at admission (2 x the live-token bound; a finished request's state is freed at every launch); stacked on `topic/mlx-hybrid-prefix-hit` (#14) |
| `topic/mlx-logprob-requires-sampling` | none yet | merged into `local` as eejd/py-sglang#17 (`7b8608d8a3`; eejd/py-sglang#16): `logprobs` without `--mlx-enable-sampling` is refused with HTTP 400 instead of killing the scheduler |
| `topic/mlx-stub-model-context` | none yet | merged into `local` as eejd/py-sglang#21 (`d5672f7971`; eejd/py-sglang#20): the MLX stub's dummy model carries `shared_experts_config = SharedExpertsConfig()` (the layout `BaseRunner.model_context()` reads on every launch since upstream sgl-project/sglang#44913), so the engine starts again on `local`; regression test warms an `EagerRunner` up on the stub model. Based on `local`, not on a topic. **Upstream has the same fix** since sgl-project/sglang#45419 (merged 2026-10-21, contained in v0.5.23). **Superseded**; not in v1.0.1-based tags |
| `topic/mlx-stub-model-context-test` | none yet | merged into `local` as eejd/py-sglang#23 (`59af245904`; review of #21): the stub model's shared-experts layout test compares the whole default `SharedExpertsConfig()` (the `use_waterfill=True` mutant survived the two-field test); test only, no code change. **Not in `v0.5.22-local02`** (that tag predates it). **Superseded** with `topic/mlx-stub-model-context`; not in v1.0.1-based tags |
| `topic/mlx-dense-pool-eval` | none yet | merged into `local` as eejd/py-sglang#35 (`0c98dbe099`; eejd/py-sglang#25): a dense model's KV-pool scatter is evaluated in the eval of the chunk that wrote it (`take_pool_eval_arrays`) instead of staying lazy and pinning a version of the request's contiguous cache; scheduler peak footprint 10.3 vs 12.9 GB on Llama-3.2-1B, two 16k prompts (ratio 0.80) |
| `topic/mlx-dense-private-cache-budget` | none yet | merged into `local` as eejd/py-sglang#36 (`d64fe353c9`; eejd/py-sglang#24, #27 item 1): every model with the radix cache on gets `max_live_requests` and the private-cache token bound, dense ones included (snapshots stay hybrid-only); Llama-3.2-1B KV pool 2.85 GiB instead of 14.34 GiB, 24 running requests |
| `topic/mlx-wired-limit-env` | none yet | merged into `local` as eejd/py-sglang#31 (`5111c317b8`; eejd/py-sglang#26): `SGLANG_MLX_WIRED_LIMIT_GB` (unset: wire the recommended working set as upstream; 0: no wired limit; N: N GiB capped at the recommended size) |
| `topic/mlx-grammar-greedy-mask` | none yet | merged into `local` as eejd/py-sglang#32 (`92e4efccb4`; eejd/py-sglang#6): grammar vocab masks apply on the greedy path, grammar batches launch unchained without the flag, `GrammarManager` no longer refuses or skips grammars on MLX |
| `topic/mlx-lfm2-attention` | none yet | merged into `local` as eejd/py-sglang#33 (`69f9878815`; eejd/py-sglang#1): LFM2 loads (`out_proj`, `q_layernorm`/`k_layernorm`, `embedding_norm`, tied head); greedy output equals mlx-lm up to a bf16 logit tie |
| `topic/mlx-refuse-speculative` | none yet | merged into `local` as eejd/py-sglang#34 (`ae278e1eda`; eejd/py-sglang#1): `--speculative-algorithm` on MLX is refused at argument resolution with an explicit message |
| `topic/gloo-loopback` | none yet | merged into `local` as eejd/py-sglang#30 (`edbb80e06f`; eejd/py-sglang#29): single-process MLX defaults gloo to loopback |
| `topic/mlx-request-seed` | none yet | merged into `local` as eejd/py-sglang#41 (`98ecf9a852`; commits `4f90ad99a0`, `a7df1d9ce2`, cut from `v1.0.1`): with `--mlx-enable-sampling`, a request's `seed` applies without `--enable-deterministic-inference`, as in the torch sampler pool; requests without one stay random (eejd/agent-services-hive#1124) |
