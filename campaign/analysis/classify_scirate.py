import json, collections

A = {
"2604.01059": ["qec_codes","classical_simulation"],
"2602.05425": ["magic_nonstabilizerness","classical_simulation"],
"2602.04952": ["learning_tomography","metrology_sensing"],
"2604.01197": ["learning_tomography","open_systems_dynamics"],
"2604.01192": ["thermal_gibbs_mixing","continuous_variable_bosonic"],
"2604.00766": ["magic_nonstabilizerness","continuous_variable_bosonic"],
"2602.05058": ["learning_tomography","metrology_sensing"],
"2602.05956": ["quantum_algorithms_optimization","nisq_vqa_benchmarking"],
"2602.05343": ["open_systems_dynamics","fault_tolerance"],
"2602.05828": ["quantum_simulation_algorithms","entropy_divergences_hypothesis"],
"2602.05541": ["quantum_algorithms_optimization"],
"2602.05069": ["hamiltonian_complexity","quantum_simulation_algorithms"],
"2602.05777": ["quantum_simulation_algorithms","shannon_theory_channels"],
"2602.05154": ["nisq_vqa_benchmarking"],
"2602.05057": ["qkd_device_independent"],
"2604.01217": ["entropy_divergences_hypothesis","resource_theories_thermo"],
"2604.01205": ["quantum_algorithms_optimization","quantum_simulation_algorithms"],
"2604.01157": ["thermal_gibbs_mixing","continuous_variable_bosonic"],
"2602.05507": ["nonlocality_selftesting","foundations_causality"],
"2602.05223": ["continuous_variable_bosonic","magic_nonstabilizerness"],
"2602.04981": ["nisq_vqa_benchmarking","communication_distributed"],
"2602.05821": ["entropy_divergences_hypothesis"],
"2604.01040": ["qec_codes","fault_tolerance"],
"2604.00092": ["foundations_causality"],
"2602.04921": ["qec_codes","fault_tolerance"],
"2602.05916": ["nisq_vqa_benchmarking"],
"2604.01048": ["resource_theories_thermo","shannon_theory_channels"],
"2604.01022": ["quantum_algorithms_optimization"],
"2602.05900": ["tensor_networks_area_laws","classical_simulation"],
"2602.05521": ["entropy_divergences_hypothesis","shannon_theory_channels"],
"2602.05102": ["metrology_sensing"],
"2602.04961": ["topological_order_phases","open_systems_dynamics"],
"2604.00311": ["foundations_causality"],
"2602.06003": ["continuous_variable_bosonic"],
"2602.05912": ["thermal_gibbs_mixing","pseudorandomness_designs"],
"2602.05870": ["entropy_divergences_hypothesis","qkd_device_independent"],
"2602.05801": ["communication_distributed"],
"2602.05781": ["communication_distributed"],
"2602.05224": ["tensor_networks_area_laws","classical_simulation"],
"2602.05221": ["metrology_sensing"],
"2602.04966": ["qkd_device_independent"],
"2604.01095": ["foundations_causality"],
"2604.00413": ["metrology_sensing"],
"2604.00089": ["shannon_theory_channels"],
"2602.05994": ["open_systems_dynamics","topological_order_phases"],
"2602.05991": ["metrology_sensing"],
"2602.05973": ["foundations_causality","holography_black_holes"],
"2602.05972": ["qkd_device_independent"],
"2602.05959": ["nisq_vqa_benchmarking"],
"2602.05914": ["open_systems_dynamics","entanglement_theory"],
"2602.05288": ["nisq_vqa_benchmarking"],
"2602.05245": ["nisq_vqa_benchmarking"],
"2602.05206": ["qkd_device_independent","continuous_variable_bosonic"],
"2602.05166": ["topological_order_phases","quantum_simulation_algorithms"],
"2602.04969": ["open_systems_dynamics","entanglement_theory"],
"2602.04934": ["metrology_sensing","learning_tomography"],
"2604.01099": ["metrology_sensing"],
"2604.01063": ["nisq_vqa_benchmarking"],
"2604.01058": ["foundations_causality"],
"2604.00929": ["quantum_algorithms_optimization"],
"2604.00875": ["entanglement_theory"],
"2604.00711": ["learning_tomography","open_systems_dynamics"],
"2604.00434": ["communication_distributed"],
"2604.00164": ["resource_theories_thermo"],
"2604.00118": ["open_systems_dynamics"],
"2604.00051": ["foundations_causality","holography_black_holes"],
}

d = json.load(open('/home/tobias/Projects/QIP-submission/data/scirate/top_2026ytd.json'))
papers = d['papers']
assert len(papers) == 66
miss = [p['arxiv_id'] for p in papers if p['arxiv_id'] not in A]
print('unassigned:', miss)

def tally(sel, weight=False):
    c = collections.Counter()
    for p in sel:
        w = p['scites'] if weight else 1
        for t in A[p['arxiv_id']]:
            c[t] += w
    return c

all_c = tally(papers)
top25 = [p for p in papers if p['rank'] <= 25]
t25 = tally(top25)
t10 = tally([p for p in papers if p['rank'] <= 10])
w = tally(papers, weight=True)
tot_scites = sum(p['scites'] for p in papers)

trends = json.load(open('/home/tobias/Projects/QIP-submission/campaign/analysis/topic_trends.json'))['topics']
rows = []
for k, v in trends.items():
    rows.append((k, v['label'], all_c[k], t25[k], t10[k], w[k], round(100*w[k]/tot_scites,1),
                 v['recent_2025_2026']['share_pct'], v['ratio_recent_over_base'], v['slope_pp_per_year']))
rows.sort(key=lambda r: (-r[5], -r[2]))
print(f"{'topic':32s} {'all66':>5} {'top25':>5} {'top10':>5} {'scitewt':>7} {'scite%':>6} {'QIPrecent%':>10} {'ratio':>5} {'slope':>6}")
for r in rows:
    print(f"{r[0]:32s} {r[2]:5d} {r[3]:5d} {r[4]:5d} {r[5]:7d} {r[6]:6.1f} {r[7]:10.2f} {r[8]:5.2f} {r[9]:6.2f}")
print('total scites', tot_scites, 'top10 scites', sum(p['scites'] for p in papers if p['rank']<=10))
json.dump(A, open('/home/tobias/Projects/QIP-submission/analysis/scirate_topic_assignments.json','w'), indent=1)
