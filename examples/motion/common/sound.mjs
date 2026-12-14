// Aurora · stereo additive synthesis. Interleaved signed PCM, no sample bank.
export const rate = 48000;
const {sin, cos, exp, PI} = Math;
const tau = 2*PI;
const bell = (t,hz) => {
  if (t<0) return 0;
  const p = tau*hz*t;
  return (1-exp(-t*115))*(sin(p)*exp(-t*1.77) +
    .28*sin(p*2.005)*exp(-t*3.2) + .13*sin(p*4.105)*exp(-t*7));
};

export function compose(seconds) {
  const count = Math.round(seconds*rate);
  const track = new Float32Array(count*2);
  let seed = 3769;
  const white = () => ((seed = (Math.imul(seed,1664525)+1013904223)>>>0)/2147483648-1);
  const notes = [
    [.27,440,.12,-.57],[.93,659.255,.09,.55],[1.47,739.989,.075,-.36],
    [2.89,293.665,.24,-.12],[3.08,440,.19,.29],[3.33,659.255,.155,-.32],
    [3.73,880,.10,.47],[4.11,1108.73,.048,-.27],
  ];
  let peak = 0;
  for (let channel=0; channel<2; ++channel) {
    const s = channel ? 1 : -1;
    let slow = 0, fast = 0, tail = 0;
    for (let i=0; i<count; ++i) {
      const t=i/rate, u=t-2.89;
      const noise = white();
      slow += .014*(noise-slow);
      fast += (.051+.19*exp(-u*u/.13))*(noise-fast);
      const wind = (fast-slow)*(.10*exp(-((t-.91)**2)/.55)+.29*exp(-u*u/.29));
      const pad = .13*sin(tau*73.416*t) + .071*cos(tau*(146.832+s*.15)*t) +
         .055*sin(tau*220*t+.24*s*sin(t*3)) + .044*sin(tau*(329.628+s*.31)*t);
      let sound = wind + pad*(1-exp(-t*2.8))*(.45+.60*exp(-u*u/4.3));
      if (u>0) {
        const strike = tau*(55.00*u+3.1*(1-exp(-17*u)));
        sound += (1-exp(-u*98))*(.34*sin(strike)+.08*sin(2*strike))*exp(-2.4*u);
        sound += .074*sin(tau*(277.18+.17*s)*u)*(1-exp(-u*4))*exp(-u*.56);
      }
      for (const [at,hz,gain,pan] of notes) {
        sound += gain*(1+s*pan)*bell(t-at,hz);
      }
      const idx = i*2+channel;
      const echo = track[idx-2*(channel ? 11837 : 10111)] || 0;
      tail += .17*(echo-tail);
      const end = Math.min(1, Math.max(0,(seconds-t)/1.74));
      const v = Math.tanh(1.45*(sound+.29*tail))*end*end*(3-2*end)*Math.min(1,t/.075);
      track[idx]=v;
      peak=Math.max(peak, Math.abs(v));
    }
  }
  const pcm = Buffer.alloc(track.length*2);
  for (const [i,v] of track.entries()) pcm.writeInt16LE(Math.round(25700*v/peak),2*i);
  return pcm;
}
