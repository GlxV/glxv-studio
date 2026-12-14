// Aurora · GLXV Creative Studio. All motion is evaluated at an absolute frame.
export const spec = {width: 1920, height: 1080, fps: 30, frames: 210};
const {sin, cos, exp, PI} = Math;
const mix = (a, b, k) => a + (b - a) * k;
const ramp = (t, a, b) => {
  const k = Math.min(1, Math.max(0, (t - a) / (b - a)));
  return k*k*(3 - 2*k);
};

// A rippled, twisted strip in the xz plane. Perspective is applied after
// rotating the sculpture. Vertex normals come from the surface itself.
const vertex = `#version 300 es
precision highp float;
uniform float t, wide, roll, elev, pull, light, layer;
uniform vec2 offset;
out vec3 normal, world;
out vec2 uv;
const float TAU = 6.283185307;
mat2 rotate(float a) { return mat2(cos(a), sin(a), -sin(a), cos(a)); }

vec3 surface(float u, float v) {
  float phase = 1.07*t - 0.43*pull + layer*0.53;
  float twist = 2.*u - phase + 0.53*sin(3.*u + t*0.55);
  float fold = sin(3.*u + 0.85*phase - v*0.84);
  float wave = 0.16*sin(8.*u - phase + v*2.4) + 0.15*sin(4.*u - phase + v*5.);
  float r = 642. + 38.*sin(u*3. + phase) + layer*19.;
  float h = 39.*fold;
  float band = 1. + 0.26*cos(u*2. - t*0.65);
  vec2 crossSection = vec2(v, 0.36*v*v + 0.31*wave + 0.26*layer);
  vec2 p = vec2(r,h) + rotate(twist)*crossSection*wide*band;
  vec3 s = vec3(cos(u)*p.x,p.y,sin(u)*p.x);
  s.yz = rotate(-elev)*s.yz;
  s.xy = rotate(roll)*s.xy;
  return s;
}
void main() {
  int x = gl_VertexID / 258;
  int i = gl_VertexID % 258;
  float u = TAU * float(x + i%2) / 672.;
  float v = float(i/2)/64. - 1.;
  uv = vec2(u,v);
  world = surface(u,v);
  normal = normalize(cross(surface(u+.002,v)-surface(u-.002,v),
                           surface(u,v+.004)-surface(u,v-.004)));
  float w = 1. - world.z/3150.;
  vec2 clip = (pull*world.xy + offset*w) / vec2(960.,-540.);
  gl_Position = vec4(clip,-world.z/1450.,w);
}`;

const fragment = `#version 300 es
precision highp float;
in vec3 normal, world;
in vec2 uv;
uniform float t, light, layer;
out vec4 result;
float peak(float x, float k) {return exp(-x*x*k);}
float thread(float f, float width) {
  float a = max(fwidth(f), 0.002);
  return (1. - smoothstep(width, width+a, abs(fract(f)-.5))) *
    (1. - smoothstep(.25, .9, a));
}
void main() {
  float u = uv.x, v = uv.y;
  vec3 eye = normalize(vec3(0.,0.,3150.) - world);
  vec3 N = normalize(normal);
  vec3 R = reflect(-eye, N);
  float edge = 1.-abs(dot(eye,N));
  float f = v*32. + 0.72*sin(3.*u+v*4.-t) + 0.23*sin(7.*u+6.*v+t*.4);
  float grooves = thread(f, .039);
  float cuts = thread(f*.25, .01);
  float seam = 1.-smoothstep(.001,.005+fwidth(v),1.-abs(v));
  float haze = 0.5 + 0.5*sin(u*2. - t*.72 + v*.9);
  float hit = peak(R.y - .28*R.x + .12, 24.);
  float rim = peak(R.x + .4*R.z - .53, 57.);
  float top = peak(R.z + .39*R.y - .77, 31.);
  float lobe = pow(.5+.5*cos(3.*u - t*1.52 - 1.3*v), 7.);
  float pulse = pow(.5+.5*cos(2.*u - t*2.53 + .41*v), 15.);
  float pink = smoothstep(-.7,.74, sin(u+.63-t*.28)+.46*sin(3.*u-t+v) + v*.24);
  vec3 ink = mix(vec3(.033,.008,.16),vec3(.14,.002,.082),pink);
  vec3 silk = mix(vec3(.21,.073,1.),vec3(1.,.022,.38),pink);
  vec3 shine = mix(vec3(.41,.51,1.),vec3(1.,.39,.60),pink);
  vec3 flash = mix(vec3(.76,.89,1.),vec3(1.,.81,.82),pink);
  vec3 c = ink*(.46+edge) + silk*(.09+.22*haze+.52*lobe+.25*pulse);
  c += silk*(.49*hit + .34*top + .37*rim);
  c += shine*(.31*hit*hit + .48*rim*rim + .22*top + .45*edge*edge);
  c *= .58 + .31*cos(v*5. + 1.3*sin(u*4.-t)) + .18*grooves;
  c += shine*(.3*grooves + .29*cuts)*(.32+haze+pulse+.72*lobe);
  c += flash*(peak(v-.92,14000.) + .32*peak(v+.71,21000.) + seam)*(.26+.58*lobe+pulse);
  c += flash*(.42*pow(edge,5.) + .66*hit*rim + .26*light)*(.45+haze);
  float a = 1.;
  if (layer > .1) {
    float stripe = thread(f*.42, .012);
    a = .012 + .19*stripe + .51*seam + .035*grooves;
    c = silk*.56 + shine*(.32+hit+.36*lobe+.56*pulse) + flash*seam*.32;
  }
  result = vec4(c*a, a);
}`;

