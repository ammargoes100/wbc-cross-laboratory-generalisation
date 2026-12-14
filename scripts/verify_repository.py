"""Offline publication checks. Does not execute training or certify data privacy."""
from pathlib import Path
import ast
import csv
import hashlib
import json
import re
import statistics

ROOT = Path(__file__).resolve().parents[1]
errors = []
notebooks = list((ROOT / 'notebooks').rglob('*.ipynb'))
for path in notebooks:
    n = json.loads(path.read_text())
    for i, cell in enumerate(n['cells']):
        if cell.get('outputs') or cell.get('execution_count') is not None or cell.get('attachments'):
            errors.append(f'{path.name} cell {i}: embedded output/execution/attachment')
        if cell['cell_type'] == 'code':
            source = ''.join(cell['source'])
            # Archived IPython shell/magic lines are not Python syntax.
            source = '\n'.join('pass' if line.lstrip().startswith(('!', '%')) else line for line in source.splitlines())
            try:
                ast.parse(source)
            except SyntaxError as exc:
                errors.append(f'{path.name} cell {i}: {exc}')

patterns = [
    re.compile(r'gh[pousr]_[A-Za-z0-9]{20,}'),
    re.compile(r'github_pat_[A-Za-z0-9_]{20,}'),
    re.compile(r'AKIA[A-Z0-9]{16}'),
    re.compile(r'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----'),
    re.compile(r'(?i)(?:api_key|password|access_token)\s*[=:]\s*[\"\'][^\"\']{8,}[\"\']'),
    re.compile(r'/Users/[^/\s]+/'),
    re.compile(r'(?i)\ba\d{7}\b'),
]
for path in ROOT.rglob('*'):
    if not path.is_file() or '.git' in path.parts or '__pycache__' in path.parts:
        continue
    if path.stat().st_size > 10 * 1024 * 1024:
        errors.append(f'Oversized file: {path.relative_to(ROOT)}')
    if path.suffix.lower() in {'.pt', '.pth', '.npz', '.npy', '.zip', '.jpg', '.jpeg', '.dcm', '.tiff'}:
        errors.append(f'Excluded artifact type: {path.relative_to(ROOT)}')
    if path.suffix in {'.py', '.md', '.json', '.ipynb', '.csv', '.yml', '.txt'}:
        text = path.read_text()
        if path.name != 'verify_repository.py' and any(pattern.search(text) for pattern in patterns):
            errors.append(f'Potential secret/personal identifier: {path.relative_to(ROOT)}')
        if path.suffix == '.py':
            ast.parse(text)

for entry in json.loads((ROOT / 'docs/evidence-map.json').read_text()):
    p = ROOT / entry['path']
    assert p.is_file(), entry['path']
    if 'member_sha256' in entry:
        assert hashlib.sha256(p.read_bytes()).hexdigest() == entry['member_sha256'], entry['path']

def rows(name):
    with (ROOT / name).open() as f:
        return list(csv.DictReader(f))
rev4 = {r['experiment']: r for r in rows('results/rev4/rev4_multiseed_summary.csv')}
rev5 = {r['experiment']: r for r in rows('results/rev5/three_seed_summary_display.csv')}
assert len(rev5) == 14
per_seed = rows('results/rev4/rev4_multiseed_testA.csv')
for key, old in rev4.items():
    selected = [r for r in per_seed if r['experiment'] == key]
    assert {int(r['seed']) for r in selected} == {42, 123, 2026}
    for prefix, column in [('PBC', 'PBC_test_macro_f1'), ('TestA', 'TestA_macro_f1')]:
        values = [float(r[column]) for r in selected]
        assert abs(statistics.mean(values) - float(old[prefix + '_mean'])) < 1e-12
        assert abs(statistics.stdev(values) - float(old[prefix + '_sd'])) < 1e-12
    for metric in ['PBC_mean', 'PBC_sd', 'TestA_mean', 'TestA_sd']:
        assert abs(float(old[metric]) - float(rev5[key][metric])) <= 0.000051, (key, metric)
for row in rev5.values():
    assert int(row['n_seeds']) == 3
    assert 0 <= float(row['TestA_mean']) <= 1

if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(notebooks)} output-free notebooks parse; aggregate evidence hashes and 5 core result comparisons agree.')
print('PASS: targeted secret/identifier patterns, prohibited artifact types and 10 MiB size check.')
print('Not run: model training, dataset checks, patient-level review or full environment reproduction.')
