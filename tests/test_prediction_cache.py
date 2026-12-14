"""Exercise cache invalidation without datasets, GPU or torch."""
import ast
import hashlib
import json
from pathlib import Path
import tempfile
import types
import unittest
import numpy as np

ROOT = Path(__file__).resolve().parents[1]

class PredictionCacheTest(unittest.TestCase):
    def test_reuse_requires_matching_checkpoint_and_split(self):
        n = json.loads((ROOT / 'notebooks/01_wbc_cross_lab_rev5.ipynb').read_text())
        tree = ast.parse(''.join(n['cells'][14]['source']))
        fn = next(x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == 'get_predictions')
        with tempfile.TemporaryDirectory() as folder:
            checkpoint = Path(folder) / 'model.pt'
            checkpoint.write_bytes(b'model version one')
            cache = Path(folder) / 'predictions.npz'
            calls = []
            def predict(*args, **kwargs):
                calls.append(1)
                return np.array([0, 1]), np.array([0, 1])
            ns = dict(np=np, hashlib=hashlib, SOURCE_SPECS={'baseline': None},
                      ADABN_PARENT={}, source_path=lambda *a: checkpoint,
                      prediction_cache_file=lambda *a: cache,
                      SPLIT_MEMBERSHIP_SHA256='split-one', pbc_test_f=[1, 2],
                      rta_files=[1, 2], rtb_files=[1, 2],
                      load_evaluation_model=lambda *a: object(),
                      model_eval_recipe=lambda *a: 'base', make_tf=lambda *a: None,
                      PBC_TEST=None, TEST_A=None, TEST_B=None, predict=predict,
                      torch=types.SimpleNamespace(cuda=types.SimpleNamespace(is_available=lambda: False)))
            exec(compile(ast.Module(body=[fn], type_ignores=[]), '<cache-function>', 'exec'), ns)
            call = ns['get_predictions']
            call('baseline', 42, need_testb=True)
            self.assertEqual(len(calls), 3)
            call('baseline', 42, need_testb=True)
            self.assertEqual(len(calls), 3, 'matching cache should be reused')
            checkpoint.write_bytes(b'model version two')
            call('baseline', 42, need_testb=True)
            self.assertEqual(len(calls), 6, 'new model must invalidate same-length cache')
            ns['SPLIT_MEMBERSHIP_SHA256'] = 'split-two'
            call('baseline', 42, need_testb=True)
            self.assertEqual(len(calls), 9, 'new split must invalidate same-length cache')
            np.savez_compressed(cache, p_y=[0, 1], p_p=[0, 1], a_y=[0, 1], a_p=[0, 1])
            call('baseline', 42)
            self.assertEqual(len(calls), 11, 'legacy cache without identity must be rebuilt')

if __name__ == '__main__':
    unittest.main()
