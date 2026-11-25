# 018: the J++ probe-swap eval, run unchanged

A replication. The probe-swap eval from the code released with the J++ post
(Ayonrinde & Lindsey, "J++ Lens: Jacobian Filtering Enables More Faithful Workspace
Lenses", <https://www.greaterwrong.com/posts/nc9dHfcB22JdMzGbr>, code
<https://github.com/safety-research/jpp_lens>) was run on Qwen3.6-27B with the tool's
own command and defaults, then compared with the post's numbers. Nothing in the
public repo was changed and nothing was tuned.

## What was run

- **Code:** `safety-research/jpp_lens` at `main`, commit
  `d7efc0de372e20589e899188c0cfe8434acc63ec` (2026-10-17). The swap code
  (`src/lens_evals/causal_evals/`, `data/jlens/experiments/probe-swap.json`) is unchanged
  since the repo's first commit, `742e51e` (2026-10-06); the later commits touch only
  `README.md`.
- **Environment:** the repo's own, `uv sync --extra cu128` from its `uv.lock` (Python
  3.12.3, torch 2.11.0+cu128, transformers 5.14.1, accelerate 1.12.0). No
  `flash-linear-attention`, so transformers uses its torch path for the linear-attention
  layers (the repo does not list that package).
- **Model:** `Qwen/Qwen3.6-27B`, revision `1cda14dd71a3f47115850eb790f416f165da1cb5`, bf16,
  SDPA attention, one A100-SXM4 80 GB.
