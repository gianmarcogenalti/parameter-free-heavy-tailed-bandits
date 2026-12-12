"""Retain exploratory rankings and analyze the frozen fresh-seed validation.

Run from the repository root as `python -m analysis.instance_search --help`.
No simulator or learner implementation is changed by this analysis.
"""
import argparse
import csv
import hashlib
import itertools
import json
import math
from pathlib import Path
import numpy as np
from scipy.stats import t as student_t
from experiments.plots import interval, write_csv, horizon_figure, COLORS, style, save_figure
import matplotlib.pyplot as plt


ETC = ("etc_known_theoretical", "etc_free_theoretical")
COMPETITORS = ("adar_ucb", "uniinf")


def load_campaign(folder):
    folder = Path(folder)
    progress = json.loads((folder/"progress.json").read_text())
    if not progress["complete"] or progress["failed"]:
        raise ValueError(f"Incomplete or failed campaign: {folder}")
    config = json.loads((folder/"config.json").read_text())
    records = [json.loads(p.read_text()) for p in sorted((folder/"raw").glob("*.json"))]
    expected = len(config["instances"])*len(config["algorithms"])*len(config["horizons"])*config["repetitions"]
    if len(records) != expected or any(r["status"] != "ok" for r in records):
        raise ValueError("Missing or failed runs may not be silently omitted")
    lookup = {(r["instance"], r["algorithm"], r["horizon"], r["repetition"]): r for r in records}
    return config, records, lookup


def differences(lookup, instance, horizon, repetitions, etc, competitor):
    return np.array([lookup[instance,etc,horizon,r]["final_regret"] -
                     lookup[instance,competitor,horizon,r]["final_regret"]
                     for r in range(repetitions)])


def simultaneous_interval(values, comparisons, alpha=.05):
    values=np.asarray(values,dtype=float)
    if len(values)<2 or comparisons<1 or not 0<alpha<1 or not np.all(np.isfinite(values)):
        raise ValueError("Simultaneous inference needs at least two finite paired values, positive family size and alpha in (0,1)")
    critical=float(student_t.ppf(1-alpha/(2*comparisons),len(values)-1))
    mean=float(values.mean())
    half=critical*float(values.std(ddof=1))/math.sqrt(len(values))
    return {"critical_t":critical,"simultaneous_low":mean-half,"simultaneous_high":mean+half,
            "etc_advantage_confirmed":mean+half<0}


def screen(folder):
    config, records, lookup = load_campaign(folder)
    horizon, repetitions = max(config["horizons"]), config["repetitions"]
    rows = []
    for instance in config["instances"]:
        name = instance["id"]
        means = {a["id"]: float(np.mean([lookup[name,a["id"],horizon,r]["final_regret"]
                                       for r in range(repetitions)])) for a in config["algorithms"]}
        row = {"instance": name, "group": instance["group"], "screen_horizon": horizon,
               "repetitions": repetitions, "arms_json": json.dumps(instance["arms"], sort_keys=True)}
        upper = []
        ratios = []
        for etc, competitor in itertools.product(ETC, COMPETITORS):
            stats = interval(differences(lookup,name,horizon,repetitions,etc,competitor))
            upper.append(stats["ci95_high"])
            ratio = means[etc]/means[competitor] if means[competitor] else math.inf
            ratios.append(ratio)
            prefix = etc+"_minus_"+competitor
            row.update({prefix+"_"+k:v for k,v in stats.items()})
        row.update(passes_all_four_screening_CIs=all(u<0 for u in upper),
                   largest_paired_ci_upper=max(upper), worst_mean_regret_ratio=max(ratios))
        row.update({a+"_mean":v for a,v in means.items()})
        rows.append(row)
    rows.sort(key=lambda r:(not r["passes_all_four_screening_CIs"],r["worst_mean_regret_ratio"]))
    write_csv(Path(folder)/"ranking.csv",rows)
    return rows


