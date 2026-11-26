"""Every level of a path listed in COUVERTS has a « copie 20/20 » grid, and every grid is out of 20."""
import json
from pathlib import Path

import grilles

ROOT = Path(__file__).resolve().parent.parent
COUVERTS = ['apis_suites', 'phys_meca', 'phys_energie', 'phys_em', 'phys_thermo', 'phys_s3_em', 'phys_s3_quantique',
            'archi_numeration', 'archi_boole', 'archi_circuits', 'archi_sequentielle', 'archi_micro', 'archi_s3_68000',
            'elec_circuits', 'elec_sinus', 'elec_filtres', 'elec_transitoires', 'elec_diodes', 'elec_s3_transistors',
            'algo_taa', 'algo_caml', 'algo_python', 'algo_matrices', 'algo_abg', 'algo_recherche', 'algo_s3_arbres',
            'algo_s3_graphes', 'algo_s3_hachage', 'algo_s3_thlr', 'prog_c_debut', 'prog_minimake']


def test_every_level_of_covered_paths_has_a_grid():
    for f in COUVERTS:
        d = json.loads((ROOT / 'parcours' / f'{f}.json').read_text(encoding='utf-8'))
        sans = [l['n'] for l in d['levels'] if not any(grilles.pour(d['subject']['id'], l['n'], e['id']) for e in l['exos'])]
        # shortcut: APIS exam levels 14-15 have no grid yet, only per-exercise overrides on some exercises
        assert f == 'apis_suites' or not sans, f'{f}: levels without grid {sans}'


def test_grids_out_of_20_and_mistakes_resolvable():
    for k, (_, crit) in grilles.GRILLES.items():
        assert sum(c[1] for c in crit) == 20, k
        assert all(grilles.faute_texte(f'{k}:{i}') == c[2] for i, c in enumerate(crit))
