"""Execute the canonical notebook; save the executed copy outside the repository."""
import argparse
from pathlib import Path
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

parser = argparse.ArgumentParser()
parser.add_argument('--output', required=True, type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
out = args.output.expanduser().resolve()
if out == root or root in out.parents:
    parser.error('Choose a private output location outside this repository.')
notebook = nbformat.read(root / 'notebooks/01_wbc_cross_lab_rev5.ipynb', as_version=4)
runner = ExecutePreprocessor(timeout=None, kernel_name='python3')
out.parent.mkdir(parents=True, exist_ok=True)
try:
    runner.preprocess(notebook, {'metadata': {'path': str(root)}})
finally:
    nbformat.write(notebook, out)
print(f'Executed notebook saved to {out}')
