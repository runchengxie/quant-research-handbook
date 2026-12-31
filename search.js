// All entries and both term names are in the HTML, including when opened locally.
const query = document.getElementById('query');
const category = document.getElementById('category');
const langLink = document.getElementById('switch');
const searchBar = document.querySelector('[role="search"]');
const alternate = langLink.getAttribute('href');
const params = new URLSearchParams(location.search);
const chinese = document.documentElement.lang === 'zh-CN';

function normalize(value) {
  return value.normalize('NFKC').toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
}

function updateScrollOffset() {
  const height = searchBar.hidden ? 0 : searchBar.getBoundingClientRect().height;
  document.documentElement.style.setProperty('--scroll-offset', `${Math.ceil(height + 16)}px`);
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
  const serialized = state.toString();
  const suffix = (serialized ? '?' + serialized : '') + hash;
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

function hashTarget() {
  const raw = location.hash.slice(1);
  if (!raw) return null;
  let decoded = raw;
  try {
    decoded = decodeURIComponent(raw);
  } catch {
    // Fall back to the raw fragment when it is not valid percent-encoding.
  }
  return document.getElementById(decoded) || document.getElementById(raw);
}

function followAnchor() {
  const target = hashTarget();
  if (target && target.closest('[hidden]')) {
    query.value = category.value = '';
    filter(location.hash);
  }
  syncLinks(location.hash);
  if (!target) return;
  if (target.id === 'lookup') {
    window.scrollTo({ top: 0, left: 0 });
  } else {
    target.scrollIntoView();
  }
}

query.value = params.get('q') || '';
category.value = params.get('category') || '';
if (category.selectedIndex < 0) category.value = '';
function showFirstMatch() {
  // Reset the reading position only when the reader has passed the search bar.
  const start = searchBar.parentElement.querySelector('#lookup').getBoundingClientRect().bottom;
  if (start < 0) window.scrollBy(0, start);
  filter();
}
query.addEventListener('input', showFirstMatch);
category.addEventListener('change', showFirstMatch);
document.getElementById('clear').addEventListener('click', () => {
  query.value = category.value = '';
  showFirstMatch();
  query.focus();
});
window.addEventListener('hashchange', followAnchor);
searchBar.hidden = false;
updateScrollOffset();
if (typeof ResizeObserver !== 'undefined') {
  new ResizeObserver(updateScrollOffset).observe(searchBar);
}
window.addEventListener('resize', updateScrollOffset);
filter(location.hash);
followAnchor();
