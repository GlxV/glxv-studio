"""Probe local streams, test full A/V decode and optionally measure video presentation cadence."""
import re
import argparse,collections,json,math,subprocess,sys
from pathlib import Path

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def inspect(file,pts=False):
    src=str(Path(file).resolve(strict=True))
    probe=['ffprobe','-v','error']
    info=json.loads(subprocess.check_output(probe+['-show_streams','-show_format','-of','json',src]))
    keys='index codec_type codec_name width height pix_fmt color_range color_space color_transfer color_primaries channel_layout sample_rate time_base start_time duration avg_frame_rate r_frame_rate nb_frames disposition side_data_list'.split()
    streams=[{k:s[k] for k in keys if k in s} for s in info['streams']]
    if not any(s['codec_type'] in ['audio','video'] for s in streams): raise ValueError('no audio or video')
    result={'streams':streams,'format':{k:info['format'].get(k) for k in ['format_name','duration','start_time','size','bit_rate']}}
    decode = subprocess.run(['ffmpeg','-nostdin','-v','level+warning','-xerror','-err_detect','explode','-i',src,'-map','0:v?','-map','0:a?','-f','null','-'],stderr=subprocess.PIPE)
    problem = re.search(rb'(?m)^(?:\[[^]]+ @ [^]]+\]\s*)?(?:\[(?:error|fatal|panic)\]|\[warning\]\s+(?:filesize and duration do not match|Packet corrupt)).*', decode.stderr)
    if problem or decode.returncode:
        detail = problem[0] if problem else decode.stderr
        raise ValueError(detail[:1024].decode('utf8','replace') or 'FFmpeg decode failed')
    result['decode']='ok'
    if pts and any(s['codec_type']=='video' and not s.get('disposition',{}).get('attached_pic') for s in streams):
        with subprocess.Popen(probe+['-select_streams','V:0','-show_entries','frame=best_effort_timestamp_time','-of','default=noprint_wrappers=1:nokey=1',src],stdout=subprocess.PIPE,text=True) as p:
            prev=None;steps=collections.Counter();n=bad=missing=0
            for line in p.stdout:
                try:t=float(line)
                except ValueError:missing+=1;continue
                if not math.isfinite(t):missing+=1;continue
                if prev is not None:
                    steps[round(1000*(t-prev),3)]+=1
                    if t<=prev:bad+=1
                n+=1;prev=t
            if p.wait():raise ValueError('cadence probe failed')
        result['first_video']={'frames_with_pts':n,'unparsed':missing,'non_increasing':bad,'common_delta_ms':steps.most_common(8),'max_delta_ms':max(steps,default=None)}
    return result

if __name__=='__main__':
    a=argparse.ArgumentParser(description=("Inspecione fluxos locais, decodifique áudio e vídeo por completo e, se quiser, confira a cadência de apresentação." if _PT else __doc__));a.add_argument('file');a.add_argument('--pts',action='store_true')
    args=a.parse_args()
    try:print(json.dumps(inspect(args.file,args.pts),indent=2))
    except (OSError,ValueError,subprocess.SubprocessError) as e: print(str(e),file=sys.stderr);sys.exit(2)
