import pytest
import torch

from ejs.lens_files import read_lens_file


def _write(path, J, target=None):
    ckpt = {"J": {k: v.half() for k, v in J.items()}, "n_prompts": 25,
            "source_layers": sorted(J), "d_model": 4}
    if target is not None:
        ckpt["provenance"] = {"target_layer": target, "dataset_id": "x"}
    torch.save(ckpt, path)


def test_anchor_is_dropped_and_target_read(tmp_path):
    g = torch.Generator().manual_seed(0)
    J = {0: torch.randn(4, 4, generator=g), 1: torch.randn(4, 4, generator=g),
         2: torch.eye(4)}
    _write(tmp_path / "lens.pt", J, target=2)
    lens, info = read_lens_file(str(tmp_path / "lens.pt"))
    assert lens.source_layers == [0, 1]
    assert info["target_layer"] == 2 and info["anchor_dropped"]
    assert info["file_source_layers"] == [0, 1, 2] and info["n_prompts"] == 25
    h = torch.randn(3, 4, generator=g)
    torch.testing.assert_close(lens.transport(h, 1), h @ J[1].half().float().T)


def test_non_identity_anchor_is_refused(tmp_path):
    _write(tmp_path / "lens.pt", {0: torch.eye(4), 1: 2 * torch.eye(4)}, target=1)
    with pytest.raises(ValueError, match="not the identity"):
        read_lens_file(str(tmp_path / "lens.pt"))


def test_file_without_provenance_keeps_all_layers(tmp_path):
    _write(tmp_path / "lens.pt", {0: torch.eye(4), 1: torch.eye(4)})
    lens, info = read_lens_file(str(tmp_path / "lens.pt"))
    assert lens.source_layers == [0, 1] and info["target_layer"] is None
