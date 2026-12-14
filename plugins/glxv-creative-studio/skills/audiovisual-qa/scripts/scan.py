"""Report candidate black, freeze, silence and peak events. First video and audio streams."""
from pathlib import Path
import argparse, json, math, re, subprocess, sys

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def scan(file,minimum):
    if not math.isfinite(minimum) or minimum<=0:raise ValueError('minimum must be finite and positive')
    src=str(Path(file).resolve(strict=True))
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',src]))
    types={s['codec_type'] for s in probe['streams'] if not s.get('disposition',{}).get('attached_pic')}
    opts=[]
    if 'video' in types:opts+=['-map','0:V:0','-vf',f'blackdetect=d={minimum}:pix_th=0.1,freezedetect=n=-55dB:d={minimum}']
    if 'audio' in types:opts+=['-map','0:a:0','-af',f'silencedetect=n=-50dB:d={minimum},astats=metadata=0:reset=0']
    if not opts:raise ValueError('no playable streams')
    events=[];peaks=[]
    cmd=['ffmpeg','-nostdin','-hide_banner','-nostats','-v','info','-xerror','-i',src]+opts+['-f','null','-']
    with subprocess.Popen(cmd,stderr=subprocess.PIPE,text=True,errors='replace') as p:
        for line in p.stderr:
            if 'Parsed_' not in line:continue
            for tag,value in re.findall(r'\b(black_start|black_end|black_duration|freeze_start|freeze_end|freeze_duration|silence_start|silence_end|silence_duration)\s*[:=]\s*(-?\d+(?:\.\d+)?(?:e[+-]?\d+)?)',line):
                events.append({'type':tag,'seconds':float(value)})
            m=re.search(r'Peak level dB:\s*(-?\d+(?:\.\d+)?)',line)
            if m:peaks.append(float(m[1]))
        if p.wait():raise ValueError('decode/filter failure, inspect FFmpeg stderr with -v error')
    return {'analyzed':sorted(types.intersection({'audio','video'})),'minimum_s':minimum,'events':events,'peak_dbfs':max(peaks,default=None),'near_full_scale':any(v>=-0.1 for v in peaks)}
if __name__=='__main__':
    a=argparse.ArgumentParser(description=("Detecte possíveis telas pretas, congelamentos, silêncios e picos nos primeiros fluxos de vídeo e áudio." if _PT else __doc__));a.add_argument('file');a.add_argument('--minimum',type=float,default=.3)
    opts=a.parse_args()
    try:print(json.dumps(scan(opts.file,opts.minimum),indent=2))
    except (OSError,ValueError,subprocess.SubprocessError) as e:print(str(e),file=sys.stderr);sys.exit(2)
