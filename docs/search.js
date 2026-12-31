// All entries and both term names are in the HTML, including when opened locally.
const query = document.getElementById('query');
const category = document.getElementById('category');
const langLink = document.getElementById('switch');
const alternate = langLink.getAttribute('href');
const params = new URLSearchParams(location.search);
const chinese = document.documentElement.lang === 'zh-CN';

function normalize(value) {
  return value.normalize('NFKC').toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
}

const sections = Array.from(document.querySelectorAll('section'), section => ({
  section,
  rows: Array.from(section.querySelectorAll('.entry'), entry => {
    const names = [entry.id, entry.querySelector('a').textContent, entry.querySelector('span').textContent];
    return {
      entry,
      names: names.map(normalize),
      words: names.join(' ').normalize('NFKC').toLowerCase().split(/[^a-z0-9]+/),
      definition: normalize(entry.querySelector('dd').textContent),
    };
  }),
}));

function syncLinks(hash) {
  const state = new URLSearchParams();
  if (query.value.trim()) state.set('q', query.value.trim());
  if (category.value) state.set('category', category.value);
  const suffix = (state.size ? '?' + state : '') + hash;
  langLink.href = alternate + suffix;
  // Some browsers restrict history updates for file: URLs.
  try {
    history.replaceState(null, '', location.pathname + suffix);
  } catch {
    // Searching and switching languages remain available offline.
  }
}

function filter(hash = '') {
  const term = normalize(query.value);
  // A short acronym like IR should not match every occurrence of "first".
  const short = /^[a-z]{1,3}$/.test(term);
  let count = 0;
  for (const {section, rows} of sections) {
    const eligible = !category.value || category.value === section.dataset.category;
    let shown = 0;
    for (const row of rows) {
      const match = short ? row.words.some(word => word.startsWith(term))
        : row.names.some(name => name.includes(term)) || row.definition.includes(term);
      row.entry.hidden = !(eligible && match);
      if (!row.entry.hidden) shown++;
    }
    section.hidden = !shown;
    count += shown;
  }
  document.getElementById('count').textContent = chinese ? `${count} 个词条` : `${count} ${count === 1 ? 'term' : 'terms'}`;
  document.getElementById('empty').hidden = count > 0;
  syncLinks(hash);
}

function followAnchor() {
  const target = document.getElementById(location.hash.slice(1));
  if (target && target.closest('[hidden]')) {
    query.value = category.value = '';
    filter(location.hash);
  }
  syncLinks(location.hash);
  if (target) target.scrollIntoView();
}

query.value = params.get('q') || '';
category.value = params.get('category') || '';
if (category.selectedIndex < 0) category.value = '';
query.addEventListener('input', () => filter());
category.addEventListener('change', () => filter());
document.getElementById('clear').addEventListener('click', () => {
  query.value = category.value = '';
  filter();
  query.focus();
});
window.addEventListener('hashchange', followAnchor);
document.querySelector('[role="search"]').hidden = false;
filter(location.hash);
followAnchor();
