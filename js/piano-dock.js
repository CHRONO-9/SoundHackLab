/**
 * SoundHack Lab — Persistent Experiment Keyboard Dock & Learning Progress Helper
 */
(function () {
  let ctx = null;
  let masterNode = null;
  let activeOscs = [];
  let sequenceTimers = [];
  let externalStopHooks = [];

  const FREQS = {
    'C4': 261.63, 'C#4': 277.18, 'Db4': 277.18,
    'D4': 293.66, 'D#4': 311.13, 'Eb4': 311.13,
    'E4': 329.63, 'F4': 349.23, 'F#4': 369.99, 'Gb4': 369.99,
    'G4': 392.00, 'G#4': 415.30, 'Ab4': 415.30,
    'A4': 440.00, 'A#4': 466.16, 'Bb4': 466.16,
    'B4': 493.88, 'C5': 523.25, 'C#5': 554.37, 'Db5': 554.37,
    'D5': 587.33, 'D#5': 622.25, 'Eb5': 622.25,
    'E5': 659.26, 'F5': 698.46, 'F#5': 739.99, 'Gb5': 739.99,
    'G5': 783.99
  };

  const FLAT_TO_SHARP = {
    'Db4': 'C#4', 'Eb4': 'D#4', 'Gb4': 'F#4', 'Ab4': 'G#4', 'Bb4': 'A#4',
    'Db5': 'C#5', 'Eb5': 'D#5', 'Gb5': 'F#5'
  };

  const KEY_MAP = {
    'KeyA': 'C4', 'KeyW': 'C#4', 'KeyS': 'D4', 'KeyE': 'D#4', 'KeyD': 'E4',
    'KeyF': 'F4', 'KeyT': 'F#4', 'KeyG': 'G4', 'KeyY': 'G#4', 'KeyH': 'A4',
    'KeyU': 'A#4', 'KeyJ': 'B4', 'KeyK': 'C5', 'KeyO': 'C#5', 'KeyL': 'D5',
    'KeyP': 'D#5', 'Semicolon': 'E5'
  };

  const activeVoices = {};

  function getCtx() {
    if (!ctx) {
      ctx = new (window.AudioContext || window.webkitAudioContext)();
      const comp = ctx.createDynamicsCompressor();
      comp.threshold.value = -14;
      comp.ratio.value = 4;
      comp.connect(ctx.destination);
      masterNode = comp;
    }
    if (ctx.state === 'suspended') ctx.resume();
    return ctx;
  }

  window.getSharedAudioCtx = getCtx;
  window.registerStopHook = function (fn) {
    if (typeof fn === 'function') externalStopHooks.push(fn);
  };

  function getKeyEl(note) {
    const mapped = FLAT_TO_SHARP[note] || note;
    return document.querySelector(`.piano-dock [data-note="${mapped}"]`);
  }

  function playTone(freq, dur) {
    const c = getCtx();
    const now = c.currentTime;
    const d = dur || 1.6;
    const g = c.createGain();
    g.gain.setValueAtTime(0.001, now);
    g.gain.exponentialRampToValueAtTime(0.2, now + 0.02);
    g.gain.exponentialRampToValueAtTime(0.001, now + d);

    const o = c.createOscillator();
    o.type = 'triangle';
    o.frequency.setValueAtTime(freq, now);
    o.connect(g);
    g.connect(masterNode);
    o.start(now);
    o.stop(now + d + 0.05);
    activeOscs.push(o);
  }

  window.playCustomTone = playTone;

  function clearLit() {
    document.querySelectorAll('.key-white, .key-black').forEach(k => k.classList.remove('lit'));
  }

  function ensureDockOpen() {
    const dock = document.getElementById('piano-dock');
    const btn = document.getElementById('dock-toggle-btn');
    if (dock && dock.classList.contains('collapsed')) {
      dock.classList.remove('collapsed');
      if (btn) btn.textContent = 'たたむ';
    }
  }

  window.toggleDock = function () {
    const dock = document.getElementById('piano-dock');
    const btn = document.getElementById('dock-toggle-btn');
    if (!dock) return;
    dock.classList.toggle('collapsed');
    if (btn) btn.textContent = dock.classList.contains('collapsed') ? '開く' : 'たたむ';
  };

  window.dockPlayKey = function (note, el, suppressStatus, dur) {
    clearLit();
    const target = el || getKeyEl(note);
    if (target) target.classList.add('lit');
    playTone(FREQS[note], dur || 1.2);
    if (!suppressStatus) {
      const status = document.getElementById('dock-status');
      if (status) status.textContent = `${note} (${FREQS[note]} Hz)`;
    }
    setTimeout(() => { if (target) target.classList.remove('lit'); }, Math.min(450, (dur || 1.2) * 1000));
  };

  window.dockPlayChord = function (notes, msg) {
    window.stopAllAudio();
    ensureDockOpen();
    notes.forEach((n, i) => {
      const k = getKeyEl(n);
      if (k) k.classList.add('lit');
      const tid = setTimeout(() => playTone(FREQS[n], 2.0), i * 45);
      sequenceTimers.push(tid);
    });
    const clearTid = setTimeout(clearLit, 2100);
    sequenceTimers.push(clearTid);
    const status = document.getElementById('dock-status');
    if (status && msg) status.textContent = msg;
  };

  window.playScaleSequence = function (notes, msg, stepMs, noteDur) {
    window.stopAllAudio();
    ensureDockOpen();
    const status = document.getElementById('dock-status');
    if (status && msg) status.textContent = msg;
    const interval = stepMs || 380;
    notes.forEach((n, idx) => {
      const tid = setTimeout(() => {
        if (n) window.dockPlayKey(n, null, true, noteDur);
      }, idx * interval);
      sequenceTimers.push(tid);
    });
  };

  window.playChordSequence = function (seq, stepMs, noteDur) {
    window.stopAllAudio();
    ensureDockOpen();
    const interval = stepMs || 850;
    const dur = noteDur || 0.9;
    const status = document.getElementById('dock-status');
    seq.forEach((step, idx) => {
      const tid = setTimeout(() => {
        clearLit();
        (step.notes || []).forEach((n, i) => {
          litNote(n);
          const nTid = setTimeout(() => playTone(FREQS[n], dur), i * 35);
          sequenceTimers.push(nTid);
        });
        if (status && step.label) status.textContent = step.label;
      }, idx * interval);
      sequenceTimers.push(tid);
    });
    const endTid = setTimeout(clearLit, seq.length * interval + 200);
    sequenceTimers.push(endTid);
  };

  window.playFreqsTone = function (items, msg, dur) {
    window.stopAllAudio();
    const c = getCtx();
    const now = c.currentTime;
    const d = dur || 1.6;
    items.forEach(item => {
      const o = c.createOscillator();
      const g = c.createGain();
      o.type = item.type || 'sine';
      o.frequency.setValueAtTime(item.freq, now);
      g.gain.setValueAtTime(0.001, now);
      g.gain.exponentialRampToValueAtTime(item.gain || 0.14, now + 0.03);
      g.gain.setValueAtTime(item.gain || 0.14, Math.max(now + 0.04, now + d - 0.25));
      g.gain.exponentialRampToValueAtTime(0.0001, now + d);
      o.connect(g);
      g.connect(masterNode);
      o.start(now);
      o.stop(now + d + 0.05);
      activeOscs.push(o);
    });
    const status = document.getElementById('dock-status');
    if (status && msg) status.textContent = msg;
  };

  window.playInterval = function (f1, f2, msg) {
    window.stopAllAudio();
    const c = getCtx();
    const now = c.currentTime;
    const g = c.createGain();
    g.gain.setValueAtTime(0.001, now);
    g.gain.exponentialRampToValueAtTime(0.18, now + 0.08);
    g.gain.setValueAtTime(0.18, now + 3.0);
    g.gain.exponentialRampToValueAtTime(0.0001, now + 3.8);
    g.connect(masterNode);

    // Triangle wave includes odd harmonics (3rd harmonic), making the beating between 2:3 and equal temperament audible
    [f1, f2].forEach(f => {
      const o = c.createOscillator();
      o.type = 'triangle';
      o.frequency.setValueAtTime(f, now);
      o.connect(g);
      o.start(now);
      o.stop(now + 3.85);
      activeOscs.push(o);
    });
    const status = document.getElementById('dock-status');
    if (status && msg) status.textContent = msg;
  };

  window.stopAllAudio = function () {
    sequenceTimers.forEach(t => clearTimeout(t));
    sequenceTimers = [];
    externalStopHooks.forEach(fn => { try { fn(); } catch (e) {} });
    activeOscs.forEach(o => { try { o.stop(); } catch (e) {} });
    activeOscs = [];
    clearLit();
    const status = document.getElementById('dock-status');
    if (status) status.textContent = '停止しました';
  };

  // Inject Panic Stop button, Note-Name toggle & update status hint on load
  const WHITE_LABELS = {
    'C4':'ド','D4':'レ','E4':'ミ','F4':'ファ','G4':'ソ','A4':'ラ','B4':'シ',
    'C5':'ド','D5':'レ','E5':'ミ','F5':'ファ','G5':'ソ'
  };
  document.addEventListener('DOMContentLoaded', () => {
    const dock = document.getElementById('piano-dock');
    const bar = document.querySelector('.piano-dock-bar');
    const toggleBtn = document.getElementById('dock-toggle-btn');
    if (bar && toggleBtn && !document.getElementById('dock-stop-btn')) {
      const noteBtn = document.createElement('button');
      noteBtn.id = 'dock-note-btn';
      noteBtn.className = 'dock-toggle-btn';
      noteBtn.textContent = 'ドレミ表示';
      noteBtn.onclick = function () {
        if (!dock) return;
        ensureDockOpen();
        dock.classList.toggle('show-notes');
        noteBtn.textContent = dock.classList.contains('show-notes') ? 'ドレミ非表示' : 'ドレミ表示';
      };
      bar.insertBefore(noteBtn, toggleBtn);

      const stopBtn = document.createElement('button');
      stopBtn.id = 'dock-stop-btn';
      stopBtn.className = 'dock-toggle-btn';
      stopBtn.textContent = '■ 停止';
      stopBtn.onclick = window.stopAllAudio;
      bar.insertBefore(stopBtn, toggleBtn);
    }
    document.querySelectorAll('.piano-dock .key-white').forEach(k => {
      const note = k.getAttribute('data-note');
      if (WHITE_LABELS[note] && !k.querySelector('.key-note-sub')) {
        const span = document.createElement('span');
        span.className = 'key-note-sub';
        span.textContent = WHITE_LABELS[note];
        k.insertBefore(span, k.firstChild);
      }
    });
    const status = document.getElementById('dock-status');
    if (status) {
      status.textContent = 'クリックまたはPCキーボード（A〜; / W,E,T,Y,U,O,P）で和音も鳴らせます';
    }
  });

  // PC Keyboard Polyphonic Support
  window.addEventListener('keydown', (e) => {
    if (e.repeat || e.metaKey || e.ctrlKey || e.altKey) return;
    if (document.activeElement && ['INPUT', 'TEXTAREA'].includes(document.activeElement.tagName)) return;
    const note = KEY_MAP[e.code];
    if (!note || activeVoices[e.code]) return;

    ensureDockOpen();
    const c = getCtx();
    const now = c.currentTime;
    const g = c.createGain();
    g.gain.setValueAtTime(0.001, now);
    g.gain.exponentialRampToValueAtTime(0.18, now + 0.015);
    g.gain.exponentialRampToValueAtTime(0.11, now + 0.4);

    const o = c.createOscillator();
    o.type = 'triangle';
    o.frequency.setValueAtTime(FREQS[note], now);
    o.connect(g);
    g.connect(masterNode);
    o.start(now);

    activeVoices[e.code] = { osc: o, gain: g, note: note };
    const k = getKeyEl(note);
    if (k) k.classList.add('lit');

    const playing = Object.values(activeVoices).map(v => v.note).join(' + ');
    const status = document.getElementById('dock-status');
    if (status) status.textContent = `Keyboard 再生中：${playing}`;
  });

  window.addEventListener('keyup', (e) => {
    const voice = activeVoices[e.code];
    if (!voice) return;
    const c = getCtx();
    const now = c.currentTime;
    voice.gain.gain.cancelScheduledValues(now);
    voice.gain.gain.setValueAtTime(Math.max(voice.gain.gain.value, 0.001), now);
    voice.gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.25);
    voice.osc.stop(now + 0.26);

    const k = getKeyEl(voice.note);
    if (k) k.classList.remove('lit');
    delete activeVoices[e.code];

    const remaining = Object.values(activeVoices).map(v => v.note).join(' + ');
    const status = document.getElementById('dock-status');
    if (status) {
      status.textContent = remaining ? `Keyboard 再生中：${remaining}` : 'クリックまたはPCキーボードで自由に音を確かめられます';
    }
  });

  function extractYouTubeId(val) {
    if (!val) return null;
    const m = String(val).trim().match(/(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|embed\/|shorts\/)|^)([A-Za-z0-9_-]{11})(?:[?&#]|$)/);
    return m ? m[1] : null;
  }

  // Shared Related Navigation Renderer (Prev/Next + Related Topics) + YouTube Auto-Embed
  window.initRelatedNav = function (itemId) {
    if (!itemId) return;
    const articles = window.SOUNDHACK_ARTICLES || [];
    const columns = window.SOUNDHACK_COLUMNS || [];
    const levels = window.SOUNDHACK_LEVELS || [];
    const allItems = [...articles, ...columns];
    if (allItems.length === 0) return;

    const byId = new Map(allItems.map(item => [item.id, item]));
    const current = byId.get(itemId);

    const ytId = current ? extractYouTubeId(current.youtubeId) : null;
    const videoBox = document.querySelector('.article-body .video-frame');
    if (ytId && videoBox) {
      const isLocalFile = window.location.protocol === 'file:';
      if (!isLocalFile) videoBox.classList.add('is-embedded');
      videoBox.innerHTML = isLocalFile
        ? `
          <span class="video-tag">Concept Video (YouTube)</span>
          <div style="font-size:0.95rem; font-weight:600; margin-bottom:14px;">${current.title || 'SoundHack Lab Video'}</div>
          <a href="https://youtu.be/${ytId}" target="_blank" rel="noopener noreferrer" class="video-yt-btn">▶ YouTube で動画を再生する</a>
          <div style="font-size:0.76rem; color:#a1a1aa; margin-top:10px;">※ ローカルファイル（file://）直開きでは YouTube の仕様上埋め込み再生が制限されるため、公開サイト（https://）上で埋め込み再生されます。</div>
        `
        : `
          <div class="video-embed-wrap">
            <iframe
              src="https://www.youtube.com/embed/${ytId}?rel=0"
              title="${current.title || 'SoundHack Lab Video'}"
              referrerpolicy="strict-origin-when-cross-origin"
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
              allowfullscreen
              loading="lazy"></iframe>
          </div>
        `;
    }

    const target = document.getElementById('related-nav') || document.querySelector('.article-body .step-nav');
    if (!target) return;

    function renderGroup(label, ids) {
      const resolved = (ids || []).map(id => byId.get(id)).filter(item => item && item.url);
      if (resolved.length === 0) return '';
      const cards = resolved.map(item => `
        <a href="${item.url}" class="related-card">
          <span class="related-card-meta">${item.levelLabel}</span>
          <span class="related-card-title">${item.title}</span>
        </a>
      `).join('');
      return `
        <div class="related-group">
          <div class="related-group-label">${label}</div>
          <div class="related-grid">${cards}</div>
        </div>
      `;
    }

    function renderSeqNav() {
      const articleIdx = articles.findIndex(a => a.id === itemId);
      if (articleIdx >= 0) {
        const prev = articleIdx > 0 ? articles[articleIdx - 1] : null;
        const next = articleIdx < articles.length - 1 ? articles[articleIdx + 1] : null;
        const cards = [];
        if (prev && prev.url) {
          cards.push(`
            <a href="${prev.url}" class="related-card">
              <span class="related-card-meta">← 前の記事 · ${prev.levelLabel}</span>
              <span class="related-card-title">${prev.title}</span>
            </a>
          `);
        }
        if (next && next.url) {
          cards.push(`
            <a href="${next.url}" class="related-card">
              <span class="related-card-meta">次の記事 → · ${next.levelLabel}</span>
              <span class="related-card-title">${next.title}</span>
            </a>
          `);
        }
        if (cards.length === 0) return '';
        return `
          <div class="related-group">
            <div class="related-group-label">前後のステップ（PREVIOUS / NEXT）</div>
            <div class="related-grid">${cards.join('')}</div>
          </div>
        `;
      }

      const publishedCols = columns.filter(c => c.status === 'published' && c.url);
      const colIdx = publishedCols.findIndex(c => c.id === itemId);
      if (colIdx >= 0) {
        const prevCol = colIdx > 0 ? publishedCols[colIdx - 1] : null;
        const nextCol = colIdx < publishedCols.length - 1 ? publishedCols[colIdx + 1] : null;
        const cards = [];
        if (prevCol) {
          cards.push(`
            <a href="${prevCol.url}" class="related-card">
              <span class="related-card-meta">← 前のコラム · ${prevCol.levelLabel}</span>
              <span class="related-card-title">${prevCol.title}</span>
            </a>
          `);
        }
        if (nextCol) {
          cards.push(`
            <a href="${nextCol.url}" class="related-card">
              <span class="related-card-meta">次のコラム → · ${nextCol.levelLabel}</span>
              <span class="related-card-title">${nextCol.title}</span>
            </a>
          `);
        }
        if (cards.length === 0) return '';
        return `
          <div class="related-group">
            <div class="related-group-label">前後のコラム（PREVIOUS / NEXT）</div>
            <div class="related-grid">${cards.join('')}</div>
          </div>
        `;
      }
      return '';
    }

    const seqHtml = renderSeqNav();
    const relatedHtml = current ? renderGroup('関連・次に広げる記事（RELATED TOPICS）', current.related) : '';
    const currentLevel = current && current.level ? levels.find(l => l.id === current.level) : null;
    const levelBackLink = currentLevel
      ? `<a href="${currentLevel.url}">← ${currentLevel.step}：${currentLevel.title}一覧へ</a>`
      : `<a href="index.html">← 記事一覧（TOP）へ戻る</a>`;

    const container = document.createElement('div');
    container.className = 'related-nav';
    container.id = 'related-nav';
    container.innerHTML = `
      ${seqHtml}
      ${relatedHtml}
      <div class="related-footer-links">
        ${levelBackLink}
        <a href="index.html">トップ（レベル一覧）</a>
        <a href="columns.html">読み物コラム一覧 →</a>
      </div>
    `;
    target.replaceWith(container);
  };

  // Shared Learning Progress Helper for Article Pages
  window.initArticleProgress = function (articleId) {
    if (typeof window.initRelatedNav === 'function') {
      window.initRelatedNav(articleId);
    }

    const STORAGE_KEY = 'soundhack_done_articles';
    const missionBox = document.querySelector('.mission-strip');
    if (!missionBox || !articleId) return;

    function getSet() {
      try { return new Set(JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]')); }
      catch (e) { return new Set(); }
    }

    const wrap = document.createElement('div');
    wrap.className = 'article-done-wrap';
    const btn = document.createElement('button');
    btn.className = 'check-btn';

    function render() {
      const done = getSet().has(articleId);
      btn.className = done ? 'check-btn done' : 'check-btn';
      btn.textContent = done ? '✓ この記事を習得済み' : 'この記事を習得済みにする';
    }

    btn.onclick = function () {
      const s = getSet();
      if (s.has(articleId)) s.delete(articleId);
      else s.add(articleId);
      localStorage.setItem(STORAGE_KEY, JSON.stringify([...s]));
      render();
    };

    render();
    wrap.appendChild(btn);
    missionBox.appendChild(wrap);
  };
})();
