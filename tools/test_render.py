"""Optional real render regressions. Set GLXV_TEST_BLENDER to the Blender executable."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from test_audit import S


class Render(unittest.TestCase):
    def concurrent(self, command, names):
        with tempfile.TemporaryDirectory() as tmp:
            args = command + ['--out',tmp,'--width','240']
            procs = [subprocess.Popen(args+['--seed',str(seed)], stdout=subprocess.DEVNULL,
                                      stderr=subprocess.DEVNULL) for seed in (334,999)]
            try:
                results = [p.wait(timeout=180) for p in procs]
                self.assertEqual(results.count(0),1,results)
                self.assertEqual(set(os.listdir(tmp)),set(names))
                for name in names:
                    self.assertGreater((Path(tmp)/name).stat().st_size,0)
            finally:
                for p in procs:
                    if p.poll() is None:
                        p.kill()
                        p.wait()

    @unittest.skipUnless(os.getenv('GLXV_TEST_BLENDER'),'needs GLXV_TEST_BLENDER')
    def test_blender_collision(self):
        self.concurrent([os.environ['GLXV_TEST_BLENDER'],'-b','--factory-startup','--disable-autoexec',
                         '--offline-mode','--python-exit-code','2','-t','2','--python',
                         S['moongarden'],'--','--samples','1','--preview'],['Tsukimi.png'])

    def test_history_and_collision(self):
        try:
            import PySide6,numpy
        except ImportError:
            self.skipTest('needs Qt and numpy')
        sys.path.insert(0,str(S['koi'].parent))
        try:
            from koi import draw
        finally:
            sys.path.pop(0)
        def digest(img):
            return hashlib.sha256(img.constBits()).digest()
        history = [(img,digest(img)) for img in draw(334).frames(160,4)]
        self.assertTrue(history)
        self.assertTrue(all(digest(img)==h for img,h in history))
        self.concurrent([sys.executable,'-B',S['koi'],'--still-only'],
                        ['Duas-correntes.svg','Duas-correntes.png'])


if __name__=='__main__':
    unittest.main()
