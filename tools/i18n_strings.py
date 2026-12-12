"""Write every text of the level paths as the HTML the pages show, for polyglot's tools/seed_json.py.

Usage: DB_PATH=/tmp/x.db ../epitadoomscrolling/.venv/bin/python tools/i18n_strings.py OUT.json
"""
import json
import os
import sys
import tempfile
from pathlib import Path

os.environ.setdefault('DB_PATH', os.path.join(tempfile.mkdtemp(), 'i18n.db'))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app import render_markdown_with_math as md  # noqa: E402
from levels import copie_lignes, formula_sheet, load_parcours, versions  # noqa: E402


def strings():
    for data in load_parcours().values():
        titre = data['subject']['titre']
        yield titre
        yield f'<p>% de toutes les formules de « {titre} » réussies</p><p>Fiche du chapitre : {titre}</p>'
        for n in data['notions']:
            yield n['titre']
            yield from (md(n[k]) for k in ('formule', 'exemple', 'cours'))
        for q in data['quiz']:
            yield md(q['q'])
            yield from (md(c) for c in q.get('choix', []))
        for lvl in data['levels']:
            yield f"<p>Niveau {lvl['n']} : {lvl['titre']}</p><p>Niveau {lvl['n']} · {titre}</p>"
            yield lvl['titre']
            for exo in lvl['exos']:
                for v in versions(exo):
                    yield md(v['enonce'])
                    yield md(v['sol'])
                    yield from (md(f'- {f}') for f in v.get('formules', '').split(' · ') if f)
                    yield from (md(c) for c in v.get('choix', []))
                    yield from (md(t) for line in copie_lignes(v) or [] for t in line if t)
    yield from (s['html'] for s in formula_sheet())


if __name__ == '__main__':
    out = list(dict.fromkeys(strings()))
    Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
    print(len(out), 'texts')
