import json
from pathlib import Path
import numpy as np
import pytest
from experiments.run import RewardTape, simulate, validate_config, algorithm_entropy
from experiments.distributions import from_spec
from experiments.plots import interval, summarize, paired_summaries


CONFIG = json.loads(Path('configs/smoke.json').read_text())


@pytest.mark.parametrize("spec",CONFIG['algorithms'])
@pytest.mark.parametrize("horizon",[1,2,17,100,2000])
def test_exact_horizon_and_gap_decomposition(spec,horizon):
    instance = CONFIG['instances'][2]  # P3, gap=1.5.
    record, arrays = simulate(instance,spec,horizon,0,21,CONFIG['etc_calibrations'])
    assert record['status'] == 'ok', record.get('error')
    assert record['completed_pulls'] == horizon
    assert sum(record['pull_counts']) == horizon
    assert len(arrays['actions']) == horizon
    assert record['final_regret'] == pytest.approx(np.dot(record['pull_counts'],record['gaps']))
    np.testing.assert_allclose(arrays['cumulative_pseudo_regret'],np.cumsum(np.array(record['gaps'])[arrays['actions']]))
    if spec['type'] == 'adar_ucb':
        np.testing.assert_array_equal(arrays['actions'][:2*(horizon//2):2],arrays['actions'][1:2*(horizon//2):2])
        assert record['diagnostics']['paired_selections'] == horizon//2
        assert (record['diagnostics']['odd_tail_arm'] is not None) == bool(horizon%2)


@pytest.mark.parametrize("spec",CONFIG['algorithms'])
def test_equal_means_zero_regret(spec):
    instance = {'id':'equal','epsilon':1,'arms':[{'family':'deterministic','value':3}]*3}
    record,arrays = simulate(instance,spec,121,0,21,CONFIG['etc_calibrations'])
    assert record['status'] == 'ok'
    assert record['final_regret'] == 0
    assert record['optimal_pull_fraction'] == 1
    assert np.all(arrays['cumulative_pseudo_regret'] == 0)


def test_independent_arm_streams_paired_nth_reward_and_horizon_namespace():
    d = from_spec({'family':'student_t','df':1.5,'location':0,'scale':1})
    left = RewardTape([d,d],100,41,'paired',0)
    right = RewardTape([d,d],100,41,'paired',0)
    left0 = np.concatenate([left.pull(0,2),left.pull(0,3)])
    left1 = left.pull(1,4)
    right1 = np.concatenate([right.pull(1,1),right.pull(1,3)])
    right0 = right.pull(0,5)
    np.testing.assert_array_equal(left0,right0)
    np.testing.assert_array_equal(left1,right1)
    assert not np.array_equal(left0[:4],left1)
    assert not np.array_equal(left0,RewardTape([d,d],100,42,'paired',0).pull(0,5))
    assert not np.array_equal(left0,RewardTape([d,d],101,41,'paired',0).pull(0,5))
    assert algorithm_entropy(41,'paired',100,0,'a') != algorithm_entropy(41,'paired',100,0,'b')


def test_reproducible_trajectories_changed_seeds_and_rewards():
    spec=CONFIG['algorithms'][3]  # uniINF has algorithmic randomness.
    args=(CONFIG['instances'][3],spec,400,0,41,CONFIG['etc_calibrations'])
    a,aa=simulate(*args,save_rewards=True)
    b,bb=simulate(*args,save_rewards=True)
    c,cc=simulate(*args[:4],42,*args[5:],save_rewards=True)
    for name in aa:
        np.testing.assert_array_equal(aa[name],bb[name])
    assert not np.array_equal(aa['actions'],cc['actions'])
    assert not np.array_equal(aa['rewards'],cc['rewards'])


def test_config_and_missing_failed_run_accounting():
    validate_config(CONFIG)
    instance, spec = CONFIG['instances'][0],CONFIG['algorithms'][0]
    record,_=simulate(instance,spec,64,0,41,CONFIG['etc_calibrations'])
    summaries=summarize(CONFIG,[record])
    row=next(r for r in summaries if r['instance']==instance['id'] and r['algorithm']==spec['id'] and r['horizon']==64)
    assert row['successful_runs']==1
    assert row['expected_repetitions']==2
    assert row['final_regret_ci95_low'] is None
    assert len(paired_summaries(CONFIG,[record])) > 0


def test_normal_interval_manual():
    ci=interval([1,2,3])
    assert ci['mean']==2 and ci['std']==1
    assert ci['ci95_low']==pytest.approx(2-1.96/np.sqrt(3))
    assert interval([])['mean'] is None
