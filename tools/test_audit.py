"""Offline regression checks. Run unittest discovery from the repository root."""
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
S = {p.stem: p for p in ROOT.glob('plugins/*/skills/*/scripts/*.py')}


def run(tool, *args):
    return subprocess.run([sys.executable, '-B', S[tool], *args], capture_output=True,
                          text=True, errors='replace', timeout=90)


class Cases(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)

    def test_CH_05(self):
        (self.d/'a').write_bytes(b'a')
        h = hashlib.sha256(b'a').hexdigest()
        m = self.d/'check.json'
        for bad in ['"a":"bad","a":"'+h+'"', '"a":"'+h+'"']:
            m.write_text('{"version":'+('1' if 'bad' in bad else 'true')+',"sha256":{'+bad+'}}')
            with self.subTest(bad=bad):
                self.assertEqual(run('checkpoint','check',self.d,m).returncode,2)
        m.unlink()
        self.assertEqual(run('checkpoint','save',self.d,m,'a').returncode,0)
        self.assertEqual(run('checkpoint','check',self.d,m).returncode,0)

    def test_CH_03_06_07(self):
        for i,name in enumerate(['.env.local','Credentials.json','server.key','private.pem','vault.kdbx','test.token','id_ed25519','.npmrc','auth.json','.env','a']):
            p = self.d/name
            p.write_bytes(b'fixture')
            with self.subTest(name=name):
                self.assertEqual(run('checkpoint','save',self.d,self.d/str(i),
                                     p if name=='a' else name).returncode,2)

    def test_BM_07(self):
        p = self.d/'x.csv'
        p.write_text('run,phase,iteration,elapsed_ns,operations\na,measure,0,5e-324,2\n')
        self.assertEqual(run('measurements',p).returncode,2)

    def test_LT_06(self):
        captions = runpy.run_path(str(S['transcribe']))['captions']
        def seg(a,b):
            return SimpleNamespace(start=a,end=b,text='word',words=[])
        self.assertEqual(captions([seg(0,1),seg(1,1)],10000,0)[0]['text'],'word word')
        with self.assertRaises(ValueError):
            captions([seg(0,1),seg(20,25)],10000,0)

    def test_ISS_04_06(self):
        path = self.d/'test.jar'
        for end in (b'',b'\n',b'\r\n'):
            for tool,field in [('agent_manifest', b'Premain-Class: Pr\r\n obe'),
                               ('jar_audit', b'Multi-Release: true')]:
                with self.subTest(end=end,tool=tool):
                    with ZipFile(path,'w') as j:
                        j.writestr('META-INF/MANIFEST.MF', b'Manifest-Version: 1.0\r\n'+field+end)
                        j.writestr('Probe.class', bytes.fromhex('cafebabe00000034'))
                        j.writestr('META-INF/versions/17/Probe.class',bytes.fromhex('cafebabe00000041'))
                    if tool=='agent_manifest':
                        self.assertEqual(run(tool,path,'--expect','Probe').returncode,0 if end else 2)
                    else:
                        self.assertEqual(run(tool,'--release','17',path).returncode,1 if end else 2)

    def test_ISS_01_05(self):
        scan = runpy.run_path(str(S['scan']))
        for prefix in ('blackdetect','Parsed_blackdetect_0'):
            with self.subTest(prefix=prefix):
                self.assertIn('black_start',scan['filter_message'](
                    f'  [{prefix} @ 0x1] black_start:1 black_end:2\r\n'))
        for bad in ('title : Parsed_ black_start: 42','[other @ 1] black_start:2'):
            self.assertFalse(scan['filter_message'](bad))


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'needs FFmpeg')
class Media(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.d = d = Path(tmp.name)
        cls.full,cls.half,cls.title = [d/f'{x}.mkv' for x in ('full','half','title')]
        ff = ['ffmpeg','-nostdin','-v','error','-n']
        subprocess.run(ff+['-f','lavfi','-i','testsrc2=size=160x120:rate=30:duration=4',
                           '-f','lavfi','-i','sine=duration=3:sample_rate=16000',
                           '-c:v','ffv1','-c:a','pcm_s16le',cls.full],check=True)
        b=cls.full.read_bytes()
        cls.half.write_bytes(b[:len(b)//2])
        subprocess.run(ff+['-i',cls.full,'-metadata','title=Parsed_ black_start: 42',
                           '-c','copy',cls.title],check=True)

    def test_ISS_02(self):
        ok=run('inspect_media',self.full,'--pts')
        self.assertEqual(json.loads(ok.stdout)['first_video']['frames_with_pts'],120)
        bad=run('inspect_media',self.half,'--pts')
        self.assertNotEqual(bad.returncode,0,bad.stdout)
        self.assertTrue(bad.stderr.strip())

    def test_ISS_03(self):
        self.assertEqual(run('scan',self.full).returncode,0)
        bad=run('scan',self.half)
        self.assertNotEqual(bad.returncode,0,bad.stdout)
        self.assertTrue(bad.stderr.strip())

    def test_ISS_05(self):
        self.assertEqual(json.loads(run('scan',self.full).stdout),json.loads(run('scan',self.title).stdout))

    def test_ISS_09(self):
        try:
            import av, numpy
        except ImportError:
            self.skipTest('requires PyAV and NumPy')
        decode = runpy.run_path(str(S['transcribe']))['decode']
        self.assertEqual(len(decode(self.full,0)[0]),48000)
        with self.assertRaisesRegex(ValueError,'incomplete|incomplet'):
            decode(self.half,0)

    def test_ISS_07_08(self):
        try:
            import PySide6, numpy
        except ImportError:
            self.skipTest('requires Qt and NumPy')
        p=self.d/'Duas-correntes.mp4'
        self.assertEqual(run('koi','--out',self.d,'--width','160','--video-width','160','--fps','4').returncode,0)
        self.assertEqual(run('check_replay',p).returncode,0)
        self.assertNotEqual(run('check_replay',p,'--seed','999').returncode,0)
        for t in ('nan','inf','-inf','-1'):
            with self.subTest(t=t):
                self.assertEqual(run('check_replay',p,'--seed','999','--tolerance='+t).returncode,2)
        vfr=self.d/'vfr.mp4'
        subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',
            r'settb=1/1000,setpts=PTS+100*mod(N\,2)*lt(N\,120)','-fps_mode','passthrough',
            '-enc_time_base','1/1000','-bf','0','-crf','12','-colorspace','bt709',vfr],check=True)
        self.assertIn('irregular',run('check_replay',vfr).stdout.lower())


if __name__=='__main__':
    unittest.main()
