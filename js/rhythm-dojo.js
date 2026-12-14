/**
 * SoundHack Lab — Rhythm Dojo Pro (20 Levels across 4/4, 3/4, 6/8 + Count-in + Lamps + Final Exam)
 */
(function () {
  let running = false;
  let rafId = null;
  let bpm = 60;
  let mode = 'lv1';
  let isExam = false;
  let examBarsLeft = 0;
  let examEndTime = 0;
  let notes = [];
  let beatLines = [];
  let eighthLines = [];
  let countEvents = [];
  let nextSpawnTime = 0;
  let tieArcs = [];
  let score = 0;
  let combo = 0;
  let hitCount = 0;
  let totalCount = 0;

  const TARGET_X = 72;
  const SPEED_PX_PER_SEC = 195;
  const EXAM_CERT_KEY = 'soundhack_rhythm_exam_passed';

  const LEVEL_RECOMMENDED_BPM = {
    lv1: '60', lv2: '60', lv3: '65', lv4: '70', lv5: '75',
    lv6: '65', lv7: '70', lv8: '75', lv9: '70', lv10: '75',
    lv11: '75', lv12: '75', lv13: '75', lv14: '80', lv15: '80',
    lv16: '85', lv17: '90', lv18: '85', lv19: '85', lv20: '95',
    exam: '80'
  };

  const SVG_MAP = {
    quarter: '<svg viewBox="0 0 40 56" width="38" height="54"><ellipse cx="14" cy="40" rx="8.5" ry="6" transform="rotate(-18 14 40)" fill="#fbbf24"/><line x1="21" y1="38" x2="21" y2="8" stroke="#fbbf24" stroke-width="2.4"/></svg>',
    eighth: '<svg viewBox="0 0 44 56" width="40" height="54"><ellipse cx="14" cy="40" rx="8" ry="5.5" transform="rotate(-18 14 40)" fill="#38bdf8"/><line x1="21" y1="38" x2="21" y2="8" stroke="#38bdf8" stroke-width="2.2"/><path d="M21 8 Q34 15 31 28" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-linecap="round"/></svg>',
    sixteenth: '<svg viewBox="0 0 44 56" width="40" height="54"><ellipse cx="14" cy="40" rx="8" ry="5.5" transform="rotate(-18 14 40)" fill="#f472b6"/><line x1="21" y1="38" x2="21" y2="8" stroke="#f472b6" stroke-width="2.2"/><path d="M21 8 Q34 14 31 24" fill="none" stroke="#f472b6" stroke-width="2.3" stroke-linecap="round"/><path d="M21 16 Q34 22 31 32" fill="none" stroke="#f472b6" stroke-width="2.3" stroke-linecap="round"/></svg>',
    qrest: '<svg viewBox="0 0 36 52" width="30" height="44"><path d="M14 10 L22 19 L13 28 L21 36 C16 39, 14 44, 19 46" fill="none" stroke="#a1a1aa" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    erest: '<svg viewBox="0 0 36 52" width="30" height="44"><circle cx="13" cy="18" r="3.8" fill="#a1a1aa"/><path d="M13 18 Q21 21 23 14 L15 40" fill="none" stroke="#a1a1aa" stroke-width="2.2" stroke-linecap="round"/></svg>',
    tied: '<svg viewBox="0 0 40 56" width="36" height="52"><ellipse cx="14" cy="40" rx="8" ry="5.5" transform="rotate(-18 14 40)" fill="none" stroke="#fbbf24" stroke-width="2"/><line x1="21" y1="38" x2="21" y2="10" stroke="#fbbf24" stroke-width="1.8" stroke-dasharray="3 2"/></svg>'
  };

  const LEVEL_CONFIG = {
    lv1:  { label: 'Lv1 [4/4]：四分音符のみ（基礎）', meter: '4/4', patterns: [[{offset:0,type:'quarter'},{offset:1,type:'quarter'},{offset:2,type:'quarter'},{offset:3,type:'quarter'}]] },
    lv2:  { label: 'Lv2 [4/4]：四分音符 ＋ 四分休符', meter: '4/4', patterns: [[{offset:0,type:'quarter'},{offset:1,type:'qrest'},{offset:2,type:'quarter'},{offset:3,type:'quarter'}],[{offset:0,type:'quarter'},{offset:1,type:'quarter'},{offset:2,type:'qrest'},{offset:3,type:'quarter'}]] },
    lv3:  { label: 'Lv3 [4/4]：＋ 八分音符（タタ）', meter: '4/4', patterns: [[{offset:0,type:'quarter'},{offset:1,type:'eighth'},{offset:1.5,type:'eighth'},{offset:2,type:'quarter'},{offset:3,type:'quarter'}],[{offset:0,type:'eighth'},{offset:0.5,type:'eighth'},{offset:1,type:'quarter'},{offset:2,type:'eighth'},{offset:2.5,type:'eighth'},{offset:3,type:'quarter'}]] },
    lv4:  { label: 'Lv4 [4/4]：四分・八分・四分休符ミックス', meter: '4/4', patterns: [[{offset:0,type:'quarter'},{offset:1,type:'qrest'},{offset:2,type:'eighth'},{offset:2.5,type:'eighth'},{offset:3,type:'quarter'}],[{offset:0,type:'eighth'},{offset:0.5,type:'eighth'},{offset:1,type:'quarter'},{offset:2,type:'qrest'},{offset:3,type:'eighth'},{offset:3.5,type:'eighth'}]] },
    lv5:  { label: 'Lv5 [4/4]：八分音符連続 ＋ 休符', meter: '4/4', patterns: [[{offset:0,type:'eighth'},{offset:0.5,type:'eighth'},{offset:1,type:'eighth'},{offset:1.5,type:'eighth'},{offset:2,type:'qrest'},{offset:3,type:'eighth'},{offset:3.5,type:'eighth'}],[{offset:0,type:'quarter'},{offset:1,type:'eighth'},{offset:1.5,type:'eighth'},{offset:2,type:'eighth'},{offset:2.5,type:'eighth'},{offset:3,type:'qrest'}]] },
    lv6:  { label: 'Lv6 [3/4]：ワルツ入門（3拍子＋休符）', meter: '3/4', patterns: [[{offset:0,type:'quarter'},{offset:1,type:'quarter'},{offset:2,type:'quarter'}],[{offset:0,type:'quarter'},{offset:1,type:'qrest'},{offset:2,type:'quarter'}]] },
    lv7:  { label: 'Lv7 [3/4]：3/4拍子 ＋ 八分音符', meter: '3/4', patterns: [[{offset:0,type:'quarter'},{offset:1,type:'eighth'},{offset:1.5,type:'eighth'},{offset:2,type:'quarter'}],[{offset:0,type:'eighth'},{offset:0.5,type:'eighth'},{offset:1,type:'quarter'},{offset:2,type:'qrest'}]] },
    lv8:  { label: 'Lv8 [4/4]：＋ 八分休符（裏拍入門）', meter: '4/4', patterns: [[{offset:0,type:'quarter'},{offset:1,type:'erest'},{offset:1.5,type:'eighth'},{offset:2,type:'quarter'},{offset:3,type:'erest'},{offset:3.5,type:'eighth'}],[{offset:0,type:'erest'},{offset:0.5,type:'eighth'},{offset:1,type:'quarter'},{offset:2,type:'erest'},{offset:2.5,type:'eighth'},{offset:3,type:'quarter'}]] },
    lv9:  { label: 'Lv9 [6/8]：6/8拍子・基本のうねり', meter: '6/8', patterns: [[{offset:0,type:'eighth'},{offset:1,type:'eighth'},{offset:2,type:'eighth'},{offset:3,type:'eighth'},{offset:4,type:'eighth'},{offset:5,type:'eighth'}],[{offset:0,type:'quarter'},{offset:2,type:'eighth'},{offset:3,type:'quarter'},{offset:5,type:'eighth'}]] },
    lv10: { label: 'Lv10 [6/8]：6/8拍子 ＋ 八分休符', meter: '6/8', patterns: [[{offset:0,type:'eighth'},{offset:1,type:'erest'},{offset:2,type:'eighth'},{offset:3,type:'quarter'},{offset:5,type:'erest'}],[{offset:0,type:'quarter'},{offset:2,type:'erest'},{offset:3,type:'eighth'},{offset:4,type:'eighth'},{offset:5,type:'eighth'}]] },
    lv11: { label: 'Lv11 [4/4]：＋ タイ（伸ばすリズム）', meter: '4/4', patterns: [[{offset:0,type:'quarter'},{offset:1,type:'eighth'},{offset:1.5,type:'eighth',tieTo:2},{offset:2,type:'tied'},{offset:3,type:'quarter'}],[{offset:0,type:'eighth'},{offset:0.5,type:'eighth',tieTo:1},{offset:1,type:'tied'},{offset:2,type:'qrest'},{offset:3,type:'quarter'}]] },
    lv12: { label: 'Lv12 [3/4]：3/4拍子 ＋ タイ', meter: '3/4', patterns: [[{offset:0,type:'quarter',tieTo:1},{offset:1,type:'tied'},{offset:2,type:'quarter'}],[{offset:0,type:'eighth'},{offset:0.5,type:'eighth',tieTo:1},{offset:1,type:'tied'},{offset:2,type:'eighth'},{offset:2.5,type:'eighth'}]] },
    lv13: { label: 'Lv13 [4/4]：＋ 十六分音符（タカタカ）', meter: '4/4', patterns: [[{offset:0,type:'quarter'},{offset:1,type:'sixteenth'},{offset:1.25,type:'sixteenth'},{offset:1.5,type:'sixteenth'},{offset:1.75,type:'sixteenth'},{offset:2,type:'quarter'},{offset:3,type:'qrest'}],[{offset:0,type:'sixteenth'},{offset:0.25,type:'sixteenth'},{offset:0.5,type:'sixteenth'},{offset:0.75,type:'sixteenth'},{offset:1,type:'quarter'},{offset:2,type:'eighth'},{offset:2.5,type:'eighth'},{offset:3,type:'quarter'}]] },
    lv14: { label: 'Lv14 [4/4]：十六分 ＋ 八分休符', meter: '4/4', patterns: [[{offset:0,type:'sixteenth'},{offset:0.25,type:'sixteenth'},{offset:0.5,type:'eighth'},{offset:1,type:'erest'},{offset:1.5,type:'eighth'},{offset:2,type:'quarter'},{offset:3,type:'erest'},{offset:3.5,type:'eighth'}],[{offset:0,type:'erest'},{offset:0.5,type:'eighth'},{offset:1,type:'sixteenth'},{offset:1.25,type:'sixteenth'},{offset:1.5,type:'eighth'},{offset:2,type:'qrest'},{offset:3,type:'quarter'}]] },
    lv15: { label: 'Lv15 [6/8]：6/8拍子 ＋ タイ', meter: '6/8', patterns: [[{offset:0,type:'eighth'},{offset:1,type:'eighth',tieTo:2},{offset:2,type:'tied'},{offset:3,type:'quarter'},{offset:5,type:'eighth'}],[{offset:0,type:'quarter',tieTo:2},{offset:2,type:'tied'},{offset:3,type:'eighth'},{offset:4,type:'erest'},{offset:5,type:'eighth'}]] },
    lv16: { label: 'Lv16 [4/4]：十六分 ＋ タイ（グルーヴ）', meter: '4/4', patterns: [[{offset:0,type:'sixteenth'},{offset:0.25,type:'sixteenth'},{offset:0.5,type:'eighth',tieTo:1},{offset:1,type:'tied'},{offset:2,type:'eighth'},{offset:2.5,type:'eighth'},{offset:3,type:'qrest'}],[{offset:0,type:'quarter'},{offset:1,type:'erest'},{offset:1.5,type:'eighth',tieTo:2},{offset:2,type:'tied'},{offset:3,type:'sixteenth'},{offset:3.25,type:'sixteenth'},{offset:3.5,type:'eighth'}]] },
    lv17: { label: 'Lv17 [4/4]：十六分・裏拍ハイレベル', meter: '4/4', patterns: [[{offset:0,type:'erest'},{offset:0.5,type:'eighth',tieTo:1},{offset:1,type:'tied'},{offset:2,type:'sixteenth'},{offset:2.25,type:'sixteenth'},{offset:2.5,type:'eighth'},{offset:3,type:'erest'},{offset:3.5,type:'eighth'}],[{offset:0,type:'sixteenth'},{offset:0.25,type:'sixteenth'},{offset:0.5,type:'sixteenth'},{offset:0.75,type:'sixteenth'},{offset:1,type:'erest'},{offset:1.5,type:'eighth',tieTo:2},{offset:2,type:'tied'},{offset:3,type:'sixteenth'},{offset:3.25,type:'sixteenth'},{offset:3.5,type:'eighth'}]] },
    lv18: { label: 'Lv18 [3/4]：3/4拍子 達人（16分・タイ）', meter: '3/4', patterns: [[{offset:0,type:'sixteenth'},{offset:0.25,type:'sixteenth'},{offset:0.5,type:'eighth',tieTo:1},{offset:1,type:'tied'},{offset:2,type:'eighth'},{offset:2.5,type:'eighth'}],[{offset:0,type:'quarter'},{offset:1,type:'erest'},{offset:1.5,type:'eighth'},{offset:2,type:'sixteenth'},{offset:2.25,type:'sixteenth'},{offset:2.5,type:'sixteenth'},{offset:2.75,type:'sixteenth'}]] },
    lv19: { label: 'Lv19 [総合]：4/4・3/4・6/8 ランダム変拍子', meter: 'mixed', patterns: [] },
    lv20: { label: 'Lv20 [総合]：マスター総合（全要素・高速）', meter: 'mixed', patterns: [] }
  };

  function getMeterConfig(meter) {
    if (meter === '3/4') return { beats: 3, unitSec: 60 / bpm };
    if (meter === '6/8') return { beats: 6, unitSec: (60 / bpm) * 0.65 };
    return { beats: 4, unitSec: 60 / bpm };
  }

  function updateLampRow(meter) {
    const lamps = document.querySelectorAll('.dojo-lamp');
    const meterBadge = document.getElementById('dojo-meter-badge');
    if (meterBadge) meterBadge.textContent = meter;
    const count = meter === '3/4' ? 3 : (meter === '6/8' ? 6 : 4);
    lamps.forEach((l, i) => {
      l.style.display = i < count ? 'inline-flex' : 'none';
      l.classList.remove('lit-accent', 'lit-beat');
    });
  }

  function flashBeatLamp(beatIdx, meter) {
    const lamps = document.querySelectorAll('.dojo-lamp');
    const isStrong = beatIdx === 0 || (meter === '6/8' && beatIdx === 3);
    lamps.forEach((l, i) => {
      l.classList.remove('lit-accent', 'lit-beat');
      if (i === beatIdx) l.classList.add(isStrong ? 'lit-accent' : 'lit-beat');
    });
  }

  function playTaikoSound(isGood) {
    const c = window.getSharedAudioCtx ? window.getSharedAudioCtx() : null;
    if (!c) return;
    const now = c.currentTime;
    if (isGood) {
      const body = c.createOscillator(), bodyGain = c.createGain();
      body.type = 'triangle';
      body.frequency.setValueAtTime(320, now);
      body.frequency.exponentialRampToValueAtTime(110, now + 0.09);
      bodyGain.gain.setValueAtTime(0.75, now);
      bodyGain.gain.exponentialRampToValueAtTime(0.001, now + 0.14);
      body.connect(bodyGain); bodyGain.connect(c.destination);
      body.start(now); body.stop(now + 0.15);

      const click = c.createOscillator(), clickGain = c.createGain();
      click.type = 'sine';
      click.frequency.setValueAtTime(1250, now);
      click.frequency.exponentialRampToValueAtTime(680, now + 0.03);
      clickGain.gain.setValueAtTime(0.42, now);
      clickGain.gain.exponentialRampToValueAtTime(0.001, now + 0.04);
      click.connect(clickGain); clickGain.connect(c.destination);
      click.start(now); click.stop(now + 0.05);
    } else {
      const err = c.createOscillator(), errGain = c.createGain();
      err.type = 'sawtooth';
      err.frequency.setValueAtTime(140, now);
      err.frequency.exponentialRampToValueAtTime(85, now + 0.1);
      errGain.gain.setValueAtTime(0.28, now);
      errGain.gain.exponentialRampToValueAtTime(0.001, now + 0.12);
      err.connect(errGain); errGain.connect(c.destination);
      err.start(now); err.stop(now + 0.13);
    }
  }

  function playBgmKick(c, time) {
    const o = c.createOscillator(), g = c.createGain();
    o.frequency.setValueAtTime(110, time);
    o.frequency.exponentialRampToValueAtTime(42, time + 0.1);
    g.gain.setValueAtTime(0.24, time);
    g.gain.exponentialRampToValueAtTime(0.001, time + 0.18);
    o.connect(g); g.connect(c.destination);
    o.start(time); o.stop(time + 0.19);
  }

  function playBgmSnare(c, time) {
    const bufSize = Math.floor(c.sampleRate * 0.09);
    const buf = c.createBuffer(1, bufSize, c.sampleRate);
    const data = buf.getChannelData(0);
    for (let i = 0; i < bufSize; i++) data[i] = Math.random() * 2 - 1;
    const noise = c.createBufferSource(); noise.buffer = buf;
    const filter = c.createBiquadFilter(); filter.type = 'highpass'; filter.frequency.value = 1100;
    const g = c.createGain();
    g.gain.setValueAtTime(0.11, time);
    g.gain.exponentialRampToValueAtTime(0.001, time + 0.09);
    noise.connect(filter); filter.connect(g); g.connect(c.destination);
    noise.start(time);
  }

  function playBgmHat(c, time) {
    const bufSize = Math.floor(c.sampleRate * 0.035);
    const buf = c.createBuffer(1, bufSize, c.sampleRate);
    const data = buf.getChannelData(0);
    for (let i = 0; i < bufSize; i++) data[i] = Math.random() * 2 - 1;
    const noise = c.createBufferSource(); noise.buffer = buf;
    const filter = c.createBiquadFilter(); filter.type = 'highpass'; filter.frequency.value = 7000;
    const g = c.createGain();
    g.gain.setValueAtTime(0.045, time);
    g.gain.exponentialRampToValueAtTime(0.001, time + 0.035);
    noise.connect(filter); filter.connect(g); g.connect(c.destination);
    noise.start(time);
  }

  function triggerMeterBeat(c, now, beatIdx, meter) {
    flashBeatLamp(beatIdx, meter);
    playBgmHat(c, now);
    if (meter === '3/4') {
      if (beatIdx === 0) playBgmKick(c, now);
      else playBgmSnare(c, now);
    } else if (meter === '6/8') {
      if (beatIdx === 0) playBgmKick(c, now);
      else if (beatIdx === 3) playBgmSnare(c, now);
    } else {
      if (beatIdx === 0 || beatIdx === 2) playBgmKick(c, now);
      else playBgmSnare(c, now);
    }
  }

  function showJudge(text, color) {
    const el = document.getElementById('dojo-judge');
    if (!el) return;
    el.textContent = text;
    el.style.color = color;
    clearTimeout(el._tid);
    el._tid = setTimeout(() => { el.textContent = ''; }, 450);
  }

  function updateStats() {
    const sEl = document.getElementById('dojo-score');
    const cEl = document.getElementById('dojo-combo');
    const aEl = document.getElementById('dojo-acc');
    if (sEl) sEl.textContent = score;
    if (cEl) cEl.textContent = combo;
    if (aEl) aEl.textContent = totalCount ? Math.round((hitCount / totalCount) * 100) + '%' : '-';
  }

  function spawnBar(startTimeSec) {
    const lane = document.getElementById('dojo-lane');
    if (!lane) return 0;

    let chosenCfg;
    if (isExam || mode === 'lv19' || mode === 'lv20') {
      const keys = mode === 'lv20'
        ? ['lv11', 'lv12', 'lv13', 'lv14', 'lv15', 'lv16', 'lv17', 'lv18']
        : ['lv2', 'lv4', 'lv6', 'lv8', 'lv9', 'lv11', 'lv13', 'lv15', 'lv16'];
      chosenCfg = LEVEL_CONFIG[keys[Math.floor(Math.random() * keys.length)]];
    } else {
      chosenCfg = LEVEL_CONFIG[mode] || LEVEL_CONFIG.lv1;
    }

    const meter = chosenCfg.meter;
    const mCfg = getMeterConfig(meter);
    const chosen = chosenCfg.patterns[Math.floor(Math.random() * chosenCfg.patterns.length)];

    for (let b = 0; b < mCfg.beats; b++) {
      const lineEl = document.createElement('div');
      lineEl.className = 'dojo-beat-line';
      lane.appendChild(lineEl);
      beatLines.push({ targetTime: startTimeSec + b * mCfg.unitSec, beatIdx: b, meter: meter, ticked: false, el: lineEl });

      if (meter !== '6/8') {
        eighthLines.push({ targetTime: startTimeSec + (b + 0.5) * mCfg.unitSec, ticked: false });
      }
    }

    chosen.forEach(item => {
      const isNoHit = item.type === 'qrest' || item.type === 'erest' || item.type === 'tied';
      const nEl = document.createElement('div');
      nEl.className = `dojo-note ${item.type === 'tied' ? 'tied' : (isNoHit ? 'rest' : item.type)}`;
      nEl.innerHTML = SVG_MAP[item.type] || '';
      lane.appendChild(nEl);
      notes.push({ targetTime: startTimeSec + item.offset * mCfg.unitSec, isNoHit: isNoHit, hit: false, missed: false, el: nEl });
      if (!isNoHit) totalCount++;

      if (item.tieTo !== undefined) {
        const arcEl = document.createElement('div');
        arcEl.className = 'dojo-tie-arc';
        lane.appendChild(arcEl);
        tieArcs.push({
          t1: startTimeSec + item.offset * mCfg.unitSec,
          t2: startTimeSec + item.tieTo * mCfg.unitSec,
          el: arcEl
        });
      }
    });

    return mCfg.beats * mCfg.unitSec;
  }

  function finishExam() {
    window.stopRhythmDojo();
    const acc = totalCount ? Math.round((hitCount / totalCount) * 100) : 0;
    const passed = acc >= 80;
    if (passed) {
      try { localStorage.setItem(EXAM_CERT_KEY, 'passed'); } catch (e) {}
      const badge = document.getElementById('dojo-cert-badge');
      if (badge) badge.style.display = 'inline-block';
    }
    const box = document.getElementById('dojo-exam-result');
    if (box) {
      box.style.display = 'block';
      box.style.borderColor = passed ? '#fbbf24' : '#ef4444';
      box.innerHTML = passed
        ? `<strong>🏆 修了試験 合格！（精度 ${acc}% / Score ${score}）</strong><br>4/4・3/4・6/8を含む8小節のランダムリズムを乗り切りました！リズムマスター認定です。`
        : `<strong>修了試験 結果（精度 ${acc}% / Score ${score}）</strong><br>合格ラインは 80% 以上です。苦手なレベルを練習してからもう一度挑戦してみましょう！`;
    }
  }

  function loop() {
    if (!running) return;
    const c = window.getSharedAudioCtx();
    const now = c.currentTime;

    if (now + 2.5 > nextSpawnTime) {
      if (!isExam || examBarsLeft > 0) {
        const barDur = spawnBar(nextSpawnTime);
        nextSpawnTime += barDur;
        if (isExam) {
          examBarsLeft--;
          if (examBarsLeft === 0) examEndTime = nextSpawnTime + 0.5;
        }
      }
    }

    if (isExam && examBarsLeft === 0 && now > examEndTime) {
      finishExam();
      return;
    }

    countEvents = countEvents.filter(ce => {
      if (!ce.ticked && ce.targetTime <= now) {
        ce.ticked = true;
        triggerMeterBeat(c, now, ce.beatIdx, ce.meter);
        showJudge(`Count ${ce.beatIdx + 1}`, ce.beatIdx === 0 ? '#fbbf24' : '#38bdf8');
        return false;
      }
      return !ce.ticked;
    });

    beatLines = beatLines.filter(bl => {
      const x = TARGET_X + (bl.targetTime - now) * SPEED_PX_PER_SEC;
      if (!bl.ticked && bl.targetTime <= now) {
        bl.ticked = true;
        if (bl.beatIdx === 0) updateLampRow(bl.meter);
        triggerMeterBeat(c, now, bl.beatIdx, bl.meter);
      }
      if (x < -20) { bl.el.remove(); return false; }
      bl.el.style.left = x + 'px';
      return true;
    });

    eighthLines = eighthLines.filter(el => {
      if (!el.ticked && el.targetTime <= now) {
        el.ticked = true;
        playBgmHat(c, now);
        return false;
      }
      return !el.ticked;
    });

    tieArcs = tieArcs.filter(arc => {
      const x1 = TARGET_X + (arc.t1 - now) * SPEED_PX_PER_SEC;
      const x2 = TARGET_X + (arc.t2 - now) * SPEED_PX_PER_SEC;
      if (x2 < -20) { arc.el.remove(); return false; }
      arc.el.style.left = x1 + 'px';
      arc.el.style.width = Math.max(10, x2 - x1) + 'px';
      return true;
    });

    notes = notes.filter(n => {
      const x = TARGET_X + (n.targetTime - now) * SPEED_PX_PER_SEC;
      if (!n.isNoHit && !n.hit && !n.missed && (now - n.targetTime) > 0.17) {
        n.missed = true;
        combo = 0;
        showJudge('不可 (MISS)', '#ef4444');
        updateStats();
      }
      if (n.hit || x < -40) { n.el.remove(); return false; }
      n.el.style.left = x + 'px';
      return true;
    });

    rafId = requestAnimationFrame(loop);
  }

  window.dojoHit = function () {
    if (!running) return;
    const targetEl = document.getElementById('dojo-target');
    if (targetEl) {
      targetEl.classList.add('hit');
      setTimeout(() => targetEl.classList.remove('hit'), 80);
    }

    const c = window.getSharedAudioCtx();
    const now = c.currentTime;

    let best = null;
    let bestDiff = 999;
    for (const n of notes) {
      if (n.isNoHit || n.hit || n.missed) continue;
      const diff = Math.abs(n.targetTime - now);
      if (diff < bestDiff) {
        bestDiff = diff;
        best = n;
      }
    }

    if (best && bestDiff <= 0.16) {
      best.hit = true;
      hitCount++;
      combo++;
      if (bestDiff <= 0.08) {
        score += 100;
        showJudge('良 (PERFECT!)', '#fbbf24');
      } else {
        score += 50;
        showJudge('可 (GOOD)', '#a3e635');
      }
      playTaikoSound(true);
    } else {
      combo = 0;
      showJudge('休符・タイ / 空振り！', '#f87171');
      playTaikoSound(false);
    }
    updateStats();
  };

  window.startRhythmDojo = function (selectedMode) {
    if (window.stopAllAudio) window.stopAllAudio();
    const selectEl = document.getElementById('dojo-level-select');
    const bpmEl = document.getElementById('dojo-bpm-select');
    mode = selectedMode || (selectEl ? selectEl.value : 'lv1');
    bpm = bpmEl ? parseInt(bpmEl.value, 10) : 60;
    isExam = mode === 'exam';
    examBarsLeft = isExam ? 8 : 0;
    running = true;
    score = 0; combo = 0; hitCount = 0; totalCount = 0;
    updateStats();

    const box = document.getElementById('dojo-exam-result');
    if (box) box.style.display = 'none';

    const initMeter = (LEVEL_CONFIG[mode] && LEVEL_CONFIG[mode].meter !== 'mixed') ? LEVEL_CONFIG[mode].meter : '4/4';
    updateLampRow(initMeter);

    const c = window.getSharedAudioCtx();
    const mCfg = getMeterConfig(initMeter);
    const startAt = c.currentTime + 0.15;
    countEvents = [];
    for (let b = 0; b < mCfg.beats; b++) {
      countEvents.push({ targetTime: startAt + b * mCfg.unitSec, beatIdx: b, meter: initMeter, ticked: false });
    }
    nextSpawnTime = startAt + mCfg.beats * mCfg.unitSec;
    if (window.registerStopHook) window.registerStopHook(window.stopRhythmDojo);
    rafId = requestAnimationFrame(loop);
  };

  window.stopRhythmDojo = function () {
    running = false;
    if (rafId) { cancelAnimationFrame(rafId); rafId = null; }
    notes.forEach(n => n.el.remove());
    beatLines.forEach(b => b.el.remove());
    tieArcs.forEach(a => a.el.remove());
    notes = [];
    beatLines = [];
    eighthLines = [];
    countEvents = [];
    tieArcs = [];
    document.querySelectorAll('.dojo-lamp').forEach(l => l.classList.remove('lit-accent', 'lit-beat'));
  };

  window.renderRhythmDojo = function (containerId, defaultLevel) {
    const root = document.getElementById(containerId);
    if (!root) return;
    const def = defaultLevel || 'lv1';
    const defBpm = LEVEL_RECOMMENDED_BPM[def] || '60';
    const opts = Object.keys(LEVEL_CONFIG).map(k =>
      `<option value="${k}" ${k === def ? 'selected' : ''}>${LEVEL_CONFIG[k].label}</option>`
    ).join('') + `<option value="exam" ${def === 'exam' ? 'selected' : ''}>🏆 修了試験（8小節 / 80%以上で合格）</option>`;

    const bpms = ['60', '65', '70', '75', '80', '85', '90', '95', '100', '110'].map(v =>
      `<option value="${v}" ${v === defBpm ? 'selected' : ''}>速度：BPM ${v}</option>`
    ).join('');

    root.innerHTML = `
      <div class="rhythm-dojo">
        <div class="dojo-header">
          <div class="dojo-title">
            RHYTHM DOJO — 20段階リズムマスター
            <span id="dojo-cert-badge" style="display:none; background:#fbbf24; color:#111827; font-size:0.7rem; padding:2px 8px; margin-left:8px; border-radius:4px;">🏆 修了試験 合格済み</span>
          </div>
          <div class="dojo-stats">
            <span>Score: <strong id="dojo-score">0</strong></span>
            <span>Combo: <strong id="dojo-combo">0</strong></span>
            <span>精度: <strong id="dojo-acc">-</strong></span>
          </div>
        </div>
        <div class="btn-row" style="margin-bottom:10px; align-items:center;">
          <select id="dojo-level-select" class="minimal-btn" style="min-width:260px; padding:10px 12px;">${opts}</select>
          <select id="dojo-bpm-select" class="minimal-btn" style="padding:10px 12px;">${bpms}</select>
          <button class="minimal-btn accent" onclick="startRhythmDojo()">▶ スタート</button>
          <button class="minimal-btn" onclick="stopRhythmDojo()">■ 停止</button>
        </div>
        <div id="dojo-exam-result" class="dojo-exam-result"></div>
        <div class="dojo-lamps">
          <span>拍子 <strong id="dojo-meter-badge" style="color:#fbbf24;">4/4</strong> ランプ：</span>
          <span class="dojo-lamp">1</span><span class="dojo-lamp">2</span><span class="dojo-lamp">3</span>
          <span class="dojo-lamp">4</span><span class="dojo-lamp" style="display:none;">5</span><span class="dojo-lamp" style="display:none;">6</span>
        </div>
        <div class="dojo-lane" id="dojo-lane">
          <div class="dojo-target" id="dojo-target"></div>
          <div class="dojo-judge" id="dojo-judge"></div>
        </div>
        <button class="dojo-hit-btn" onpointerdown="dojoHit()">🥁 叩く！（Space / F / J キーでも叩けます）</button>
      </div>
    `;

    try {
      if (localStorage.getItem(EXAM_CERT_KEY) === 'passed') {
        const badge = document.getElementById('dojo-cert-badge');
        if (badge) badge.style.display = 'inline-block';
      }
    } catch (e) {}

    const selectEl = document.getElementById('dojo-level-select');
    const bpmEl = document.getElementById('dojo-bpm-select');
    if (selectEl && bpmEl) {
      selectEl.addEventListener('change', () => {
        const rec = LEVEL_RECOMMENDED_BPM[selectEl.value];
        if (rec) bpmEl.value = rec;
      });
    }
  };

  window.addEventListener('keydown', (e) => {
    if (!running || e.repeat) return;
    if (e.code === 'Space' || e.code === 'KeyF' || e.code === 'KeyJ') {
      e.preventDefault();
      window.dojoHit();
    }
  });
})();