function sculpture() {
  const surface = document.createElement('canvas');
  surface.width = spec.width;
  surface.height = spec.height;
  const gl = surface.getContext('webgl2', {alpha: true, antialias: true});
  if (!gl) throw Error('Aurora requer WebGL 2.');
  const program = gl.createProgram();
  for (const [type, src] of [[gl.VERTEX_SHADER, vertex], [gl.FRAGMENT_SHADER, fragment]]) {
    const shader = gl.createShader(type);
    gl.shaderSource(shader, src);
    gl.compileShader(shader);
    if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(shader));
    gl.attachShader(program, shader);
  }
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(program));
  gl.useProgram(program);
  const loc = name => gl.getUniformLocation(program, name);
  const set = (key,val) => gl.uniform1f(loc(key), val);
  const ids = [];
  for (let i=0; i<672; ++i) {
    for (let j=0; j<258; ++j) ids.push(i*258+j);
    ids.push(0xffffffff); // WebGL2 primitive restart between consecutive strips
  }
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(ids), gl.STATIC_DRAW);
  gl.enable(gl.DEPTH_TEST);
  gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  return ({t, open, pull, dx, dy, light}) => {
    gl.depthMask(true);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.disable(gl.BLEND);
    set('t',t);
    set('pull',pull);
    set('light',light);
    set('roll',mix(-.53+sin(.96*t)*.33,-.103+.053*sin(t*.88),open));
    set('elev',mix(.29+.16*cos(t*1.94),.59+.03*cos(t),open));
    gl.uniform2f(loc('offset'),dx,dy);
    for (let i=0; i<3; ++i) {
      set('layer',i);
      set('wide',mix(174,116,open) + i*9);
      gl.drawElements(gl.TRIANGLE_STRIP, ids.length, gl.UNSIGNED_INT, 0);
      gl.enable(gl.BLEND);
      gl.depthMask(false);
    }
    return surface;
  };
}

// No external fonts: the four glyphs and the small caps below are original paths.
const word = [
  'M40 0H181L165 35H51L39 47V105L51 117H136V97H91L106 66H174V152H40L0 113V39Z',
  'M195 0H235V116H327L298 152H195Z',
  'M316 0H366L402 46L438 0H488L427 75L489 152H439L402 105L365 152H315L377 75Z',
  'M502 0H549L602 103L655 0H702L623 152H581Z',
];
const caps = {
  C:'M15 3Q12 0 8 0Q0 0 0 10T8 20Q12 20 15 17',
  R:'M0 20V0H9Q15 0 15 5.5T9 11H0M8 11L15 20',
  E:'M14 0H0V20H14M0 10H12', A:'M0 20L8 0L16 20M3 14H13',
  T:'M0 0H16M8 0V20', I:'M8 0V20', V:'M0 0L8 20L16 0',
  S:'M14.5 3Q12 0 7 0C-2 0 -2 9 7 10S17 20 7 20Q3 20 0 17',
  U:'M0 0V12Q0 20 7.5 20T15 12V0', D:'M0 0H6Q16 0 16 10T6 20H0Z',
  O:'M16 10Q16 0 8 0T0 10T8 20T16 10',
};

function identity(c,t) {
  if (t < 2.67) return;
  c.save();
  c.translate(960,525);
  const k = 1.015 - .061*ramp(t,2.67,6.95);
  c.scale(k,k);
  c.translate(-351,-101);
  c.save();
  c.transform(1,0,-.085,1,6,0);
  const sheen = c.createLinearGradient(0,0,12,160);
  sheen.addColorStop(0,'#ffffff');
  sheen.addColorStop(.52,'#fff6ff');
  sheen.addColorStop(1,'#cbbdfa');
  const x = mix(-240,908,ramp(t,3.45,5.1));
  const glint = c.createLinearGradient(x-140,0,x+140,50);
  glint.addColorStop(0,'#ffffff00');
  glint.addColorStop(.5,'#ffffffd9');
  glint.addColorStop(1,'#ffffff00');
  for (let i=0; i<word.length; ++i) {
    const start = 2.67+i*.109;
    const enter = 1-(1-ramp(t,start,start+.94))**2;
    c.save();
    c.globalAlpha = ramp(t,start,start+.56);
    c.translate((i-1.5)*(1-enter)*45,(1-enter)*(i%2 ? -74 : 74));
    const path = new Path2D(word[i]);
    c.fillStyle = sheen;
    c.shadowColor = '#935bff99';
    c.shadowBlur = 27;
    c.fill(path);
    c.shadowBlur = 0;
    c.fillStyle = glint;
    c.fill(path);
    c.restore();
  }
  c.restore();
  c.strokeStyle = '#eedfff';
  c.lineWidth = 2.3;
  const gap = 34 + 6*ramp(t,3.37,5.1);
  let n=0;
  for (const letter of 'CREATIVE STUDIO') {
    if (letter !== ' ') {
      const r = ramp(t,3.31+n*.039,3.86+n*.039);
      c.save();
      c.globalAlpha = r;
      c.translate(343+(n-7)*gap,205+(1-r)*12);
      c.stroke(new Path2D(caps[letter]));
      c.restore();
    }
    ++n;
  }
  c.restore();
}

