import React, {useLayoutEffect, useRef} from 'react';
import {Composition, registerRoot, useCurrentFrame} from 'remotion';
import {makeIdent, spec} from '../common/scene.mjs';

function Aurora() {
  const frame = useCurrentFrame();
  const canvas = useRef(null);
  const draw = useRef(null);
  useLayoutEffect(() => {
    draw.current ??= makeIdent(canvas.current);
    draw.current(frame);
  }, [frame]);
  return <canvas ref={canvas} width={spec.width} height={spec.height}/>;
}

const Root = () => <Composition id="Aurora" component={Aurora}
  width={spec.width} height={spec.height} fps={spec.fps} durationInFrames={spec.frames}/>;
registerRoot(Root);
