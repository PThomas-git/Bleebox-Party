/* Musique et bruitages de l'écran, entièrement fabriqués par le navigateur : aucun fichier à télécharger. */
const Son = (() => {
  let ac, busM, busS, piste, souffle, style = 'monstre', pas = 0, quand = 0, vite = 1, pause = false;
  const lu = (k, d) => { try { const v = localStorage.getItem(k); return v === null ? d : v === '1' } catch { return d } };
  const on = {musique: lu('musique', true), effets: lu('effets', true)};

  /* accords : demi-tons depuis do3. Motifs : un caractère par double croche, 0-5 = note de l'accord, . = rien */
  const M = [0, 4, 7], m = [0, 3, 7], S = [0, 4, 7, 10], A = (r, q) => [...q.slice(0, 3).map(x => r + x), ...q.slice(0, 3).map(x => r + x + 12)];
  const MUS = {
    monstre: {bpm: 116, ac: [A(0, M), A(9, m), A(5, M), A(7, M)], basse: '0...0.2.0...2.0.', arp: '..3...4...3.5...', chant: ['3.4.5...4.3.....', '....5.4.3...4...'], b: ['x.....x.x.......', '....x.......x...', '..x...x...x...x.'], o: 'square'},
    comics: {bpm: 142, ac: [A(4, m), A(4, m), A(9, m), A(11, M)], basse: '0.0.0.2.0.0.1.2.', arp: '3..3..3.4..4..5.', chant: ['3...4.3.5.......', '5.4.3...1.......'], b: ['x..x..x.x..x..x.', '....x.......x..x', 'x.x.x.x.x.x.x.x.'], o: 'sawtooth'},
    arcade: {bpm: 148, ac: [A(9, m), A(5, M), A(0, M), A(7, M)], basse: '0.00..0.0.00..2.', arp: '3453453453453453', chant: ['5...4...5.4.3...', '........5.5.4.5.'], b: ['x...x...x...x...', '....x.......x...', '..x...x...x...xx'], o: 'square'},
    foraine: {bpm: 168, n: 12, ac: [A(7, M), A(2, S), A(2, S), A(7, M)], basse: '0...........', arp: '....345.345.', chant: ['5...4...3...', '3.4.5.4.3.4.'], b: ['x...........', '....x...x...', '............'], o: 'triangle'},
    bistrot: {bpm: 124, sw: .3, ac: [A(0, M), A(9, S), A(2, m), A(7, S)], basse: '0...2...0...2...', arp: '..34..34..34..34', chant: ['5...4.3.4...3...', '3.4.5...5.4.3...'], b: ['x.......x.......', '....x.......x...', '..x...x...x...x.'], o: 'sawtooth'},
    tarot: {bpm: 82, ac: [A(2, m), A(10, M), A(7, m), A(9, M)], basse: '0.........2.....', arp: '3...4...5...4...', chant: ['5.......4.3.....', '................'], b: ['x...............', '..........x.....', '................'], o: 'sine'},
    cahier: {bpm: 106, ac: [A(5, M), A(0, M), A(2, m), A(10, M)], basse: '0.......2...0...', arp: '3.4.5.4.3.4.5.4.', chant: ['5...5.4.........', '3...4...5.......'], b: ['x.......x.......', '............x...', '....x.......x...'], o: 'triangle'},
    polar: {bpm: 100, sw: .33, ac: [A(0, m), A(0, m), A(5, m), A(7, S)], basse: '0...1...2...1...', arp: '......34........', chant: ['5.....4.3.......', '................'], b: ['................', '....x.......x...', 'x...x.x.x...x.x.'], o: 'triangle'},
    casino: {bpm: 126, ac: [A(2, [0, 3, 7]), A(7, S), A(0, M), A(9, S)], basse: '0.....0.2.....2.', arp: '3..4..5...4..3..', chant: ['5.....4...3.....', '....3.4.5.......'], b: ['x.....x.x.....x.', '...x..x....x....', 'x.x.x.x.x.x.x.x.'], o: 'triangle'},
    love: {bpm: 74, ac: [A(7, M), A(4, m), A(0, M), A(2, M)], basse: '0.......2.......', arp: '3.4.5.4.3.4.5.4.', chant: ['5.......4.......', '3...4...5.......'], b: ['x.........x.....', '........x.......', '................'], o: 'sine'},
    voyage: {bpm: 150, n: 14, ac: [A(9, m), A(9, m), A(4, M), A(5, M)], basse: '0.....2...1...', arp: '3.4.5.4.3.4.3.', chant: ['5.4.3.4.....3.', '3.3.4.5...4...'], b: ['x.....x...x...', '....x...x...x.', 'x.x.x.x.x.x.x.'], o: 'sawtooth'},
  };
  const hz = n => 130.81 * 2 ** (n / 12);

  /* un son fini est débranché tout de suite : sinon il reste dans le mixage jusqu'au prochain nettoyage du navigateur, et la musique finit par craquer */
  const libere = (source, ...l) => { source.onended = () => { for (const n of [source, ...l]) n.disconnect() } };
  /* la musique a sa propre piste : on peut la préparer en avance et la couper net quand même */
  function nouvellePiste() {
    if (piste) { const p = piste; p.gain.setTargetAtTime(0, ac.currentTime, .03); setTimeout(() => p.disconnect(), 300) }
    piste = ac.createGain(); piste.connect(busM);
  }

  function note(f, t, d, {o = 'square', v = .1, bus = busS, vers = 0, filtre = 0, att = .005} = {}) {
    const x = ac.createOscillator(), g = ac.createGain(); let s = x;
    x.type = o; x.frequency.setValueAtTime(f, t); if (vers) x.frequency.exponentialRampToValueAtTime(vers, t + d);
    g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(v, t + att); g.gain.exponentialRampToValueAtTime(.0001, t + Math.max(d, att + .02));
    if (filtre) { const q = ac.createBiquadFilter(); q.type = 'lowpass'; q.frequency.value = filtre; x.connect(q); s = q }
    libere(x, s, g);
    s.connect(g).connect(bus); x.start(t); x.stop(t + Math.max(d, att + .02) + .02);
  }
  function bruit(t, d, {f = 1000, vers = 0, type = 'lowpass', v = .2, bus = busS, q = 1, att = .002} = {}) {
    const x = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain();
    x.buffer = souffle; x.loop = true; b.type = type; b.Q.value = q; b.frequency.setValueAtTime(f, t); if (vers) b.frequency.exponentialRampToValueAtTime(vers, t + d);
    g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(v, t + att); g.gain.exponentialRampToValueAtTime(.0001, t + Math.max(d, att + .02));
    libere(x, b, g); x.connect(b).connect(g).connect(bus); x.start(t, Math.random()); x.stop(t + Math.max(d, att + .02) + .02);
  }

  /* une voix de bestiole : son tenu et arrondi, passé dans une « bouche » qui s'ouvre ou se ferme */
  function gorge(t, d, {f, vers, bouche: [a, b], v = .2, bus = busS, trem = 24, prof = .16}) {
    const x = ac.createOscillator(), lfo = ac.createOscillator(), dose = ac.createGain(), env = ac.createGain(), doux = ac.createBiquadFilter(), fin = t + d;
    x.type = 'sawtooth'; x.frequency.setValueAtTime(f, t); x.frequency.exponentialRampToValueAtTime(vers, fin);
    lfo.frequency.value = trem; dose.gain.value = v * prof; lfo.connect(dose).connect(env.gain);
    env.gain.setValueAtTime(0, t); env.gain.linearRampToValueAtTime(v, t + .03); env.gain.setValueAtTime(v, fin - .07); env.gain.linearRampToValueAtTime(0, fin);
    const sortie = ac.createGain(); sortie.gain.setValueAtTime(0, t); sortie.gain.linearRampToValueAtTime(1, t + .02); sortie.gain.setValueAtTime(1, fin - .05); sortie.gain.linearRampToValueAtTime(0, fin);
    doux.type = 'lowpass'; doux.frequency.value = 2400; const l = [lfo, dose, env, doux, sortie];
    for (const [k, g] of [[1, 2.2], [2.3, .8]]) { const q = ac.createBiquadFilter(), w = ac.createGain(); q.type = 'bandpass'; q.Q.value = 3.5; q.frequency.setValueAtTime(a * k, t); q.frequency.exponentialRampToValueAtTime(b * k, fin); w.gain.value = g; l.push(q, w); x.connect(q).connect(w).connect(env) }
    libere(x, ...l); env.connect(doux).connect(sortie).connect(bus); for (const o of [x, lfo]) { o.start(t); o.stop(fin + .02) }
  }

  /* une voix par Blee, toujours juste : o = octave, l = [onde, harmonique, dose], f = la bouche qui s'ouvre puis se ferme, q = nasalité, w = vibrato [vitesse, ampleur], a = attaque, g = volume */
  const TIMBRES = [
    {o: 1, l: [['triangle', 1, 1], ['sine', 2, .25]], f: [700, 1500, 800], q: 1, w: [5.5, .008], a: .035, g: 1}, // rond
    {o: .5, l: [['sawtooth', 1, .7], ['sine', 1, .6]], f: [260, 620, 320], q: 2, w: [4, .005], a: .06, g: 1}, // gros grave
    {o: 2, l: [['sine', 1, 1], ['sine', 2, .08]], f: [3000, 4000, 3000], q: .7, w: [6.8, .014], a: .07, g: 1}, // petite flûte
    {o: 1, l: [['square', 1, .5]], f: [900, 1250, 1000], q: 6, w: [5, .004], a: .02, g: 1}, // du nez
    {o: 1, l: [['sawtooth', 1, .5], ['sawtooth', 1.004, .5]], f: [300, 2100, 350], q: 4, w: [3.5, .006], a: .03, g: 1}, // ouah
    {o: 1, l: [['sine', 1, .8], ['sine', 3, .35], ['sine', 5, .14]], f: [4000, 2500, 900], q: .7, w: [9, .01], a: .012, g: 1}, // boîte à musique
  ];
  function dou(t, f, d, v, i = 0, bus = piste) {
    const T = TIMBRES[i % 6], bis = i > 5 ? 1.45 : 1, g = ac.createGain(), q = ac.createBiquadFilter(), lfo = ac.createOscillator(), dose = ac.createGain(), fin = t + d; // au-delà de six, même famille mais bouche plus petite
    f *= T.o; v *= T.g;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + T.a); g.gain.setValueAtTime(v, fin - d * .5); g.gain.linearRampToValueAtTime(0, fin);
    q.type = 'lowpass'; q.Q.value = T.q; q.frequency.setValueAtTime(T.f[0] * bis, t); q.frequency.linearRampToValueAtTime(T.f[1] * bis, t + .1); q.frequency.linearRampToValueAtTime(T.f[2] * bis, fin);
    lfo.frequency.value = T.w[0] * bis; dose.gain.setValueAtTime(0, t); dose.gain.linearRampToValueAtTime(f * T.w[1], fin); lfo.connect(dose); lfo.start(t); lfo.stop(fin + .05); const l = [dose, q, g];
    for (const [o, k, w] of T.l) { const x = ac.createOscillator(), n = ac.createGain(); x.type = o; x.frequency.setValueAtTime(f * k * .95, t); x.frequency.exponentialRampToValueAtTime(f * k, t + .06); dose.connect(x.frequency); n.gain.value = w; l.push(x, n); x.connect(n).connect(q); x.start(t); x.stop(fin + .02) }
    libere(lfo, ...l); q.connect(g).connect(bus);
  }
  /* les Blees chantent : un seul de temps en temps, le refrain seulement à plusieurs et en accord */
  let tour = 0;
  function chante(t, acc, c, d, ensemble) {
    const ids = API.choeur(), n = ids.length; if (!n || (ensemble && n < 2)) return;
    const qui = ensemble ? [...ids.keys()] : [tour++ % n];
    qui.forEach((k, r) => dou(t + r * .008, hz(acc[c - r % 3] + 12), d, .12 / Math.sqrt(qui.length), ids[k]));
    setTimeout(() => API.chanteur(qui), Math.max(0, (t - ac.currentTime) * 1000));
  }

  const AVANCE = .8; // secondes de musique prêtes d'avance : un PC qui se fige un instant ne la coupe plus
  function musique() {
    if (!ac || ac.state !== 'running' || !on.musique || pause) { if (quand) nouvellePiste(); quand = 0; return }
    if (quand < ac.currentTime) quand = ac.currentTime + .06;
    while (quand < ac.currentTime + AVANCE) {
      const k = MUS[style] || MUS.monstre, n = k.n || 16, dt = 15 / k.bpm / vite, mes = pas / n | 0, i = pas % n;
      const acc = k.ac[mes % k.ac.length], t = quand + (k.sw && i % 4 === 2 ? dt * k.sw * 2 : 0), nt = c => c >= '0' ? acc[+c] : null, joue = (c, f) => { const x = nt(c); if (x !== null) f(x) };
      joue(k.basse[i], x => note(hz(x - 12), t, dt * 2.6, {o: 'triangle', v: .26, bus: piste}));
      joue(k.arp[i], x => note(hz(x), t, dt * 1.6, {o: k.o === 'sine' ? 'triangle' : k.o, v: k.o === 'triangle' || k.o === 'sine' ? .09 : .035, bus: piste, filtre: 2200}));
      // la mélodie entre après 4 mesures, puis respire
      if (mes % 16 >= 4 && mes % 16 < 12) joue(k.chant[mes % 2][i], x => { for (const d of [1, 1.005]) note(hz(x + 12) * d, t, dt * 3, {o: k.o, v: k.o === 'triangle' || k.o === 'sine' ? .07 : .026, bus: piste, filtre: 3000, att: .015}) });
      // quand la mélodie se tait, le groupe chante deux mesures de refrain ; sinon une note seule, rarement
      const c = REFRAIN[mes % 2][i];
      if (mes % 16 >= 14) { if (c >= '0') chante(t, acc, +c, dt * 3.4, true) } else if (mes % 8 === 5 && i === n - 4) chante(t, acc, 3, dt * 3.4);
      if (k.b[0][i] === 'x') note(130, t, .16, {o: 'sine', v: .38, bus: piste, vers: 42});
      if (k.b[1][i] === 'x') bruit(t, .13, {f: 1700, type: 'bandpass', v: .16, bus: piste, q: .7});
      if (k.b[2][i] === 'x') bruit(t, .04, {f: 7500, type: 'highpass', v: .055, bus: piste});
      quand += dt; pas++;
    }
  }

  function reveille() {
    if (!ac) {
      ac = new (window.AudioContext || webkitAudioContext)({latencyHint: 'balanced'});
      const c = ac.createDynamicsCompressor(); c.connect(ac.destination);
      busM = ac.createGain(); busM.gain.value = .42; busM.connect(c); busS = ac.createGain(); busS.gain.value = .9; busS.connect(c); nouvellePiste();
      souffle = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = souffle.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
      setInterval(musique, 100);
    }
    if (ac.state !== 'running') return ac.resume();
  }
  const pret = () => ac && ac.state === 'running' && on.effets;
  const fx = f => (...a) => { if (pret()) f(ac.currentTime + .01, ...a) };
  /* baisse la musique sous un gros bruitage */
  const baisse = (t, d) => { const g = busM.gain; g.cancelScheduledValues(t); g.setValueAtTime(.42, t); g.linearRampToValueAtTime(.1, t + .05); g.setValueAtTime(.1, t + d); g.linearRampToValueAtTime(.42, t + d + .6) };
  /* la ménagerie : h = hauteur */
  const BETES = {
    canard(t, h = 1, v = .2, bus = busS) { note(430 * h, t, .17, {o: 'sawtooth', v, bus, vers: 270 * h, filtre: 1700, att: .012}); note(870 * h, t, .12, {o: 'square', v: v * .3, bus, vers: 540 * h, filtre: 2400}); bruit(t, .1, {f: 1300, type: 'bandpass', v: v * .5, bus, q: 3}) },
    chevre(t, h = 1, v = .15, bus = busS) { gorge(t, .55, {f: 340 * h, vers: 300 * h, bouche: [1000, 800], v, bus, trem: 9, prof: .4}) },
  };
  const REFRAIN = ['3.....3.4.......', '5...4...3.3.....'];
  const VOIX = [[330, 520], [200, 140], [620, 880], [260, 300], [440, 330], [160, 260]];

  const API = {
    choeur: () => [], chanteur() {}, dou: fx((t, i, v = .12) => dou(t, hz(16), .45, v, i)), // les deux premiers sont remplis par l'écran : numéros des Blees visibles, et lesquels animer
    /* un Blee tombe du ciel : sifflet, rebond, puis il se présente */
    arrive: fx((t, i) => { note(1700, t, .36, {o: 'sine', v: .16, vers: 330, att: .03}); note(150, t + .36, .16, {o: 'sine', v: .5, vers: 55}); bruit(t + .36, .07, {f: 700, v: .25}); [12, 16, 19, 24].forEach((n, k) => note(hz(n + 12), t + .5 + k * .075, k === 3 ? .4 : .12, {o: 'triangle', v: .2})); dou(t + .9, hz([12, 16, 19][i % 3]), .32, .22, i, busS) }),
    /* souffle qui monte, puis petit sifflement */
    ronfle: fx(t => { bruit(t, 1, {f: 180, vers: 420, v: .5, q: 2, att: .75}); bruit(t + 1.2, 1, {f: 900, vers: 350, type: 'bandpass', v: .09, q: 1.5, att: .2}); note(660, t + 1.25, .9, {o: 'sine', v: .045, vers: 420, att: .2}) }),
    on, reveille, pret: () => !!ac && ac.state === 'running',
    bascule(k) { on[k] = !on[k]; try { localStorage.setItem(k, on[k] ? '1' : '0') } catch {} },
    style(s) { if (s !== style) { style = s; pas = 0; if (quand) nouvellePiste(); quand = quand && ac ? ac.currentTime + .25 : 0 } },
    vite(x) { vite = x }, pause(x) { pause = x },
    suite: fx((t, notes, o = 'square', v = .06) => { for (const [f, d] of notes) { note(f, t, d, {o, v, filtre: 5000}); t += d * .8 } }),
    voix: fx((t, i) => { const [a, b] = VOIX[i % 6], h = 1 + (i / 6 | 0) * .25; note(a * h, t, .09, {o: 'sawtooth', v: .12, vers: b * h, filtre: 1800}); note(b * h, t + .1, .12, {o: 'sawtooth', v: .12, vers: a * h * 1.1, filtre: 1600}) }),
    souffle: fx(t => { bruit(t, .45, {f: 300, vers: 5200, type: 'bandpass', v: .22, q: 1.2, att: .15}) }),
    jingle: fx(t => { baisse(t, 1); [0, 4, 7, 12, 7, 12, 16].forEach((n, i) => note(hz(n + 12), t + i * .09, i === 6 ? .6 : .14, {v: .09, filtre: 4000})); bruit(t + .54, .7, {f: 6000, type: 'highpass', v: .1}) }),
    tada: fx(t => { for (const n of [0, 4, 7]) note(hz(n + 12), t, .12, {o: 'sawtooth', v: .06, filtre: 3500}); for (const n of [0, 4, 7, 12]) note(hz(n + 17), t + .15, .7, {o: 'sawtooth', v: .05, filtre: 3500}); bruit(t + .15, .6, {f: 6500, type: 'highpass', v: .09}) }),
    trombone: fx(t => { baisse(t, 1.7); [[233, .3], [220, .3], [208, .3], [196, .95]].forEach(([f, d], i) => note(f, t + i * .32, d, {o: 'sawtooth', v: .17, vers: i === 3 ? 165 : f * .97, filtre: 1100, att: .03})) }),
    boum: fx(t => { baisse(t, 1.6); bruit(t, 1.5, {f: 2600, vers: 60, v: .9}); note(120, t, 1.1, {o: 'sine', v: .8, vers: 28}); bruit(t, .08, {f: 4000, type: 'highpass', v: .5}) }),
    tambour: fx((t, d = 1.2) => { for (let x = 0; x < d; x += .045) bruit(t + x, .05, {f: 1500, type: 'bandpass', v: .05 + .14 * x / d, q: .8}); bruit(t + d, .8, {f: 5500, type: 'highpass', v: .18}); note(110, t + d, .25, {o: 'sine', v: .5, vers: 45}) }),
    bravo: fx(t => { for (let i = 0; i < 90; i++) bruit(t + Math.random() ** 1.4 * 3, .03, {f: 900 + Math.random() * 1600, type: 'bandpass', v: .07 + Math.random() * .08, q: 1.5}) }),
    fanfare: fx(t => { baisse(t, 2.4); [[0, .14], [0, .14], [0, .14], [5, .4], [9, .2], [12, .9]].reduce((x, [n, d]) => { for (const h of [0, 4, 7]) note(hz(n + h + 12), x, d * 1.3, {o: 'sawtooth', v: .1, filtre: 3200, att: .02}); return x + d }, t) }),
    pop: fx(t => note(320, t, .09, {o: 'sine', v: .25, vers: 900})),
    piece: fx((t, n = 0) => { note(988 * (1 + n * .06), t, .07, {v: .06}); note(1319 * (1 + n * .06), t + .07, .25, {v: .06}) }),
    tic: fx((t, fort) => note(fort ? 1250 : 900, t, .045, {o: 'triangle', v: fort ? .35 : .16})),
    bois: fx(t => note(1500, t, .03, {o: 'triangle', v: .22, vers: 700})),
    tampon: fx((t, oui) => { note(150, t, .14, {o: 'sine', v: .6, vers: 50}); bruit(t, .06, {f: 900, v: .4}); (oui ? [12, 19] : [3, -3]).forEach((n, i) => note(hz(n + 12), t + .1 + i * .11, .22, {v: .07, filtre: 3000})) }),
    liquide: fx((t, d = 1.4) => { for (let i = 0; i < 16; i++) { const x = t + i * d / 16 + Math.random() * .04, f = 260 + i * 28 + Math.random() * 90; note(f, x, .07, {o: 'sine', v: .09, vers: f * 1.7}) } }),
    galop: fx(t => { note(190, t, .05, {o: 'sine', v: .25, vers: 90}) }),
    canard: fx((t, h) => BETES.canard(t, h, .25)), chevre: fx((t, h) => BETES.chevre(t, h, .2)),
    meuh: fx(t => { for (const d of [1, 1.01]) note(155 * d, t, 1.1, {o: 'sawtooth', v: .28, vers: 105, filtre: 650, att: .18}) }),
    pet: fx(t => { for (let i = 0, x = t; i < 16; i++, x += .024 + i * .0022) note(100 - i * 2.5 + Math.random() * 26, x, .04, {o: 'sawtooth', v: .4, filtre: 480}) }),
    boing: fx(t => { note(150, t, .13, {o: 'triangle', v: .35, vers: 540}); for (let i = 0; i < 9; i++) note(430 + (i % 2 ? 95 : -95) * (1 - i / 9), t + .11 + i * .05, .06, {o: 'triangle', v: .28 * (1 - i / 10)}) }),
    sifflet: fx((t, bas) => note(bas ? 1500 : 380, t, .6, {o: 'sine', v: .2, vers: bas ? 260 : 1700, att: .03})),
    klaxon: fx(t => { for (const x of [0, .24]) for (const f of [311, 392]) note(f, t + x, .18, {o: 'sawtooth', v: .13, filtre: 1500, att: .01}) }),
    cri: fx(t => { note(600, t, .24, {o: 'sawtooth', v: .15, vers: 980, filtre: 1900, att: .03}); note(980, t + .22, .7, {o: 'sawtooth', v: .15, vers: 240, filtre: 1600}) }),
    chute: fx((t, d = 1) => { baisse(t, d); note(1500, t, d, {o: 'sine', v: .17, vers: 260, att: .1}); note(90, t, d, {o: 'sawtooth', v: .2, vers: 210, filtre: 750, att: .05}); note(97, t, d, {o: 'sawtooth', v: .2, vers: 225, filtre: 750, att: .05}) }),
    ovni: fx((t, d = 1.7) => { for (let x = 0, i = 0; x < d; x += .055, i++) note(720 + Math.sin(i * .9) * 170, t + x, .08, {o: 'sine', v: .11}) }),
  };
  const tire = l => l[Math.random() * l.length | 0];
  API.rate = () => tire([API.trombone, API.trombone, API.pet, API.chevre, () => API.sifflet(true), API.cri])();
  API.bof = () => tire([API.pop, API.boing, API.canard, API.klaxon, API.pet])();
  return API;
})();
window.Son = Son; // la page du mode test y accède
