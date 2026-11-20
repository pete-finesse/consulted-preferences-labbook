import numpy as np

from ejs.concepts import (concept_directions, null_activation_shaped, null_shuffled,
                          own_word_hit)


def test_own_word_hit():
    assert own_word_hit([" the", " Dog", "x"], "dog")
    assert own_word_hit(["dog "], "dog")
    assert not own_word_hit([" dogs", " hotdog"], "dog")


def test_directions_and_nulls_shapes():
    rng = np.random.default_rng(0)
    acts = rng.standard_normal((60, 5, 32))
    c = concept_directions(acts)
    assert c.shape == (60, 32)
    np.testing.assert_allclose(c.mean(axis=0), 0, atol=1e-12)
    a, used = null_shuffled(acts, 200, rng)
    assert a.shape == (200, 32) and used.shape == (200, 5)
    assert all(len(set(u.tolist())) == 5 for u in used)
    grand = acts.reshape(-1, 32).mean(axis=0)
    u = used[0]
    np.testing.assert_allclose(a[0], acts[u, np.arange(5)].mean(axis=0) - grand)
    b = null_activation_shaped(acts, 200, rng)
    assert b.shape == (200, 32)