function glow(c,x,y,rx,ry,color) {
  c.save();
  c.translate(x,y);
  c.scale(rx,ry);
  const g = c.createRadialGradient(0,0,0,0,0,1);
  g.addColorStop(0,color);
  g.addColorStop(1,color.slice(0,7)+'00');
  c.fillStyle = g;
  c.fillRect(-1,-1,2,2);
  c.restore();
}

function sky() {
  let state = 6841;
  const random = () => ((state = (Math.imul(state,1664525)+1013904223) >>> 0) / 4294967296);
  const points = Array.from({length:880}, () => [
    random()*2400-1200, random()*1520-760, random(), random()*2*PI,
  ]);
  return (c,t,pull) => {
    c.fillStyle = '#ead2ff';
    for (const [dx,dy,z,a] of points) {
      const k = 1+.27*z*(pull-1);
      const x = 960 + dx*k + 23*z*t + cos(a+.21*t)*41;
      const y = 540 + dy*k - 21*z*t + sin(a+.36*t)*24;
      if (y<0 || y>1080 || x<0 || x>1920) continue;
      const intensity = .68+.31*sin(1.54*t+a*8);
      c.globalAlpha = (.12+.69*z*z)*intensity;
      const s = .56+1.35*z**5;
      c.beginPath();
      c.arc(x,y,s,0,PI*2);
      c.fill();
      if (z>.965) {
        glow(c,x,y,s*7,s*7,'#b595ff88');
        glow(c,x,y,s*1.33,s*10,'#fff3ffb0');
        glow(c,x,y,s*8,s,'#fff3ff90');
        c.fillStyle='#ead2ff';
      }
    }
    c.globalAlpha = 1;
  };
}

export function makeIdent(canvas) {
  const c = canvas.getContext('2d', {alpha:false});
  const renderRing = sculpture(), stars = sky();
  const bloom = document.createElement('canvas');
  bloom.width=480;
  bloom.height=270;
  const small = bloom.getContext('2d');

  const exposure = document.createElement('canvas');
  exposure.width=spec.width;
  exposure.height=spec.height;
  const film = exposure.getContext('2d');
  film.globalCompositeOperation = 'lighter';

  function camera(t) {
    const open = ramp(t,.69,3.86);
    const light = exp(-((t-2.89)**2)/.075);
    const pull = mix(2.58-.29*t,1.015-.013*(t-3.8),open);
    const dx = mix(606-389*t,0,open);
    const dy = mix(-305+221*t,-53+4*cos(t*.96),open);
    return {t, open, pull, dx, dy, light};
  }

  return (frame) => {
    const {t,open,pull,light} = camera(frame/spec.fps);
    c.fillStyle = '#05030e';
    c.fillRect(0,0,1920,1080);
    glow(c,480+sin(t)*180,400,886,745,'#2710619a');
    glow(c,1520-68*t,673,872,719,'#510c4380');
    glow(c,900,520,704,480,'#09051eda');
    stars(c,t,pull);
    // Three shutter samples suppress shimmer on fast, very fine filaments.
    film.clearRect(0,0,spec.width,spec.height);
    for (const j of [-1,0,1]) {
      film.globalAlpha = j === 0 ? .50 : .25;
      film.drawImage(renderRing(camera((frame + j*.185)/spec.fps)),0,0);
    }
    const ring = exposure;
    small.clearRect(0,0,480,270);
    small.drawImage(ring,0,0,480,270);
    c.drawImage(ring,0,0);
    c.save();
    c.globalCompositeOperation='lighter';
    c.globalAlpha=.54;
    c.filter='blur(42px)';
    c.drawImage(bloom,0,0,1920,1080);
    c.filter='blur(8px)';
    c.globalAlpha=.22;
    c.drawImage(bloom,0,0,1920,1080);
    c.restore();
    if (open>.15) {
      c.globalAlpha = ramp(open,.15,1);
      glow(c,960,540,624,326,'#060318ee');
      glow(c,960,620,485,132,'#080523bd');
      c.globalAlpha = 1;
    }
    identity(c,t);
    if (light>.001) {
      c.save();
      c.globalCompositeOperation='lighter';
      c.globalAlpha=light;
      const x=960+(t-2.89)*1570;
      glow(c,x,504,1260,490,'#612caa');
      glow(c,x,504,960,9,'#fda5ffa9');
      glow(c,x,504,408,63,'#ff64c3cd');
      glow(c,x,504,178,116,'#fff1ffe0');
      c.restore();
    }
  };
}
