import json
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile
import unittest

from test_audit import S, run


@unittest.skipUnless(shutil.which('ffmpeg'),'needs FFmpeg')
class Integrity(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)

    def clips(self):
        for fmt in ['wav','mp3']:
            full=self.root/('full.'+fmt)
            cut=self.root/('cut.'+fmt)
            subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i',
                            'sine=duration=8.363:sample_rate=22050',full],check=True)
            data=full.read_bytes()
            cut.write_bytes(data[:len(data)//2])
            yield full,cut

    def test_decode(self):
        try:
            import av,numpy
        except ImportError:
            self.skipTest('needs PyAV and numpy')
        decode=runpy.run_path(str(S['transcribe']))['decode']
        for full,cut in self.clips():
            with self.subTest(fmt=full.suffix):
                self.assertTrue(decode(full,0)[0].size)
                with self.assertRaises(ValueError):
                    decode(cut,0)

    def test_ffmpeg(self):
        for full,cut in self.clips():
            for tool in ['inspect_media','scan']:
                with self.subTest(fmt=full.suffix,tool=tool):
                    self.assertEqual(run(tool,full).returncode,0)
                    self.assertNotEqual(run(tool,cut).returncode,0)

    def test_source_changed(self):
        from types import SimpleNamespace
        from unittest.mock import patch
        try:
            import faster_whisper
        except ImportError:
            self.skipTest('needs Faster Whisper')
        t = runpy.run_path(str(S['transcribe']))
        for name in ['model.bin','config.json','tokenizer.json','vocabulary.txt']:
            (self.root/name).write_bytes(b'fixture')
        src=self.root/'a.wav'
        src.write_bytes(b'first')
        def change(*args):
            src.write_bytes(b'second')
            return [1]*16000,0
        args=SimpleNamespace(media=src,output_dir=self.root,model_dir=self.root,
                             audio_track=0,language='en')
        with patch.dict(t['run'].__globals__,decode=change), patch.object(faster_whisper,'WhisperModel') as load:
            model=load.return_value
            model.supported_languages=['en']
            model.model.compute_type='int8'
            model.transcribe.return_value=([SimpleNamespace(start=0,end=1,text='demo',words=[])],
                                            SimpleNamespace(language='en'))
            with self.assertRaisesRegex(ValueError,'changed|alterada'):
                t['run'](args)
            self.assertFalse(src.with_suffix('.json').exists())

    def test_reference(self):
        t=runpy.run_path(str(S['transcribe']))
        v=runpy.run_path(str(S['verify']))
        cues=[dict(start_ms=3600000,end_ms=3601000,text='A & B <x> 🎵')]
        media=self.root/'a.wav'
        media.write_bytes(b'fixture')
        meta=dict(source_sha256=t['sha256'](media),cues=cues,language='en',
                  offset_ms=3600000,audio_ms=1000,sha256={})
        for ext in ['txt','srt','vtt']:
            file=media.with_suffix('.'+ext)
            text=cues[0]['text'] if ext=='txt' else t['render'](cues,ext=='vtt')
            file.write_text(text,encoding='utf8')
            meta['sha256'][ext]=t['sha256'](file)
        media.with_suffix('.json').write_text(json.dumps(meta))
        ref=self.root/'ref.json'
        ref.write_text(json.dumps([dict(start=0,end=1,text=cues[0]['text'])]))
        self.assertEqual(v['check'](media,self.root,ref)['max_abs_delta_ms'],3600000)
        ref.write_text(json.dumps([dict(start=float('nan'),end=1,text=cues[0]['text'])]))
        with self.assertRaises(ValueError):
            v['check'](media,self.root,ref)


if __name__=='__main__':
    unittest.main()
