"""Independent checks of ETC calibration, saved trajectories and order access."""
import copy
import csv
from decimal import Decimal, localcontext, ROUND_CEILING
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import numpy as np
from experiments.algorithms import etc_schedule
from experiments.distributions import from_spec
from experiments.run import simulate


def ceil_root(value, degree):
    """Integer arithmetic, including when the exact root is an integer."""
    low, high = 0, 1 << ((value.bit_length()+degree-1)//degree)
    while low < high:
        middle = (low+high)//2
        if middle**degree >= value:
            high = middle
        else:
            low = middle+1
    return low


def reference_schedule(k, horizon, epsilon):
    """Balanced theoretical schedule without reusing the implementation formula.

    q+beta=1; for rational epsilon, ceil(K^q T^beta) is an integer
    root of the integer K^numerator(q) T^numerator(beta).
    """
    e = Fraction(str(epsilon))
    q, beta = e/(1+2*e), (1+e)/(1+2*e)
    denominator = q.denominator
    assert beta.denominator == denominator
    polynomial = ceil_root(k**q.numerator * horizon**beta.numerator, denominator)
    with localcontext() as context:
        context.prec = 70
        blocks = int((Decimal(8)*Decimal(k*horizon**3).ln()).to_integral_value(rounding=ROUND_CEILING))
    return blocks, min(horizon,k*blocks+polynomial)


def replay_estimates(record, instance):
    """Rebuild the exploration data from recorded seeds; sort block means directly."""
    k, horizon = len(instance['arms']), record['horizon']
    order = instance['epsilon'] if record['algorithm']=='etc_known_theoretical' else 1
    blocks, length = reference_schedule(k,horizon,order)
    estimates = []
    for arm,spec in enumerate(instance['arms']):
        n = (length+k-1-arm)//k
        rng = np.random.default_rng(np.random.SeedSequence(record['reward_seed_entropies'][arm]))
        samples = np.asarray(from_spec(spec).sample(rng,n))
        size = n//blocks
        block_means = [float(np.mean(samples[j*size:(j+1)*size])) for j in range(blocks)]
        estimates.append(sorted(block_means)[(blocks-1)//2])
    np.testing.assert_allclose(estimates,record['diagnostics']['estimates'],rtol=1e-12,atol=1e-12)
    assert int(np.argmax(estimates))==record['diagnostics']['committed_arm']


def counterfactual_check(config):
    """Change only the supplied order on a distribution admitting both orders."""
    instance = copy.deepcopy(next(i for i in config['instances'] if i['id']=='P_a3_b5'))
    horizon = 100000
    outputs = {}
    results = []
    for epsilon in [1,.4]:
        instance['epsilon'] = epsilon
        for spec in config['algorithms'][:2]:
            record,arrays = simulate(instance,spec,horizon,0,config['base_seed'],
                                     config['etc_calibrations'],save_rewards=True)
            assert record['status']=='ok',record['error']
            outputs[epsilon,spec['id']] = record,arrays
            results.append({'supplied_epsilon':epsilon,'algorithm':spec['id'],
                            'exploration_length':record['diagnostics']['exploration_length'],
                            'pull_counts':record['pull_counts'],'final_regret':record['final_regret']})
    for algorithm in ['etc_known_theoretical','etc_free_theoretical']:
        first,aa = outputs[1,algorithm]
        second,bb = outputs[.4,algorithm]
        assert first['reward_seed_entropies']==second['reward_seed_entropies']
        assert first['algorithm_seed_entropy']==second['algorithm_seed_entropy']
        equal = np.array_equal(aa['actions'],bb['actions'])
        if algorithm=='etc_free_theoretical':
            assert equal and first['diagnostics']==second['diagnostics']
            for key in aa: np.testing.assert_array_equal(aa[key],bb[key])
        else:
            assert not equal
            assert first['diagnostics']['exploration_length']!=second['diagnostics']['exploration_length']
    return results


def main():
    root = Path(__file__).resolve().parent.parent
    folder = root/'results/assumption_validation'
    output = root/'results/etc_sanity_check'
    output.mkdir(parents=True,exist_ok=True)
    config = json.loads((folder/'config.json').read_text())
    manifest = json.loads((folder/'manifest.json').read_text())
    for name,digest in manifest['source_sha256'].items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
    details = []
    equal_pairs, distinct_pairs, estimator_replays = 0, 0, 0
    for instance in config['instances']:
        k = len(instance['arms'])
        for horizon in config['horizons']:
            for repetition in range(config['repetitions']):
                records,arrays = [],[]
                for algorithm in ['etc_known_theoretical','etc_free_theoretical']:
                    p = folder/'raw'/f'{instance["id"]}__{algorithm}__T{horizon}__r{repetition:04d}.json'
                    r = json.loads(p.read_text())
                    assert r['status']=='ok' and not r['warnings']
                    order = instance['epsilon'] if algorithm=='etc_known_theoretical' else 1
                    b,length = reference_schedule(k,horizon,order)
                    schedule = etc_schedule(k,horizon,epsilon=order)
                    assert (schedule.blocks,schedule.exploration_length)==(b,length)
                    assert (r['diagnostics']['blocks'],r['diagnostics']['exploration_length'])==(b,length)
                    with np.load(folder/r['trajectory_file']) as data:
                        saved = {key:data[key] for key in data.files}
                    expected = np.empty(horizon,dtype=int)
                    expected[:length] = np.arange(length)%k
                    if length<horizon:
                        expected[length:] = r['diagnostics']['committed_arm']
                    np.testing.assert_array_equal(saved['actions'],expected)
                    np.testing.assert_allclose(saved['cumulative_pseudo_regret'],np.cumsum(np.array(r['gaps'])[expected]),rtol=1e-12,atol=1e-10)
                    if repetition in [0,1,99]:
                        replay_estimates(r,instance)
                        estimator_replays+=1
                    records.append(r);arrays.append(saved)
                first,second = records
                assert first['reward_seed_entropies']==second['reward_seed_entropies']
                identical = np.array_equal(arrays[0]['actions'],arrays[1]['actions'])
                if instance['epsilon']==1:
                    assert identical and first['diagnostics']==second['diagnostics']
                    assert first['pull_counts']==second['pull_counts']
                    np.testing.assert_array_equal(arrays[0]['cumulative_pseudo_regret'],arrays[1]['cumulative_pseudo_regret'])
                    equal_pairs+=1
                else:
                    assert first['diagnostics']['exploration_length']!=second['diagnostics']['exploration_length']
                    assert not identical
                    distinct_pairs+=1
                details.append({'instance':instance['id'],'epsilon':instance['epsilon'],'horizon':horizon,
                    'repetition':repetition,'known_L':first['diagnostics']['exploration_length'],
                    'free_L':second['diagnostics']['exploration_length'],'actions_identical':identical,
                    'known_regret':first['final_regret'],'free_regret':second['final_regret'],
                    'known_committed_arm':first['diagnostics']['committed_arm'],
                    'free_committed_arm':second['diagnostics']['committed_arm']})
    with (output/'paired_trajectories.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(details[0]));writer.writeheader();writer.writerows(details)
    result={'paired_saved_runs_checked':len(details),'epsilon_one_pairs_identical':equal_pairs,
            'epsilon_point_four_pairs_different':distinct_pairs,'independent_MoM_replays':estimator_replays,
            'reference_schedule':'Exact integer roots for the polynomial budget; 70-digit decimal logarithm for B.',
            'original_algorithm_and_reference_hashes_match':True,
            'counterfactual_epsilon_only_change':counterfactual_check(config),
            'status':'passed'}
    (output/'check.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
