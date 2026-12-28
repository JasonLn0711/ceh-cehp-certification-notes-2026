(() => {
  const anchor = document.querySelector('#page-today .today-summary');
  const panel = document.createElement('section');
  panel.className = 'panel';
  panel.style.cssText = 'padding:1rem;margin-bottom:1rem;line-height:1.8';
  panel.dataset.noTranslate = '';
  anchor.before(panel);
  async function refresh() {
    if (!panel.getClientRects().length) return;
    try {
      const response = await fetch('/api/ceh', {cache:'no-store'});
      if (response.status === 403) { panel.textContent = ''; return; }
      if (!response.ok) throw Error();
      const s = await response.json();
      panel.textContent = s
        ? `CEH · Anki  ${s.at.slice(11,19)}　到期 ${s.due} 張　新卡 ${s.new} 張　今日已答 ${s.cards} 張／${s.answers} 次　FSRS ${s.fsrs?'已啟用':'關閉'}`
        : 'CEH · 暫無最新統計，請開啟 Anki CEH。先做未見題，再複習到期卡。';
    } catch {
      panel.textContent = 'CEH · 無法讀取統計，請查看 Anki。';
    }
  }
  new IntersectionObserver(refresh).observe(panel);
  document.addEventListener('visibilitychange', refresh);
  document.querySelector('#logout-btn').addEventListener('click', () => { panel.textContent = ''; });
  setInterval(refresh, 15000);
})();
