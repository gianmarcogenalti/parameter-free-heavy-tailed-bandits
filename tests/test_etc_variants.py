"""Regression checks for the equality/difference of the two ETC calibrations."""
import copy
import json
from pathlib import Path
import numpy as np
import pytest
from analysis.check_etc import ceil_root, reference_schedule
from experiments.algorithms import etc_schedule
from experiments.run import simulate


@pytest.mark.parametrize('value,degree,expected',[(8000000,3,200),(8000001,3,201),(7999999,3,200)])
def test_integer_reference_handles_exact_power_boundaries(value,degree,expected):
    assert ceil_root(value,degree)==expected


@pytest.mark.parametrize('horizon,blocks,known_length,free_length',[
    (2000,188,807,576),(10000,227,1961,1039),
    (50000,266,5801,2242),(100000,282,9597,3279),
])
def test_independent_reference_for_known_order_and_endpoint(horizon,blocks,known_length,free_length):
    assert reference_schedule(2,horizon,.4)==(blocks,known_length)
    assert reference_schedule(2,horizon,1)==(blocks,free_length)
    known=etc_schedule(2,horizon,epsilon=.4)
    free=etc_schedule(2,horizon,order_free=True)
    assert known.exploration_length==known_length
    assert free.exploration_length==free_length
    assert etc_schedule(2,horizon,epsilon=1)==free


def test_changing_supplied_order_changes_known_policy_only():
    config=json.loads(Path('configs/assumption_validation.json').read_text())
    instance=copy.deepcopy(next(i for i in config['instances'] if i['id']=='P_a3_b5'))
    results={}
    for epsilon in [1,.4]:
        instance['epsilon']=epsilon
        for spec in config['algorithms'][:2]:
            record,arrays=simulate(instance,spec,2000,0,41,config['etc_calibrations'],save_rewards=True)
            assert record['status']=='ok'
            results[epsilon,spec['id']]=record,arrays
    # At the endpoint even independent learner RNG seeds produce identical
    # actions, because both policies use the same deterministic tie rule.
    for key in ['actions','cumulative_pseudo_regret','rewards']:
        np.testing.assert_array_equal(results[1,'etc_known_theoretical'][1][key],results[1,'etc_free_theoretical'][1][key])
        np.testing.assert_array_equal(results[1,'etc_free_theoretical'][1][key],results[.4,'etc_free_theoretical'][1][key])
    known1,aa=results[1,'etc_known_theoretical']
    known04,bb=results[.4,'etc_known_theoretical']
    assert known1['diagnostics']['exploration_length']==576
    assert known04['diagnostics']['exploration_length']==807
    assert known1['final_regret']==144
    assert known04['final_regret']==201.5
    assert not np.array_equal(aa['actions'],bb['actions'])