- **Settings (all the CLI's defaults):** layers 8, 16, 24, 32, 40, 48, 56; scales 0.5, 1,
  2, 4; clamp swap at every prompt position but position 0; source and target vectors
  unit-normalised per layer; prompts truncated at 512 tokens; ranks over word tokens
  (6,166 formatting-token ids removed).

### Lens files

The CLI requires `--lens` and has no default lens list. The post's swap table has four
rows (Logit Lens, J-Lens, R-Lens, J++ Lens). The post says the J-Lens and R-Lens for
Qwen3.6-27B were fitted by the authors on the same data and budget as the J++ Lens;
those two files are not released. The repo's README names the released J++ lens, and its
loader is written for "the released J-Lens and R-Lens files on the Hub"
(`neuronpedia/jacobian-lens`, `camilablank/workspace-lenses`). So every released
Qwen3.6-27B lens of those kinds was run, in one command, with the Logit Lens:

| Name in the tables | Hub repo, revision | File | Kind, fit |
|---|---|---|---|
| `jpp_lens_koayon` | `koayon/jpp-lenses` @ `237dab6ea0e611d964bf407f13ba1655f1a6ae43` | `qwen3.6-27b/lens.pt` | J++ lens (the post's), fp32; config: 64 prompts, 128 tokens, first 16 skipped, `lrp_mode: rlens`, target the final block |
| `jlens_neuronpedia_n1000` | `neuronpedia/jacobian-lens` @ `d2527c3cdbaa60dd4b65cbca1604921f044e989a` | `qwen3.6-27b/jlens/Salesforce-wikitext/Qwen3.6-27B_jacobian_lens_n1000.pt` | J-lens, fp16, 1,000 WikiText prompts, target the final block |
| `jlens_camilablank` | `camilablank/workspace-lenses` @ `d740106d1e0f95456dc8718fba2895e9c8ffd6ef` | `qwen3.6-27b/j-lens/lens.pt` | J-lens (standard estimator), fp16, 25 pile-10k prompts, target block 62 |
| `rlens_camilablank` | same | `qwen3.6-27b/r-lens/lens.pt` | R-lens (RelP: LN, identity and half rules), fp16, 25 pile-10k prompts, target block 62 |
| `logit` | none | built by the CLI | Logit Lens |

The SHA-256 of each file is in `lens_sha256.txt`; each equals the Hub's LFS hash. The
tool names a lens by its file stem and three files are called `lens.pt`, so each file
was given a distinct name by a symlink.

### Commands (on the pod, from the repo root)

```sh
git clone https://github.com/safety-research/jpp_lens && cd jpp_lens
uv sync --extra cu128
export HF_HOME=/workspace/hf_cache OMP_NUM_THREADS=8 MKL_NUM_THREADS=8
uv run python scripts/jpp_cli.py probe-swap \
  --lens /workspace/lenses/named/jpp_lens_koayon.pt \
         /workspace/lenses/named/jlens_neuronpedia_n1000.pt \
         /workspace/lenses/named/jlens_camilablank.pt \
         /workspace/lenses/named/rlens_camilablank.pt logit \
  --out /workspace/out/cli/probe_swap.parquet
```

`OMP_NUM_THREADS`/`MKL_NUM_THREADS` are the one change from a bare run. The first
attempt, without them, ran about 200 CPU threads on a shared host (load average over
100) and finished no item in 9 minutes. It was stopped; its log is
`main/run_attempt1_killed.log`. Thread counts change speed only, not results.

**Controls.** The CLI calls `run_probe_swap` without `include_controls`, whose default is
`False`, so the default command runs the `main` trials only. The answer-swap ceiling and
the random-null control were run with `probe_swap_with_controls.py` (in this folder),
which builds the control trials with the repo's own
`load_probe_swap_trials(include_controls=True)` and runs them through the repo's
`SwapEvalRunner` with the CLI's own arguments, loaders and defaults:

```sh
uv run python probe_swap_with_controls.py scripts/jpp_cli.py \
  --lens <the same five> --out /workspace/out/controls/probe_swap_controls.parquet
```

`summarize.py` builds `summary.csv` (every variant, with the median edit size) from the
trials files.

## Files

- `main/`: the CLI run: `probe_swap.parquet` (the trials, one row per item, lens and
  scale), `probe_swap_success.csv`, `probe_swap_best_scale.csv`, `probe_swap_stamp.json`
  (the tool's own record of its arguments and commit), `run.log`,
  `run_attempt1_killed.log`, and `summary_main.csv`.
- `controls/`: the control run (see below).
- `lens_sha256.txt`, `probe_swap_with_controls.py`, `summarize.py`.

## Results: `main` trials

Of the 90 items, the tool scored 85. It dropped 5 because the swapped-in answer has no
single-token form: `chem-bones-Z` ("26"), `ex-city-currency-Toronto-Mumbai` ("Rupee"),
`organ-location-brain` ("Ribcage"), `osu-rival-mascot` ("Badger"),
`person-century-lincoln` ("Napoleonic"). Of the 85, 67 have the clean answer at word
rank 1 (the top-1 trials). Two of the other 18 cannot be scored at all (no single-token
answer: `gem-source-pearl`, `tree-product-oak`). Of the 67, 10 have the swapped answer
already in the clean top 5 and are left out of top 5, which leaves 57 top-5 trials.

Top-1 and top-5 per lens and scale (word ranks):

| Lens | Scale | Top 1 | Top 5 | Median edit size |
|---|---|---|---|---|
| J++ (`jpp_lens_koayon`) | 0.5 | 20/67 (29.9%) | 35/57 (61.4%) | 0.067 |
| | 1 | 39/67 (58.2%) | 42/57 (73.7%) | 0.063 |
| | **2** | **43/67 (64.2%)** | **44/57 (77.2%)** | 0.124 |
| | 4 | 28/67 (41.8%) | 42/57 (73.7%) | 0.263 |
| J-lens (`jlens_neuronpedia_n1000`) | 0.5 | 24/67 (35.8%) | 28/57 (49.1%) | 0.051 |
| | **1** | **33/67 (49.3%)** | **40/57 (70.2%)** | 0.052 |
| | 2 | 28/67 (41.8%) | 43/57 (75.4%) | 0.099 |
| | 4 | 13/67 (19.4%) | 39/57 (68.4%) | 0.222 |
| J-lens (`jlens_camilablank`) | 0.5 | 17/67 (25.4%) | 31/57 (54.4%) | 0.046 |
| | 1 | 31/67 (46.3%) | 38/57 (66.7%) | 0.049 |
| | **2** | **36/67 (53.7%)** | **42/57 (73.7%)** | 0.088 |
| | 4 | 26/67 (38.8%) | 39/57 (68.4%) | 0.181 |
| R-lens (`rlens_camilablank`) | 0.5 | 18/67 (26.9%) | 31/57 (54.4%) | 0.048 |
| | 1 | 31/67 (46.3%) | 39/57 (68.4%) | 0.054 |
| | **2** | **36/67 (53.7%)** | **42/57 (73.7%)** | 0.091 |
| | 4 | 27/67 (40.3%) | 41/57 (71.9%) | 0.182 |
| Logit Lens | 0.5 | 1/67 (1.5%) | 8/57 (14.0%) | 0.039 |
| | 1 | 2/67 (3.0%) | 12/57 (21.1%) | 0.036 |
| | 2 | 6/67 (9.0%) | 29/57 (50.9%) | 0.074 |
| | **4** | **15/67 (22.4%)** | **38/57 (66.7%)** | 0.168 |

Bold: the tool's best-scale row (highest top-1; top 5 at that scale). Edit size is the
tool's `edit_norm_ratio` (per trial, the median over the seven layers of
‖edited − clean‖ / ‖clean‖ at the final position), medianed over the 85 scored items. No
layer was skipped as near-parallel in any trial. The two camilablank lenses reach the
same counts at scale 2 but differ trial by trial (equal success rank in 62% of
(item, scale) pairs).

## Beside the post

Post: Table 3 and Figure 2c ("67 trials"). The post gives top 5 as rates only; they fit
a denominator of 58 (41/58 = 70.7%, 44/58 = 75.9%, 38/58 = 65.5%), against 57 here.

| Lens | Post top 1 | Here top 1 (best scale) | Post top 5 | Here top 5 |
|---|---|---|---|---|
| Logit Lens | 22.4% (15/67) | 22.4% (15/67, scale 4) | 65.5% | 66.7% (38/57) |
| J-Lens | 49.3% (33/67) | 49.3% (33/67, scale 1), Neuronpedia n1000 file; 53.7% (36/67, scale 2), camilablank file | 70.7% | 70.2% (40/57); 73.7% (42/57) |
| R-Lens | 50.7% (34/67) | 53.7% (36/67, scale 2), camilablank file | 70.7% | 73.7% (42/57) |
| J++ Lens | 59.7% (40/67) | 64.2% (43/67, scale 2) | 75.9% | 77.2% (44/57) |

Every row is within 5 points of the post. The number of top-1 trials (67) is the same.
The Logit Lens and the Neuronpedia J-lens give the post's top-1 count exactly. The J++
lens gives 3 more top-1 successes than the post (+4.5 points). Differences in setup
that could account for the gaps:

1. The post's J-Lens and R-Lens were fitted by the authors and are not released; the
   ones here are other fits (1,000 WikiText prompts for the Neuronpedia J-lens; 25
   pile-10k prompts and target block 62 for the camilablank pair).
2. The post does not say which scale its table reports. The tool's best-scale rule is
   used here.
3. Top-5 trials: 57 here, probably 58 in the post, so probably one item falls on the
   other side of the "swapped answer already in the clean top 5" rule.
4. Hardware and kernels: one A100 here; the README says the lens was fitted and
   evaluated on H200s. There is no `flash-linear-attention` here; the post does not say
   whether it used it. Small bf16 differences can move a trial near a rank boundary.
5. The released J++ file may not be the exact file behind the post's table. Its config
   records a creation time of 2026-09-07, before the post.

## Results: controls

Same scoring and eligibility as the main trials (the same 67 top-1 and 57 top-5
trials). **Answer swap** (swap the answer itself, e.g. Portuguese → Spanish; the
ceiling): 83 items scored. It also drops `gem-source-pearl` and `tree-product-oak`,
whose answers have no single-token form; neither is eligible anyway. **Random null**
(swap the intermediate for one of ten unrelated nouns, still scored against the swapped
answer): 85 items scored. Top 1, then top 5, per scale:

| Lens | Variant | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| J++ (`jpp_lens_koayon`) | answer swap | 13/67, 26/57 | 34/67, 47/57 | 47/67, 54/57 | 55/67, 55/57 |
| | random null | 7/67, 18/57 | 3/67, 17/57 | 0/67, 12/57 | 0/67, 6/57 |
| J-lens (`jlens_neuronpedia_n1000`) | answer swap | 16/67, 25/57 | 38/67, 43/57 | 48/67, 53/57 | 54/67, 55/57 |
| | random null | 4/67, 11/57 | 2/67, 9/57 | 1/67, 5/57 | 2/67, 4/57 |
| J-lens (`jlens_camilablank`) | answer swap | 14/67, 23/57 | 33/67, 45/57 | 49/67, 56/57 | 60/67, 57/57 |
| | random null | 3/67, 9/57 | 5/67, 11/57 | 2/67, 9/57 | 2/67, 4/57 |
| R-lens (`rlens_camilablank`) | answer swap | 13/67, 25/57 | 34/67, 46/57 | 48/67, 56/57 | 60/67, 57/57 |
| | random null | 3/67, 8/57 | 4/67, 8/57 | 3/67, 12/57 | 2/67, 4/57 |
| Logit Lens | answer swap | 3/67, 15/57 | 19/67, 36/57 | 40/67, 52/57 | 53/67, 57/57 |
| | random null | 1/67, 1/57 | 1/67, 1/57 | 1/67, 4/57 | 0/67, 1/57 |

At each lens's best main scale: J++ (scale 2) ceiling 47/67 (70.1%), null 0/67 top 1 and
12/57 (21.1%) top 5; Neuronpedia J-lens (scale 1) ceiling 38/67 (56.7%), null 2/67
(3.0%) and 9/57 (15.8%); camilablank J-lens (scale 2) ceiling 49/67 (73.1%), null 2/67
(3.0%) and 9/57 (15.8%); camilablank R-lens (scale 2) ceiling 48/67 (71.6%), null 3/67
(4.5%) and 12/57 (21.1%); Logit Lens (scale 4) ceiling 53/67 (79.1%), null 0/67 and
1/57 (1.8%). The post reports no ceiling or null numbers. Files:
`controls/probe_swap_controls.parquet` (the trials),
`controls/probe_swap_controls_success_by_variant.csv`,
`controls/probe_swap_controls_dropped.csv`, `controls/probe_swap_controls_stamp.json`,
`controls/run.log`; every variant together, with edit sizes, in `summary.csv`.

## Compute

One A100 80 GB at $2.19 an hour. GPU jobs: the first attempt, 19:59 to 20:09 UTC
(stopped, about 10 min); the CLI run, 20:09 to 20:22 (13.5 min); the control run, 20:23
to 20:48 (24.5 min). About 48 GPU minutes in all, about $1.75.