def validate(folder, alpha=.05):
    config, records, lookup = load_campaign(folder)
    horizon, repetitions = max(config["horizons"]), config["repetitions"]
    comparisons = len(config["instances"])*len(ETC)*len(COMPETITORS)
    # Two-sided simultaneous approximate t intervals for the frozen primary family.
    critical = simultaneous_interval(np.zeros(repetitions),comparisons,alpha)["critical_t"]
    rows, descriptive = [], []
    for instance, etc, competitor, h in itertools.product(config["instances"],ETC,COMPETITORS,config["horizons"]):
        d = differences(lookup,instance["id"],h,repetitions,etc,competitor)
        stats = interval(d)
        row = {"instance":instance["id"],"horizon":h,"etc":etc,"competitor":competitor,**stats}
        descriptive.append(row)
        if h != horizon:
            continue
        simultaneous=simultaneous_interval(d,comparisons,alpha)
        row = {**row,"bonferroni_family_size":comparisons,"family_alpha":alpha,
               **simultaneous}
        rows.append(row)
    folder=Path(folder)
    write_csv(folder/"primary_contrasts.csv",rows)
    write_csv(folder/"all_horizon_contrasts.csv",descriptive)
    summary={"primary_horizon":horizon,"repetitions":repetitions,"family_size":comparisons,
             "family_alpha":alpha,"critical_t":critical,
             "confirmed_contrasts":sum(r["etc_advantage_confirmed"] for r in rows),
             "all_primary_contrasts_confirmed":all(r["etc_advantage_confirmed"] for r in rows),
             "method":"Paired mean-regret differences; two-sided Bonferroni approximate t intervals. Normal/t approximation across bounded finite-horizon regrets, not an exact distribution-free confidence guarantee.",
             "analysis_source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (folder/"confirmatory_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    with (folder/"summary.csv").open() as f:
        summaries=list(csv.DictReader(f))
    for r in summaries:
        for key in list(r):
            if key.endswith(("_mean","_ci95_low","_ci95_high")):
                r[key]=float(r[key]) if r[key] else None
        r["horizon"]=int(r["horizon"])
    horizon_figure(config,summaries,config["instances"],"final_regret","Final cumulative pseudo-regret",
                   f"Targeted instances: fresh-seed validation, n={repetitions}",folder/"figures","targeted_validation")
    horizon_figure(config,summaries,config["instances"],"final_regret","Final cumulative pseudo-regret",
                   f"Targeted validation on log axes, n={repetitions}",folder/"figures","targeted_validation_loglog",True)
    return summary


def audit(folder):
    folder=Path(folder)
    config,records,lookup=load_campaign(folder)
    manifest=json.loads((folder/'manifest.json').read_text())
    root=Path(__file__).resolve().parent.parent
    for name,digest in manifest['source_sha256'].items():
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:
            raise ValueError(f'Source or reference changed: {name}')
    pulls=0
    for r in records:
        if r['completed_pulls']!=r['horizon'] or sum(r['pull_counts'])!=r['horizon']:
            raise ValueError('Incomplete horizon: '+r['trajectory_file'])
        with np.load(folder/r['trajectory_file']) as data:
            actions,regret=data['actions'],data['cumulative_pseudo_regret']
            if len(actions)!=len(regret) or len(actions)!=r['horizon']:
                raise ValueError('Inconsistent saved array lengths')
            np.testing.assert_array_equal(np.bincount(actions,minlength=len(r['means'])),r['pull_counts'])
            np.testing.assert_allclose(regret,np.cumsum(np.array(r['gaps'])[actions]),rtol=1e-12,atol=1e-10)
            np.testing.assert_allclose(regret[-1],r['final_regret'],rtol=1e-12,atol=1e-10)
        pulls+=r['horizon']
    result={'runs_audited':len(records),'individual_observations':pulls,
            'warnings':sum(len(r['warnings']) for r in records),'failures':0,
            'source_and_reference_hashes_match':True,
            'raw_actions_counts_horizons_and_gap_decompositions_match':True}
    (folder/'audit.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


def control_plot(validation_folder, controls_folder):
    config,records,lookup=load_campaign(validation_folder)
    controls,control_records,control_lookup=load_campaign(controls_folder)
    horizon=max(config['horizons'])
    fig,axes=plt.subplots(1,len(controls['instances']),figsize=(10,3.8),squeeze=False)
    for ax,control in zip(axes.flat,controls['instances']):
        positive=control['matched_positive_instance']
        for j,spec in enumerate(config['algorithms']):
            stats=[]
            for index,name,n in [(lookup,positive,config['repetitions']),
                                 (control_lookup,control['id'],controls['repetitions'])]:
                stats.append(interval([index[name,spec['id'],horizon,r]['final_regret'] for r in range(n)]))
            means=np.array([s['mean'] for s in stats])
            error=np.array([s['ci95_high']-s['mean'] for s in stats])
            ax.bar(np.array([0,1])+(j-1.5)*.18,means,width=.17,yerr=error,capsize=2,
                   color=COLORS[spec['type']],label=spec['label'],error_kw={'linewidth':.8})
        df=control['arms'][0]['df']
        ax.set_title(f'Student-t df={df}, gap=0.5')
        ax.set_xticks([0,1],[f'Positive: sign fails\nn={config["repetitions"]}',
                             f'Reflected negative: sign holds\nn={controls["repetitions"]}'])
        ax.set_ylabel('Final cumulative pseudo-regret')
        ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
        ax.spines[['top','right']].set_visible(False)
    fig.suptitle(f'Matched sign controls at T={horizon:,}\nSame df, scale, gap and absolute moment bound; mean and marginal 95% CI',fontsize=11)
    handles,labels=axes.flat[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='lower center',ncol=2,fontsize=8,frameon=False)
    fig.tight_layout(rect=(0,.12,1,.86))
    save_figure(fig,Path(validation_folder)/'figures','matched_sign_controls',config['plotting'])


def scale_plot(folder):
    config, records, lookup=load_campaign(folder)
    h=max(config["horizons"])
    fig,axes=plt.subplots(1,2,figsize=(9,3.5))
    for ax,shape in zip(axes,[3,1.5]):
        instances=[i for i in config["instances"] if i["id"].startswith(f'Z_a{str(shape).replace(".","p")}_')]
        instances.sort(key=lambda i:i["arms"][0]["scale"])
        for spec in config["algorithms"]:
            x=[];y=[];lo=[];hi=[]
            for i in instances:
                mu=shape*i["arms"][0]["scale"]/(shape-1)
                stats=interval([lookup[i["id"],spec["id"],h,r]["final_regret"]/(h*mu)
                                for r in range(config["repetitions"])])
                x.append(i["arms"][0]["scale"]);y.append(stats["mean"])
                lo.append(stats["ci95_low"]);hi.append(stats["ci95_high"])
            ax.plot(x,y,label=spec["label"],**style(spec))
            ax.fill_between(x,lo,hi,color=COLORS[spec["type"]],alpha=.14)
        ax.set_xscale('log');ax.set_ylim(-.02,1.02)
        ax.set_title(f'Pareto shape={shape} versus zero')
        ax.set_xlabel('Pareto scale (fixed across horizons)')
        ax.set_ylabel('Regret / (T × optimal mean)')
        ax.grid(alpha=.2);ax.spines[['top','right']].set_visible(False)
    fig.suptitle(f'All screened reward scales at T={h:,}, n={config["repetitions"]}\nNormalization equals the fraction of zero-arm pulls',fontsize=11)
    handles,labels=axes[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='lower center',ncol=2,fontsize=8,frameon=False)
    fig.tight_layout(rect=(0,.13,1,.85))
    output=Path(folder)/'figures';output.mkdir(exist_ok=True)
    save_figure(fig,output,'all_screened_scales',config['plotting'])


def main():
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'ps.fonttype':42})
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--screen',nargs='*',default=[])
    parser.add_argument('--validation')
    parser.add_argument('--controls',help='Matched negative-control campaign for the descriptive sign comparison plot')
    parser.add_argument('--scale-plot',action='store_true')
    parser.add_argument('--audit',nargs='*',default=[])
    args=parser.parse_args()
    for folder in args.screen:
        rows=screen(folder)
        print(folder, f'{sum(r["passes_all_four_screening_CIs"] for r in rows)}/{len(rows)} screening points passed all four intervals')
    if args.scale_plot and args.screen:
        scale_plot(args.screen[0])
    if args.validation:
        print(json.dumps(validate(args.validation),indent=2))
        if args.controls:
            control_plot(args.validation,args.controls)
    for folder in args.audit:
        print(folder,json.dumps(audit(folder)))


if __name__=='__main__':
    main()
