import math
import numpy as np
import pytest
from scipy.optimize import brentq
from experiments.algorithms import (AdaRETC, AdaRUCB, UniINF, SortedMoments, argmax,
    etc_schedule, median_of_means, trimming_threshold, trimmed_statistics,
    ftrl_probabilities, make_algorithm, NumericalError)


def sorted_data(values):
    d = SortedMoments()
    for x in values:
        d.append(x)
    return d


@pytest.mark.parametrize("epsilon", [.1,.4,1])
@pytest.mark.parametrize("k,horizon", [(2,11),(2,2000),(5,10000),(20,19)])
def test_exact_etc_schedule(epsilon, k, horizon):
    a = (1+epsilon)/(1+2*epsilon)
    q = epsilon/(1+2*epsilon)
    schedule = etc_schedule(k,horizon,epsilon=epsilon)
    assert schedule.alpha == a
    assert schedule.q == q
    assert schedule.beta == a
    blocks = math.ceil(8*math.log(k*horizon**3))
    assert schedule.blocks == blocks
    assert schedule.exploration_length == min(horizon,k*blocks+math.ceil(k**q*horizon**a))
    free = etc_schedule(k,horizon,order_free=True)
    assert free.exploration_length == min(horizon,k*blocks+math.ceil(k**(1/3)*horizon**(2/3)))


def test_etc_round_robin_and_commit_lower_median():
    a = AdaRETC(2,2000,np.random.default_rng(1),epsilon=1)
    length = a.schedule.exploration_length
    for t in range(length):
        arm = a.select()
        assert arm == t%2
        a.observe(arm,[1 if arm==0 else 2])
    assert a.select() == 1
    assert a.diagnostics()["entered_commitment"]
    assert max(map(len,a.samples))-min(map(len,a.samples)) <= 1
    saturated = AdaRETC(2,9,np.random.default_rng(1),order_free=True)
    for t in range(9):
        arm = saturated.select()
        assert arm == t%2
        saturated.observe(arm,[0])
    assert saturated.committed_arm is None
    assert not saturated.diagnostics()["entered_commitment"]


def test_mom_consecutive_blocks_discard_leftovers_even_and_odd():
    # Consecutive block means 1, 10, 100, 1000; last sample is discarded.
    assert median_of_means([0,2,9,11,99,101,999,1001,-1e12],4) == 10
    assert median_of_means([0,2,9,11,99,101,-1e12],3) == 10
    with pytest.raises(ValueError):
        median_of_means([1,2],3)


@pytest.mark.parametrize("kwargs", [{"epsilon":.4,"alpha":.7},{"epsilon":.4,"alpha":1},
    {"epsilon":.4,"q":.3},{"epsilon":1,"q":-.1},{"epsilon":1,"block_coefficient":0},
    {"order_free":True,"epsilon":.4},{"order_free":True,"alpha":.8}])
def test_invalid_etc_calibration(kwargs):
    with pytest.raises(ValueError):
        etc_schedule(2,100,**kwargs)


def test_ties_first_and_seeded_random():
    assert argmax([3,3,0],np.random.default_rng(1)) == 0
    assert argmax([math.inf,math.inf],np.random.default_rng(1)) == 0
    rng1, rng2 = np.random.default_rng(9),np.random.default_rng(9)
    left = [argmax([3,3,0],rng1,"random") for _ in range(30)]
    assert left == [argmax([3,3,0],rng2,"random") for _ in range(30)]
    assert set(left) == {0,1}


def test_exact_threshold_manual_piecewise_update():
    data = sorted_data([0,0,1,2,3])
    # 1/M^2+4/M^2+1=2 => M=sqrt(5), between 2 and 3.
    assert trimming_threshold(data,2) == pytest.approx(math.sqrt(5))
    assert trimming_threshold(data,3) is None  # strict nonzero condition
    assert trimming_threshold(data,4) is None
    assert trimming_threshold(sorted_data([0]*100),1) is None
    assert trimming_threshold(data,0) is None
    mean, variance = trimmed_statistics(sorted_data([-3,-1,0,1,4]),2)
    # Trimmed observations [0,-1,0,1,0], denominator includes trimmed zeros.
    assert mean == 0
    assert variance == .5


def test_sorted_prefix_moments_against_direct_sums_after_capacity_growth():
    data = SortedMoments()
    values = np.random.default_rng(31).standard_t(1.5,800)
    for j,x in enumerate(values):
        data.append(x)
        if j%37 == 0 or j == len(values)-1:
            a,sums,squares = data.snapshot()
            expected = np.sort(values[:j+1])
            np.testing.assert_array_equal(a,expected)
            np.testing.assert_allclose(sums,np.r_[0,np.cumsum(expected)],rtol=1e-10,atol=1e-10)
            np.testing.assert_allclose(squares,np.r_[0,np.cumsum(expected**2)],rtol=1e-12,atol=1e-10)


