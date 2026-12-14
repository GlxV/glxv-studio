import {join} from 'node:path';
import {prepare, finish} from '../common/export.mjs';

const run = prepare('Remotion');
const {bundle} = await import('@remotion/bundler');
const {selectComposition, renderFrames} = await import('@remotion/renderer');

const serveUrl = await bundle({
  entryPoint: join(import.meta.dirname, 'index.jsx'), outDir: join(run.dir, 'bundle'),
  enableCaching: false, gitSource: null,
});
const options = {
  serveUrl, browserExecutable: run.chrome, inputProps: {},
  chromiumOptions: {flags: {'no-sandbox': false, 'disable-setuid-sandbox': false}},
  onBrowserDownload: () => {throw Error('Informe GLXV_CHROME.');},
};
const composition = await selectComposition({...options, id: 'Aurora'});
await renderFrames({
  ...options, composition, outputDir: run.frames, imageFormat: 'png',
  concurrency: 3, muted: true,
  onStart: () => console.log(composition.id, composition.durationInFrames),
  onFrameUpdate: n => { if (n % 30 === 0) console.log(n); },
});
finish(run);
