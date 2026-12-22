/**
 * オトトキ — Level Page Renderer (Category Tile View)
 */
(function () {
  function renderStars(level) {
    const n = Math.max(1, Math.min(5, Number(level) || 3));
    return `<span class="course-difficulty" aria-label="難易度 ${n} / 5">難易度 <span class="course-stars">${'★'.repeat(n)}${n < 5 ? `<span class="star-empty">${'☆'.repeat(5 - n)}</span>` : ''}</span></span>`;
  }

  function renderArticleTile(article, stepNum) {
    const stepLabel = `STEP ${String(stepNum).padStart(2, '0')}`;
    const dateLabel = article.date ? `<span class="article-tile-date">${article.date.replace(/-/g, '.')}</span>` : '';
    const diffHtml = article.difficulty ? renderStars(article.difficulty) : '<span></span>';
    return `
      <div class="article-tile" onclick="openTileArticle(event, '${article.url}')">
        <div>
          <div class="article-tile-meta-row">
            <span class="article-tile-step">${stepLabel}</span>
            ${dateLabel}
          </div>
          <a href="${article.url}" class="article-tile-title">${article.title}</a>
          <div class="article-tile-practice">${article.practice}</div>
        </div>
        <div class="article-tile-footer">
          ${diffHtml}
          <a href="${article.url}" class="article-tile-read">記事を開く →</a>
        </div>
      </div>
    `;
  }

  window.openTileArticle = function (event, url) {
    if (event.target.closest('a, button')) return;
    window.location.href = url;
  };

  window.renderLevelPage = function (levelId) {
    const levels = window.SOUNDHACK_LEVELS || [];
    const articles = window.SOUNDHACK_ARTICLES || [];
    const columns = window.SOUNDHACK_COLUMNS || [];
    const levelIndex = levels.findIndex(l => l.id === levelId);
    const level = levels[levelIndex];

    if (!level) return;

    const lvArticles = articles.filter(a => a.level === levelId);

    const categoriesRoot = document.getElementById('level-categories-root');
    if (categoriesRoot) {
      if (lvArticles.length === 0) {
        categoriesRoot.innerHTML = `
          <div class="level-empty-box">
            <strong>${level.title}</strong> の記事は順次公開予定です。<br>
            基礎知識や音の仕組みの記事を学びながらお待ちください。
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
            return renderArticleTile(a, stepCounter);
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
                  return renderArticleTile(a, stepCounter);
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
        ? `<a href="${prevLevel.url}">← ${prevLevel.title}</a>`
        : `<a href="index.html">← トップページへ戻る</a>`;
      const nextLink = nextLevel
        ? `<a href="${nextLevel.url}">${nextLevel.title} →</a>`
        : `<a href="index.html">トップページへ戻る →</a>`;
      navRoot.innerHTML = `${prevLink}${nextLink}`;
    }
  };

  window.renderCoursePage = function (courseId) {
    const courses = window.SOUNDHACK_COURSES || [];
    const articles = window.SOUNDHACK_ARTICLES || [];
    const byId = new Map(articles.map(a => [a.id, a]));
    const course = courses.find(c => c.id === courseId);
    if (!course) return;

    const actionsRoot = document.getElementById('course-hero-actions');
    if (actionsRoot && course.startUrl) {
      const totalArticles = (course.phases || []).reduce((sum, p) => sum + (p.articleIds || []).length, 0);
      const diff = Math.max(1, Math.min(5, Number(course.difficulty) || 3));
      const starsHtml = `<span class="course-stars">${'★'.repeat(diff)}${diff < 5 ? `<span class="star-empty">${'☆'.repeat(5 - diff)}</span>` : ''}</span>`;
      actionsRoot.innerHTML = `
        <a href="${course.startUrl}" class="next-step-cta">${course.startLabel || '第1回から始める'} →</a>
        <span class="course-meta-pill">難易度 ${starsHtml} · 全 ${(course.phases || []).length} フェーズ · ${totalArticles} 記事</span>
      `;
    }

    const phasesRoot = document.getElementById('course-phases-root');
    if (phasesRoot) {
      let stepCounter = 0;
      phasesRoot.innerHTML = (course.phases || []).map(phase => {
        const items = (phase.articleIds || []).map(id => byId.get(id)).filter(Boolean);
        if (items.length === 0) return '';
        const tilesHtml = items.map(a => {
          stepCounter += 1;
          return renderArticleTile(a, stepCounter);
        }).join('');
        return `
          <section class="category-section" id="${phase.id}">
            <div class="category-header">
              <h2>${phase.title}</h2>
              <span class="category-count">${items.length} ARTICLES</span>
            </div>
            <p class="category-desc">${phase.description}</p>
            <div class="article-tile-grid">
              ${tilesHtml}
            </div>
          </section>
        `;
      }).join('');
    }
  };
})();
