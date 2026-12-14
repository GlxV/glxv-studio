import {readFileSync as readLocale} from 'node:fs';
const pt = readLocale(new URL('../../locale.txt', import.meta.url), 'utf8').trim() === 'pt-br';
// Run on one MP4 to inspect the render, or on both MP4s for a temporal match.
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {resolve} from 'node:path';
import {spec} from './scene.mjs';
import {rate} from './sound.mjs';

function read(exe, args) {
  const {status, stdout, stderr, error} = spawnSync(exe, args, {
    encoding:'utf8', windowsHide:true, maxBuffer: 8*1024*1024,
  });
  if (error) throw error;
  if (status || stderr.trim()) throw Error(stderr || exe+' status '+status);
  return stdout;
}
const ff = (...args) => read('ffmpeg', ['-v','error','-nostdin','-xerror', ...args]);
const probe = (path, ...args) => JSON.parse(read('ffprobe', [
  '-v','error','-of','json',...args,path,
]));

function inspect(path) {
  const {streams:[v,a], format} = probe(path, '-show_streams','-show_format');
  assert.equal(v.codec_name, 'h264');
  assert.equal(v.width, spec.width);
  assert.equal(v.height, spec.height);
  assert.equal(v.pix_fmt, 'yuv420p');
  assert.equal(v.color_space, 'bt709');
  assert.equal(v.avg_frame_rate, spec.fps+'/1');
  assert.equal(a.codec_name,'aac');
  assert.equal(+a.sample_rate,rate);
  assert.equal(a.channels,2);
  for (const stream of [v,a]) {
    assert.ok(Math.abs(+stream.start_time)<.001);
    assert.ok(Math.abs(+stream.duration-spec.frames/spec.fps)<.001);
  }
  const pts = probe(path, '-select_streams','v:0','-show_frames',
    '-show_entries','frame=best_effort_timestamp_time').frames;
  assert.equal(pts.length,spec.frames);
  pts.forEach((p,i) => assert.ok(Math.abs(+p.best_effort_timestamp_time-i/spec.fps)<1e-6, 'PTS '+i));

  const stats = ff('-i',path,'-map','0:v:0','-vf',
    'signalstats,metadata=mode=print:file=-','-f','null','-');
  const metric = key => [...stats.matchAll(new RegExp(key+'=([0-9.]+)','g'))].map(m=>+m[1]);
  const maxY = metric('YMAX'), motion = metric('YDIF');
  assert.equal(maxY.length,spec.frames);
  assert.equal(motion.length,spec.frames);
  assert.ok(Math.min(...maxY)>64, (pt ? 'Quadro escuro demais para esta cena' : 'Frame too dark for this scene'));
  assert.ok(Math.min(...motion.slice(1))>0, (pt ? 'Quadro consecutivo idêntico' : 'Identical consecutive frames'));

  const hashes = ff('-i',path,'-map','0:v:0','-f','framemd5','-').split(/\r?\n/)
    .filter(line=>line.startsWith('0,')).map(line=>line.split(',').at(-1).trim());
  assert.equal(new Set(hashes).size,spec.frames,(pt ? 'Quadro repetido' : 'Repeated frame'));
  const audio = ff('-i',path,'-map','0:a:0','-f','hash','-').trim();
  console.log({path,bytes:+format.size,frames:pts.length,distinct:new Set(hashes).size,
    minYMax:Math.min(...maxY),peakChangeFrame:motion.indexOf(Math.max(...motion)),audio});
  return {hashes,audio};
}

const files = process.argv.slice(2).map(p=>resolve(p));
assert.ok(files.length===1 || files.length===2, (pt ? 'node verify.mjs <arquivo.mp4> [outro.mp4]' : 'node verify.mjs <file.mp4> [other.mp4]'));
const [a,b] = files.map(inspect);
if (b) {
  assert.equal(a.audio,b.audio,(pt ? 'PCM divergente' : 'PCM mismatch'));
  const report = ff('-i',files[0],'-i',files[1],'-lavfi','[0:v][1:v]ssim=stats_file=-','-an','-f','null','-');
  const scores = [...report.matchAll(/All:([0-9.]+)/g)].map(m=>+m[1]);
  assert.equal(scores.length,spec.frames);
  const min = Math.min(...scores);
  console.log({identicalFrames:a.hashes.filter((h,i)=>h===b.hashes[i]).length,
    ssimMean:scores.reduce((x,y)=>x+y,0)/scores.length, ssimMin:min,frame:scores.indexOf(min)});
  // A regression threshold for this scene, not a general quality score.
  assert.ok(min>.98, (pt ? 'Inspecione o quadro com menor SSIM' : 'Inspect the frame with the lowest SSIM'));
}
