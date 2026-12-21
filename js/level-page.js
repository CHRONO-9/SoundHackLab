/**
 * SoundHack Lab — Level Page Renderer (Category Tile View)
 */
(function () {
  const STORAGE_KEY = 'soundhack_done_articles';

  function getDoneSet() {
    try {
      return new Set(JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]'));
    } catch (e) {
      return new Set();
    }
  }

  function renderArticleTile(article, stepNum, isDone, isNext, levelId) {
    const tileClass = `article-tile${isDone ? ' is-done' : ''}${isNext ? ' is-next' : ''}`;
    const stepLabel = isNext ? `NEXT · STEP ${String(stepNum).padStart(2, '0')}` : `STEP ${String(stepNum).padStart(2, '0')}`;
    return `
      <div class="${tileClass}" onclick="openTileArticle(event, '${article.url}')">
        <div>
          <div class="article-tile-meta-row">
            <span class="article-tile-kicker">${article.levelLabel}</span>
            <span class="article-tile-step">${stepLabel}</span>
          </div>
          <a href="${article.url}" class="article-tile-title">${article.title}</a>
          <div class="article-tile-practice">${article.practice}</div>
        </div>
        <div class="article-tile-footer">
          <a href="${article.url}" class="article-tile-read">記事を開く →</a>
          <button class="check-btn ${isDone ? 'done' : ''}" onclick="toggleLevelDone(event, '${article.id}', '${levelId}')">
            ${isDone ? '✓ 習得済み' : '未習得'}
          </button>
        </div>
      </div>
    `;
  }

  window.openTileArticle = function (event, url) {
    if (event.target.closest('a, button')) return;
    window.location.href = url;
  };

  window.toggleLevelDone = function (event, id, levelId) {
    event.stopPropagation();
    const doneSet = getDoneSet();
    if (doneSet.has(id)) {
      doneSet.delete(id);
    } else {
      doneSet.add(id);
    }
    localStorage.setItem(STORAGE_KEY, JSON.stringify([...doneSet]));
    window.renderLevelPage(levelId);
  };

  window.renderLevelPage = function (levelId) {
    const levels = window.SOUNDHACK_LEVELS || [];
    const articles = window.SOUNDHACK_ARTICLES || [];
    const columns = window.SOUNDHACK_COLUMNS || [];
    const levelIndex = levels.findIndex(l => l.id === levelId);
    const level = levels[levelIndex];

    if (!level) return;

    const lvArticles = articles.filter(a => a.level === levelId);
    const doneSet = getDoneSet();
    const total = lvArticles.length;
    const doneCount = lvArticles.filter(a => doneSet.has(a.id)).length;
    const percent = total > 0 ? Math.round((doneCount / total) * 100) : 0;
    const nextArticle = lvArticles.find(a => !doneSet.has(a.id));

    const progressPanel = document.getElementById('level-progress-panel');
    if (progressPanel) {
      if (total === 0) {
        progressPanel.innerHTML = `
          <div class="progress-header">
            <span class="progress-label">${level.step} PROGRESS（習得進捗）</span>
            <span class="progress-stats">公開準備中</span>
          </div>
          <div class="progress-track" aria-hidden="true">
            <div class="progress-fill" style="width:0%;"></div>
          </div>
          <div class="next-step-card">
            <div class="next-step-info">
              <span class="next-step-kicker">COMING SOON</span>
              <div class="next-step-title">このレベルの記事は現在制作・準備中です。</div>
              <div class="next-step-practice">公開済みの Level 1・Level 2 から順に進めながら公開をお待ちください。</div>
            </div>
            <a href="index.html" class="next-step-cta">トップへ戻る →</a>
          </div>
        `;
      } else {
        const nextBlock = nextArticle
          ? `
            <div class="next-step-card">
              <div class="next-step-info">
                <span class="next-step-kicker">${doneCount === 0 ? 'FIRST STEP（最初の一歩）' : 'RECOMMENDED NEXT（次のおすすめ）'}</span>
                <a href="${nextArticle.url}" class="next-step-title">${nextArticle.title}</a>
                <div class="next-step-practice">${nextArticle.practice}</div>
              </div>
              <a href="${nextArticle.url}" class="next-step-cta">${doneCount === 0 ? 'ここから始める →' : '続きへ進む →'}</a>
            </div>
          `
          : `
            <div class="next-step-card">
              <div class="next-step-info">
                <span class="next-step-kicker">LEVEL COMPLETED（このレベルをすべて習得）</span>
                <div class="next-step-title">${level.step}「${level.title}」の全 ${total} 記事を習得しました！</div>
                <div class="next-step-practice">復習したい記事を選ぶか、次のレベルへ進んでみましょう。</div>
              </div>
            </div>
          `;

        progressPanel.innerHTML = `
          <div class="progress-header">
            <span class="progress-label">${level.step} PROGRESS（習得進捗）</span>
            <span class="progress-stats">${doneCount} / ${total} 習得済み (${percent}%)</span>
          </div>
          <div class="progress-track" aria-hidden="true">
            <div class="progress-fill" style="width:${percent}%;"></div>
          </div>
          ${nextBlock}
        `;
      }
    }

    const categoriesRoot = document.getElementById('level-categories-root');
    if (categoriesRoot) {
      if (lvArticles.length === 0) {
        categoriesRoot.innerHTML = `
          <div class="level-empty-box">
            <strong>${level.step}：${level.title}</strong> の記事は順次公開予定です。<br>
            基礎知識（Level 1）や音の仕組み（Level 2）の記事を学びながらお待ちください。
          </div>
        `;
      } else {
        let stepCounter = 0;
        const cats = level.categories || [];
        const sectionsHtml = cats.map(cat => {
          const catArticles = lvArticles.filter(a => a.category === cat.id);
          if (catArticles.length === 0) return '';
          const tilesHtml = catArticles.map(a => {
            stepCounter += 1;
            const isDone = doneSet.has(a.id);
            const isNext = nextArticle && nextArticle.id === a.id;
            return renderArticleTile(a, stepCounter, isDone, isNext, levelId);
          }).join('');
          return `
            <section class="category-section" id="${cat.id}">
              <div class="category-header">
                <h2>${cat.title}</h2>
                <span class="category-count">${catArticles.length} ARTICLES</span>
              </div>
              <p class="category-desc">${cat.description}</p>
              <div class="article-tile-grid">
                ${tilesHtml}
              </div>
            </section>
          `;
        }).join('');

        const uncategorized = lvArticles.filter(a => !cats.some(c => c.id === a.category));
        const uncatHtml = uncategorized.length > 0
          ? `
            <section class="category-section">
              <div class="category-header">
                <h2>その他の記事</h2>
                <span class="category-count">${uncategorized.length} ARTICLES</span>
              </div>
              <div class="article-tile-grid">
                ${uncategorized.map(a => {
                  stepCounter += 1;
                  return renderArticleTile(a, stepCounter, doneSet.has(a.id), nextArticle && nextArticle.id === a.id, levelId);
                }).join('')}
              </div>
            </section>
          `
          : '';

        categoriesRoot.innerHTML = sectionsHtml + uncatHtml;
      }
    }

    const bridgeRoot = document.getElementById('level-bridge-root');
    if (bridgeRoot) {
      const bridgeCol = level.bridgeColumnId
        ? columns.find(c => c.id === level.bridgeColumnId && c.status === 'published' && c.url)
        : null;
      bridgeRoot.innerHTML = bridgeCol
        ? `
          <div style="margin-top:36px;">
            <a href="${bridgeCol.url}" class="index-bridge-row" style="border-top:1px solid var(--line);">
              <div class="index-bridge-badge">${bridgeCol.badge}</div>
              <div class="index-content">
                <span class="index-bridge-meta">${bridgeCol.levelLabel}</span>
                <span class="index-bridge-title">${bridgeCol.title}</span>
                <div class="index-practice">${bridgeCol.summary}</div>
              </div>
              <span class="index-bridge-cta">コラムを読む →</span>
            </a>
          </div>
        `
        : '';
    }

    const navRoot = document.getElementById('level-step-nav');
    if (navRoot) {
      const prevLevel = levelIndex > 0 ? levels[levelIndex - 1] : null;
      const nextLevel = levelIndex >= 0 && levelIndex < levels.length - 1 ? levels[levelIndex + 1] : null;
      const prevLink = prevLevel
        ? `<a href="${prevLevel.url}">← ${prevLevel.step}：${prevLevel.title}</a>`
        : `<a href="index.html">← トップページ（レベル一覧）へ戻る</a>`;
      const nextLink = nextLevel
        ? `<a href="${nextLevel.url}">${nextLevel.step}：${nextLevel.title} →</a>`
        : `<a href="index.html">トップページ（レベル一覧）へ戻る →</a>`;
      navRoot.innerHTML = `${prevLink}${nextLink}`;
    }
  };
})();