@pytest.mark.parametrize("seed", range(5))
def test_threshold_against_independent_bracketed_solver(seed):
    rng = np.random.default_rng(seed)
    x = np.abs(rng.standard_t(1.5,400))
    x[::3] = 0
    for target in [.1,2,15.3,250]:
        reference = brentq(lambda m:np.minimum((x/m)**2,1).sum()-target,
                           min(x[x>0])/2, np.linalg.norm(x)/math.sqrt(target)*2,
                           xtol=1e-12,rtol=1e-13)
        root = trimming_threshold(sorted_data(x),target)
        assert root == pytest.approx(reference,rel=2e-12,abs=2e-12)


def test_adar_ucb_manual_index_and_dataset_split():
    a = AdaRUCB(2,1000,np.random.default_rng(0))
    for j in range(200):
        a.observe(0,[(-1)**j,2])
    log_delta = 3*math.log(201)
    threshold = 2*math.sqrt(200/(a.c*log_delta))
    assert threshold > 2
    expected = math.sqrt(2*(200/199)*log_delta/200)+10*threshold*log_delta/200
    scores = a.indices()
    assert scores[0] == pytest.approx(expected)
    assert math.isinf(scores[1])
    assert a.mean_data[0].values[:100] == [-1.0]*100
    assert a.threshold_data[0].values == [2.0]*200
    assert a.counts.tolist() == [200,0]
    assert a.tau == 201


def test_nonexistent_threshold_preserves_infinite_index_in_constant_discrepancy_region():
    a = AdaRUCB(2,1000,np.random.default_rng(0))
    for _ in range(70):
        a.observe(0,[1,1])
        a.observe(1,[0,0])
    a.tau = 100
    # Corrected printed 4*log(tau^3) guard passes, but c*log(tau^3) fails.
    assert 4*3*math.log(100) < 70 < a.c*3*math.log(100)
    assert np.all(np.isinf(a.indices()))
    assert a.select() == 0


@pytest.mark.parametrize("k", [2,3,5,20])
def test_ftrl_simplex_and_kkt(k):
    rng = np.random.default_rng(k)
    for scale in [.01,1,100,1e6]:
        losses = rng.normal(size=k)*scale
        s = 4.0
        x = ftrl_probabilities(losses,s)
        assert np.all(x > 0)
        assert x.sum() == pytest.approx(1,abs=1e-10)
        multipliers = losses-s/x
        assert np.ptp(multipliers) < 1e-8*max(1,abs(losses).max())
        np.testing.assert_allclose(x,ftrl_probabilities(losses+101,s),rtol=1e-9,atol=1e-11)


def test_ftrl_manual_two_arm_solution():
    np.testing.assert_allclose(ftrl_probabilities([0,0],4),[.5,.5])
    # d=(8-0)/4=2, so p_0=1-1/sqrt(2).
    np.testing.assert_allclose(ftrl_probabilities([8,0],4),[1-1/math.sqrt(2),1/math.sqrt(2)])
    # General scalar solver: with equal losses on three arms the optimum is uniform.
    np.testing.assert_allclose(ftrl_probabilities([-3,-3,-3],4),[1/3]*3)


def test_uniinf_manual_skipping_clipping_and_learning_rate():
    a = UniINF(2,10,np.random.default_rng(0))
    a.select()  # Initial x=(1/2,1/2); threshold=4/(4*.5)=2.
    a.observe(0,[1])  # ell=-1 retained; importance estimate=-2.
    np.testing.assert_allclose(a.losses,[-2,0])
    assert a.s == pytest.approx(math.sqrt(16+.25/(2*math.log(10))))
    assert a.skipped == 0
    b = UniINF(2,10,np.random.default_rng(0))
    b.select()
    b.observe(1,[2])  # equality is skipped, but clipped loss -2 grows S.
    np.testing.assert_allclose(b.losses,[0,0])
    assert b.skipped == 1
    assert b.s == pytest.approx(math.sqrt(16+1/(2*math.log(10))))
    c = UniINF(2,10,np.random.default_rng(0))
    c.select()
    c.observe(0,[-100])  # Negative rewards become positive losses; still skipped.
    assert c.skipped == 1 and c.clipped == 1
    assert c.s == b.s


def test_no_true_order_access_and_no_theoretical_constant_substitution():
    profiles = {"theoretical":{"block_coefficient":8,"budget_multiplier":1}}
    spec = {"type":"adar_etc_free","calibration":"theoretical"}
    a = make_algorithm(spec,2,2000,np.random.default_rng(0),object(),profiles)
    assert a.schedule.beta == 2/3
    for kind in ["adar_ucb","uniinf"]:
        make_algorithm({"type":kind},2,20,np.random.default_rng(0),object(),profiles)
    with pytest.raises(ValueError):
        make_algorithm({**spec,"parameters":{"epsilon":.4}},2,20,np.random.default_rng(0),.4,profiles)
    with pytest.raises(ValueError):
        make_algorithm({**spec,"parameters":{"block_coefficient":1}},2,20,np.random.default_rng(0),.4,profiles)


def test_numerical_failure_is_explicit():
    with pytest.raises(NumericalError):
        ftrl_probabilities([float("nan"),0],4)
