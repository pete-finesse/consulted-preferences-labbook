import os
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[1]
os.environ.setdefault("HF_HOME", str(REPO / "hf_cache"))

import pytest  # noqa: E402
import yaml  # noqa: E402

CONFIG = REPO / "experiments" / "001_split_known_answer" / "config.yaml"


@pytest.fixture(scope="session")
def cfg():
    return yaml.safe_load(CONFIG.read_text())


@pytest.fixture(scope="session")
def gpt2_V(cfg):
    """The GPT-2 small layer-8 J-lens dictionary, float64 numpy."""
    from jlens.lens import JacobianLens
    from transformers import AutoModelForCausalLM

    from ejs.dictionary import lens_vectors

    model = AutoModelForCausalLM.from_pretrained(cfg["model"])
    lens = JacobianLens.from_pretrained(cfg["lens_repo"], filename=cfg["lens_file"])
    return lens_vectors(model, lens, cfg["layer"]).double().numpy()
