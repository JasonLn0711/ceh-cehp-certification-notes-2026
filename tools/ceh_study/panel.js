(() => {
  const anchor = document.querySelector('#page-today .today-summary');
  const panel = document.createElement('section');
  panel.className = 'panel';
  panel.style.cssText = 'padding:1rem;margin-bottom:1rem;line-height:1.8';
  panel.dataset.noTranslate = '';
  anchor.before(panel);
  const plan = 'CEH · 首讀完成後，依序隔 1、3、5 天複習，第三次結束。未讀完先續讀。Anki 統計僅供參考。';
  async function refresh() {
    if (!panel.getClientRects().length) return;
    try {
      const response = await fetch('/api/ceh', {cache:'no-store'});
      if (response.status === 403) { panel.textContent = ''; return; }
      if (!response.ok) throw Error();
      const s = await response.json();
      panel.textContent = s
        ? `${plan}　${s.at.slice(11,19)} 今日已答 ${s.cards} 張／${s.answers} 次　到期 ${s.due} 張　新卡 ${s.new} 張　FSRS ${s.fsrs?'已啟用':'關閉'}`
        : plan;
    } catch {
      panel.textContent = 'CEH · 統計暫時無法讀取。';
    }
  }
  new IntersectionObserver(refresh).observe(panel);
  document.addEventListener('visibilitychange', refresh);
  document.querySelector('#logout-btn').addEventListener('click', () => { panel.textContent = ''; });
  setInterval(refresh, 15000);
})();
