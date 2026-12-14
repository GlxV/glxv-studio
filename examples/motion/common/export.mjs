import {readFileSync as readLocale} from 'node:fs';
const pt = readLocale(new URL('../../locale.txt', import.meta.url), 'utf8').trim() === 'pt-br';
import {join, resolve} from 'node:path';
import {existsSync, mkdirSync, mkdtempSync, readdirSync, writeFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {spec} from './scene.mjs';
import {compose, rate} from './sound.mjs';

export function prepare(name) {
  const chrome = resolve(process.env.GLXV_CHROME || (process.platform === 'win32' ? '../shell/chrome-headless-shell.exe' : '../shell/chrome-headless-shell'));
  if (!existsSync(chrome)) throw Error((pt ? 'Defina GLXV_CHROME com o caminho de chrome-headless-shell.' : 'Set GLXV_CHROME to the Chrome Headless Shell executable.'));
  const root = resolve('build');
  mkdirSync(root, {recursive: true});
  const dir = mkdtempSync(join(root, 'take-'));
  const frames = join(dir, 'frames');
  mkdirSync(frames);
  // Confine caches and temporary profiles to this invocation.
  process.env.TEMP = process.env.TMP = dir;
  process.env.HOME = process.env.USERPROFILE = dir;
  process.env.APPDATA = process.env.LOCALAPPDATA = dir;
  console.log(name, dir);
  return {name, dir, frames, chrome};
}

export function finish({dir, frames, name}) {
  const input = readdirSync(frames).filter(x=>x.endsWith('.png')).sort();
  const match = input[0]?.match(/^([a-z_-]+)(\d+)\.png$/i);
  if (!match || input.length !== spec.frames) throw Error((pt ? 'Sequência PNG incompleta.' : 'Incomplete PNG sequence.'));
  const [,prefix,num] = match;
  const start = Number(num);
  for (const [i,file] of input.entries()) {
    const expected = prefix + String(i+start).padStart(num.length,'0') + '.png';
    if (file !== expected) throw Error((pt ? 'Quadro ausente ' : 'Missing frame ') + expected);
  }
  const pattern = join(frames, prefix + '%0' + num.length + 'd.png');
  const audio = join(dir, 'Aurora.s16le');
  const mp4 = join(dir, name + '.mp4');
  writeFileSync(audio, compose(spec.frames / spec.fps));
  execFileSync('ffmpeg', [
    '-nostdin','-hide_banner','-loglevel','warning','-xerror','-n',
    '-framerate', String(spec.fps), '-start_number', num, '-i', pattern,
    '-f', 's16le', '-ar', String(rate), '-ac', '2', '-i', audio,
    '-map','0:v:0','-map','1:a:0',
    '-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
    '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv',
    '-c:v','libx264','-crf','15','-preset','medium','-threads:v','6',
    '-c:a','aac','-b:a','256k','-movflags','+faststart',
    '-metadata','title=GLXV Creative Studio | Aurora', '-metadata','comment=' + name,
    mp4,
  ], {stdio:'inherit', windowsHide:true});
  const data = JSON.parse(execFileSync('ffprobe', [
    '-v','error','-count_frames','-show_streams','-of','json',mp4,
  ], {encoding:'utf8',windowsHide:true}));
  const [v,a] = data.streams;
  if (v.codec_name !== 'h264' || v.width !== spec.width || v.height !== spec.height ||
      +v.nb_read_frames !== spec.frames || v.avg_frame_rate !== spec.fps + '/1' ||
      a?.codec_name !== 'aac' || +a.sample_rate !== rate || a.channels !== 2 ||
      Math.abs(+a.duration-spec.frames/spec.fps) > .022) {
    throw Error((pt ? 'Confira streams, duração e contagem dos quadros.' : 'Check streams, duration and frame count.'));
  }
  console.log('MP4', mp4);
}
