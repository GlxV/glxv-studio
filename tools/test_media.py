"""Build and inspect a four-second local A/V fixture. No personal media required."""
from pathlib import Path
import subprocess as sp,sys,json,tempfile,argparse
root=Path(__file__).resolve().parents[1]/'plugins/glxv-creative-studio/skills'
def main(dst):
    ff=['ffmpeg','-nostdin','-threads','2','-v','error','-n']
    dst.mkdir(exist_ok=True,parents=True)
    a=dst/'qa-master.mkv'; b=dst/'qa-h264.mp4'
    sp.run(ff+['-f','lavfi','-i','testsrc2=size=640x360:rate=30:duration=4','-f','lavfi','-i','sine=frequency=440:sample_rate=48000:duration=4','-vf',r"drawbox=color=black:t=fill:enable='gte(t,1)*lt(t,1.6)'",'-af',r"volume=0:enable='gte(t,2)*lt(t,2.6)'",'-c:v','ffv1','-c:a','pcm_s16le',str(a)],check=True)
    sp.run(ff+['-i',str(a),'-c:v','libx264','-threads','2','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(b)],check=True)
    run=lambda path,*args:json.loads(sp.check_output([sys.executable,str(root/path),str(b),*args]))
    scan=run('audiovisual-qa/scripts/scan.py','--minimum','0.3')
    check=run('ffmpeg-engineering/scripts/inspect_media.py','--pts')
    assert check['first_video']['frames_with_pts']==120 and check['first_video']['non_increasing']==0,check
    assert [s['codec_name'] for s in check['streams']]==['h264','aac']
    for name,at in [('black_start',1),('black_end',1.6),('freeze_start',1),('silence_start',2),('silence_end',2.6)]:
        assert any(e['type']==name and abs(e['seconds']-at)<.075 for e in scan['events']),(name,scan)
    with tempfile.TemporaryDirectory() as d:
        bad=Path(d)/'bad.mp4';raw=b.read_bytes();bad.write_bytes(raw[:len(raw)//2])
        assert sp.run([sys.executable,str(root/'ffmpeg-engineering/scripts/inspect_media.py'),str(bad)],capture_output=True).returncode!=0
    (dst/'qa.json').write_text(json.dumps(dict(scan=scan,probe=check,truncation_rejected=True),indent=2),encoding='utf8')
    print('PASS',scan)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',type=Path)
    a=parser.parse_args()
    if a.out:main(a.out)
    else:
        with tempfile.TemporaryDirectory() as d:main(Path(d))
