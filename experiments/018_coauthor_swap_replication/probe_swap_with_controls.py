"""Run the jpp_lens probe-swap eval's two control variants: answer swap and random null.

The public repo's CLI (`scripts/jpp_cli.py probe-swap`) calls `run_probe_swap` without
`include_controls`, whose default is False, so it runs the `main` trials only. The
controls are built by the repo's own `load_probe_swap_trials(include_controls=True)`.
This driver runs only those control trials (the `main` ones come from the CLI run), with
the same steps as the repo's `run_probe_swap`: each Jacobian lens sliced to the layers,
the repo's `SwapEvalRunner` with the same band layers, scales, truncation and
formatting tokens. Arguments are parsed with the CLI's own parser, and the model and the
lenses are loaded with the CLI's own functions, so every default is the CLI's. Nothing
in the public repo is changed.

Each variant is scored with the repo's `probe_swap_success_table`, which scores rows
labelled "main"; each variant is relabelled "main" for scoring only, so the same
eligibility rules apply (clean answer at word rank 1; for top 5, the swapped answer not
already in the clean top 5).

Run from the jpp_lens repo root, with its own environment:
  .venv/bin/python probe_swap_with_controls.py scripts/jpp_cli.py \
      --lens A.pt B.pt logit --out controls.parquet
"""

import importlib.util
import logging
import sys
from pathlib import Path

import pandas as pd

cli_path = sys.argv[1]
spec = importlib.util.spec_from_file_location("jpp_cli", cli_path)
jpp_cli = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jpp_cli)

from lens_evals.causal_evals import (  # noqa: E402
    SwapEvalRunner,
    load_probe_swap_trials,
    probe_swap_formatting_token_ids,
    probe_swap_success_table,
    slice_lens_to_layers,
)
from workspace_lens.lenses.jacobian_lens import JacobianLens  # noqa: E402
from workspace_lens.utils import check_model_matches_config  # noqa: E402

args = jpp_cli.build_parser().parse_args(["probe-swap", *sys.argv[2:]])
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
jpp_cli._check_lens_files_exist(args.lens)
model = jpp_cli._load_model(args)
lenses = jpp_cli.load_lenses(
    args.lens, model, hf_model_name=args.hf_model_name, layers=args.layers
)
for lens in lenses.values():
    check_model_matches_config(model, lens.config)

# As in run_probe_swap, with the main trials left out.
trials = [
    trial
    for trial in load_probe_swap_trials(include_controls=True)
    if trial.variant != "main"
]
sliced_lenses = {
    name: slice_lens_to_layers(lens, args.layers) if isinstance(lens, JacobianLens) else lens
    for name, lens in lenses.items()
}
runner = SwapEvalRunner(
    model,
    sliced_lenses,
    band_layers=args.layers,
    scales=args.scales,
    max_seq_len=args.max_seq_len,
    formatting_token_ids=probe_swap_formatting_token_ids(model),
)
trials_df = runner.run(trials)
dropped = list(runner.dropped_concepts)
logging.info("dropped concepts: %s", dropped)

stem = str(Path(args.out).with_suffix(""))
jpp_cli.write_stage_stamp(
    args,
    args.out,
    variants=sorted({trial.variant for trial in trials}),
    dropped_concepts=[list(d) for d in dropped],
)
trials_df.to_parquet(args.out, index=False)
tables = []
for variant, variant_df in trials_df.groupby("variant"):
    table = probe_swap_success_table(variant_df.assign(variant="main"))
    tables.append(table.assign(variant=variant))
success_df = pd.concat(tables, ignore_index=True)
success_df.to_csv(stem + "_success_by_variant.csv", index=False)
pd.DataFrame(dropped, columns=["eval", "item", "concept"]).to_csv(
    stem + "_dropped.csv", index=False
)
print(success_df.to_string(index=False))
