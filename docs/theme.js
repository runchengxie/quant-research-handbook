(function () {
  'use strict';

  var STORAGE_KEY = 'quant-research-handbook-theme';
  var MODES = ['system', 'light', 'dark'];
  var TEXT = {
    en: {
      name: { system: 'System', light: 'Light', dark: 'Dark' },
      title: {
        system: 'Theme: System. Switch to Light',
        light: 'Theme: Light. Switch to Dark',
        dark: 'Theme: Dark. Switch to System'
      }
    },
    zh: {
      name: { system: '跟随系统', light: '浅色', dark: '深色' },
      title: {
        system: '主题：跟随系统。点击切换到浅色',
        light: '主题：浅色。点击切换到深色',
        dark: '主题：深色。点击切换到跟随系统'
      }
    }
  };

  var root = document.documentElement;

  function readMode() {
    var saved = null;
    try {
      saved = window.localStorage.getItem(STORAGE_KEY);
    } catch (error) {}
    return MODES.indexOf(saved) === -1 ? 'system' : saved;
  }

  function saveMode(mode) {
    try {
      window.localStorage.setItem(STORAGE_KEY, mode);
    } catch (error) {}
  }

  function applyMode(mode) {
    if (mode === 'system') {
      root.removeAttribute('data-theme');
    } else {
      root.setAttribute('data-theme', mode);
    }
  }

  function labels() {
    return /^zh/i.test(root.lang || '') ? TEXT.zh : TEXT.en;
  }

  var mode = readMode();
  applyMode(mode);

  function updateButton(button) {
    var text = labels();
    button.textContent = text.name[mode];
    button.title = text.title[mode];
    button.setAttribute('aria-label', text.title[mode]);
  }

  function init() {
    var button = document.getElementById('theme-toggle');
    if (!button) return;
    updateButton(button);
    root.classList.add('js');
    function refreshMode() {
      mode = readMode();
      applyMode(mode);
      updateButton(button);
    }
    window.addEventListener('pageshow', function (event) {
      if (event.persisted) refreshMode();
    });
    window.addEventListener('storage', function (event) {
      if (event.key === STORAGE_KEY || event.key === null) refreshMode();
    });
    button.addEventListener('click', function () {
      mode = MODES[(MODES.indexOf(mode) + 1) % MODES.length];
      applyMode(mode);
      saveMode(mode);
      updateButton(button);
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
