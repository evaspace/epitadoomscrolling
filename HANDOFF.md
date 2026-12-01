# Handoff — 2026-11-26
## Goal
Extend the « copie 20/20 » method mode (teacher grids out of 20, ticked after the paper copy) from APIS suites to every path. Rule from the user: no criterion without a source (official corrections first).

## Done (worktree /opt/pierref/epitadoomscrolling-copie2020, branch feat/copie-2020-public, not pushed, not deployed)
- `grilles.py`: 139 grids, 601 levels mapped. Blocks: `GRILLES_PHYSIQUE` (grilles.py:122), `GRILLES_ARCHI` (:365), `GRILLES_ELEC` (:557), `GRILLES_ALGO` (:693), `GRILLES_PROG` (:876), `GRILLES_MATHS` (:910); mapping helper `_niveaux` (:1106), `NIVEAUX |=` (:1111). Each block's comment lists its sources.
- `tests/test_grilles.py` (new): every level of `COUVERTS` has a grid, every grid sums to 20, `test_every_path_is_covered` (only `bases_copie` excluded: one-tap `choix` reflexes).
- `README.md` « Method mode copie 20/20 » paragraph: what is covered and the sources.
- Commits: 717f48e physique, 4ed3f47 archi, b10a473 élec, 6c8be14 algo, 75706fe prog, a055ab9 maths.

## Current state
- Tests: grilles + levels + squelettes = 54 passed. Full suite: 172 passed, 5 failed in `tests/test_md_to_cards.py` (FileNotFoundError `/w/EPITA_Moodle_Notes_MD/...`), same before this work (folder absent in the worktree).
- Browser check done (2026-11-26): all 139 grids (criteria, mistake texts, titles) rendered with the page KaTeX: 0 error, no raw `$` or backtick. README has a screenshot (`docs/grille-copie-physique.png`, commit 9b156c5).
- Per-exercise copies (`COPIES`) complete for `apis_suites`, `apis_integrales` (230b331), `apis_edo`. Checks used (scratchpad, not in repo): boxed values vs sympy `ans` (parse_latex + antlr4 4.11), ODE solutions substituted back; KaTeX batch render in the browser. `x5` (integrales) now includes the `sin x` primitive (p9).
- Grid mismatch to fix: integrales level 1 (derivatives) uses `ma_primitive` (asks interval and derivative check); needs a derivative grid.

## Next steps
1. Write `COPIES` for the next maths paths (obm, dp, apef_*, ev, alm, maths_s3_*), then other subjects, starting with levels that have official corrections (`parcours/baremes.json`, `annales/md`).
2. Ask the user before pushing and before deploying (`tools/deploy.sh`).
3. Weak sources to tighten when corrections get transcribed: algo (none in annales/md), archi and élec (one S2 2020 correction each), THLR, diodes, prog-s1-c-debut (no EPITA material).

## Key facts
- Run tests: `docker run --rm -v "$PWD":/w -w /w --entrypoint sh epitadoomscrolling-app -c 'pip install -q pytest; python -m pytest -q -p no:cacheprovider tests/test_grilles.py tests/test_levels.py tests/test_squelettes.py'` (no pytest on the host).
- Hexadecimal in criteria goes in backticks, never inside `$` (read as LaTeX).
- Generic exam grids: `ph_probleme`, `ar_probleme`, `as_examen`, `el_probleme`, `al_probleme`, `ma_probleme`.
- Untracked `static/arbres/*.svg` in the worktree are not from this work: left alone.
- Previous HANDOFF.md (2026-11-14) is in git history (fd1be04).
