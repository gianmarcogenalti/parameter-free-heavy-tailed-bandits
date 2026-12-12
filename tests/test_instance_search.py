import math
import numpy as np
import pytest
from analysis.instance_search import differences, simultaneous_interval


def test_pairing_uses_repetition_ids_instead_of_storage_order():
    lookup={}
    for r,value in [(2,7),(0,3),(1,5)]:
        lookup['case','etc',100,r]={'final_regret':value}
    for r,value in [(1,6),(2,8),(0,4)]:
        lookup['case','other',100,r]={'final_regret':value}
    np.testing.assert_array_equal(differences(lookup,'case',100,3,'etc','other'),[-1,-1,-1])


def test_manual_t_interval_and_simultaneous_correction_change_decision():
    values=[-1,-2,-3,-4]
    # Mean=-2.5, sample variance=5/3, t_(.975,3)=3.182446305284263.
    unadjusted=simultaneous_interval(values,1)
    assert unadjusted['simultaneous_high']==pytest.approx(-2.5+3.182446305284263*math.sqrt(5/3)/2)
    assert unadjusted['etc_advantage_confirmed']
    adjusted=simultaneous_interval(values,20)
    assert adjusted['critical_t']>unadjusted['critical_t']
    assert adjusted['simultaneous_high']>0
    assert not adjusted['etc_advantage_confirmed']
    exact=simultaneous_interval([-100]*100,20)
    assert exact['simultaneous_low']==exact['simultaneous_high']==-100
    assert exact['etc_advantage_confirmed']


@pytest.mark.parametrize('values,comparisons,alpha',[([1],20,.05),([1,float('nan')],20,.05),([1,2],0,.05),([1,2],20,1)])
def test_insufficient_or_invalid_inference_is_explicit(values,comparisons,alpha):
    with pytest.raises(ValueError):
        simultaneous_interval(values,comparisons,alpha)
