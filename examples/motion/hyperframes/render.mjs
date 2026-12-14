import {copyFileSync, mkdirSync, readFileSync, writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {prepare, finish} from '../common/export.mjs';
import {spec} from '../common/scene.mjs';

const run = prepare('HyperFrames');
process.env.HYPERFRAMES_CHROME_SANDBOX = '1';
process.env.PRODUCER_RESTRICT_PAGE_NETWORK = 'true';
const {resolveConfig, createRenderJob, executeRenderJob} = await import('@hyperframes/producer');

// Serve only the scene and the template for this render.
const stage = join(run.dir, 'stage');
mkdirSync(stage);
copyFileSync(new URL('../common/scene.mjs', import.meta.url), join(stage, 'scene.mjs'));
const html = readFileSync(new URL('index.html', import.meta.url), 'utf8')
  .replaceAll('{{seconds}}', String(spec.frames / spec.fps))
  .replaceAll('{{width}}', String(spec.width))
  .replaceAll('{{height}}', String(spec.height));
writeFileSync(join(stage, 'index.html'), html);
const producerConfig = resolveConfig({
  chromePath: run.chrome, browserGpuMode: 'software',
  forceScreenshot: true, staticFrameDedup: false, useDrawElement: false,
});
const job = createRenderJob({
  fps: spec.fps, quality: 'high', format: 'png-sequence', workers: 3,
  strictness: 'strict', producerConfig,
});
let last = -1;
await executeRenderJob(job, stage, run.frames, ({progress}, message) => {
  if (Math.floor(progress / 10) !== last) {
    last = Math.floor(progress / 10);
    console.log(Math.round(progress) + '%', message);
  }
});
if (job.status !== 'complete') throw Error(job.status);
console.log(job.warnings);
finish(run);
