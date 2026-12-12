import numpy as np
import pytest
from experiments.distributions import from_spec, sign_assumption


@pytest.mark.parametrize("spec,mean", [
    ({"family":"pareto","shape":3,"scale":1}, 1.5),
    ({"family":"pareto","shape":1.5,"scale":2,"shift":-4}, 2),
    ({"family":"student_t","df":1.5,"location":.25,"scale":2}, .25),
    ({"family":"student_t","df":3,"location":-.5,"scale":1}, -.5),
    ({"family":"rare_spike","p":.01,"spike_value":150,"background_value":0}, 1.5),
    ({"family":"rare_spike","p":1e-12,"spike_value":-1e10,"background_value":2}, 2*(1-1e-12)-.01),
    ({"family":"rare_spike","p":0,"spike_value":5,"background_value":-2}, -2),
    ({"family":"rare_spike","p":1,"spike_value":5,"background_value":-2}, 5),
    ({"family":"deterministic","value":-3}, -3),
])
def test_analytic_means(spec, mean):
    assert from_spec(spec).mean == pytest.approx(mean)


@pytest.mark.parametrize("spec", [
    {"family":"pareto","shape":1.5,"scale":1},
    {"family":"student_t","df":1.5,"location":0,"scale":1},
])
def test_strict_moment_boundary(spec):
    d = from_spec(spec)
    d.validate_moment(.4)
    with pytest.raises(ValueError):
        d.validate_moment(.5)
    with pytest.raises(ValueError):
        d.validate_moment(1)


@pytest.mark.parametrize("epsilon", [0,-.1,1.01,float("nan"),True])
def test_invalid_epsilon(epsilon):
    with pytest.raises(ValueError):
        from_spec({"family":"deterministic","value":0}).validate_moment(epsilon)


@pytest.mark.parametrize("spec", [
    {"family":"pareto","shape":1,"scale":1},
    {"family":"pareto","shape":3,"scale":0},
    {"family":"student_t","df":1,"location":0,"scale":1},
    {"family":"student_t","df":3,"location":0,"scale":-1},
    {"family":"rare_spike","p":1.1,"spike_value":5,"background_value":0},
    {"family":"deterministic","value":float("inf")},
])
def test_invalid_distributions(spec):
    with pytest.raises(ValueError):
        from_spec(spec)


def test_sampling_reproducibility_independence_and_actual_student_t():
    d = from_spec({"family":"student_t","df":1.5,"location":.25,"scale":2})
    first = d.sample(np.random.default_rng(21), 5000)
    np.testing.assert_array_equal(first, d.sample(np.random.default_rng(21), 5000))
    np.testing.assert_array_equal(first, .25+2*np.random.default_rng(21).standard_t(1.5,5000))
    other = d.sample(np.random.default_rng(22), 5000)
    assert not np.array_equal(first, other)
    # Bounded ranks avoid a spurious correlation check driven by heavy outliers.
    assert abs(np.corrcoef(np.argsort(np.argsort(first)), np.argsort(np.argsort(other)))[0,1]) < .05
    p = from_spec({"family":"pareto","shape":3,"scale":2,"shift":-1})
    np.testing.assert_array_equal(p.sample(np.random.default_rng(9),100), 2*(1+np.random.default_rng(9).pareto(3,100))-1)


def test_analytic_assumption_certificates():
    positive = from_spec({"family":"deterministic","value":1})
    negative = from_spec({"family":"deterministic","value":-1})
    shifted_t = from_spec({"family":"student_t","df":3,"location":-.25,"scale":1})
    assert sign_assumption([positive,negative])["status"] == "violated"
    assert sign_assumption([negative,shifted_t])["status"] == "established"
    shifted_pareto = from_spec({"family":"pareto","shape":3,"scale":1,"shift":-4})
    assert sign_assumption([shifted_pareto])["status"] == "not_established"
