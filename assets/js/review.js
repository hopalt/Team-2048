// Review marks for the reading copy of the script (/script/).
// Tap a line to mark it and write a note; "복사" puts every mark on the clipboard
// as plain text. Marks live in this browser's localStorage only: nothing is sent.
(function () {
  'use strict';

  var KEY = 't2048-script-marks';
  var lead = document.querySelector('p.lead');
  var ver = ((lead && lead.textContent.match(/v(\d+\.\d+\.\d+)/)) || [0, '?'])[1];

  var marks = {};
  try { marks = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { marks = {}; }
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(marks)); } catch (e) { /* private mode */ }
  }

  function clean(s) { return s.replace(/\s+/g, ' ').trim(); }

  // The line as it is quoted in the list: "speaker: words" for speech.
  function lineText(p) {
    var b = p.querySelector('b');
    if (b && p.classList.contains('say')) {
      var who = clean(b.textContent);
      return who + ': ' + clean(p.textContent.replace(b.textContent, ''));
    }
    return clean(p.textContent);
  }

  // ---- number every line and remember where it sits ----
  var lines = [];   // {id, el, where, text}
  var byId = {};
  Array.prototype.forEach.call(document.querySelectorAll('section'), function (sec) {
    var ch = (sec.id || '').replace('ch', '') + '장';
    var stage = '', part = '', trig = '', n = 0;
    Array.prototype.forEach.call(sec.children, function (el) {
      var tag = el.tagName;
      if (tag === 'H2') { stage = clean(el.textContent); part = ''; trig = ''; return; }
      if (tag === 'H3') { part = clean(el.textContent); trig = ''; return; }
      if (tag !== 'P' || el.classList.contains('lead') || el.classList.contains('top')) return;
      if (el.classList.contains('trig') || el.classList.contains('choice-h')) trig = clean(el.textContent);
      n += 1;
      var where = [ch, stage, part].filter(Boolean).join(' · ');
      if (trig && !el.classList.contains('trig') && !el.classList.contains('choice-h')) where += ' · ' + trig;
      var line = { id: sec.id + '-' + n, el: el, where: where, text: lineText(el) };
      el.id = 'L' + line.id;
      el.classList.add('rv-line');
      lines.push(line);
      byId[line.id] = line;
    });
  });

  // ---- marks saved from an older copy of the script: find their lines again ----
  Object.keys(marks).forEach(function (id) {
    var m = marks[id];
    var at = byId[id];
    if (at && at.text === m.t) { m.gone = false; return; }
    var same = lines.filter(function (l) { return l.text === m.t && !marks[l.id]; });
    var best = same.filter(function (l) { return l.where === m.w; })[0] || same[0];
    delete marks[id];
    if (best) { m.gone = false; m.w = best.where; marks[best.id] = m; }
    else { m.gone = true; marks['x' + id.replace(/^x+/, '')] = m; }
  });
  save();

  function ordered() {
    var out = [];
    lines.forEach(function (l) { if (marks[l.id]) out.push({ id: l.id, m: marks[l.id], line: l }); });
    Object.keys(marks).forEach(function (id) { if (marks[id].gone) out.push({ id: id, m: marks[id], line: null }); });
    return out;
  }

  // ---- small helpers for building the tools ----
  function el(tag, cls, text) {
    var x = document.createElement(tag);
    if (cls) x.className = cls;
    if (text) x.textContent = text;
    return x;
  }
  function button(cls, text, fn) {
    var b = el('button', cls, text);
    b.type = 'button';
    b.addEventListener('click', fn);
    return b;
  }

  // ---- the note box that opens under a marked line ----
  var box = el('div', 'rv-box');
  var area = el('textarea', 'rv-memo');
  area.rows = 2;
  area.placeholder = '어떻게 고칠지 적어 주세요. 비워 둬도 됩니다.';
  area.setAttribute('aria-label', '이 줄에 남길 메모');
  var openId = null;
  box.appendChild(area);
  var boxRow = el('div', 'rv-row');
  boxRow.appendChild(button('rv-btn rv-quiet', '표시 지우기', function () {
    if (openId) { delete marks[openId]; save(); paint(byId[openId]); }
    closeBox();
    count();
  }));
  boxRow.appendChild(button('rv-btn', '닫기', closeBox));
  box.appendChild(boxRow);
  area.addEventListener('input', function () {
    if (!openId || !marks[openId]) return;
    marks[openId].m = area.value;
    save();
    paint(byId[openId]);
  });

  function paint(line) {
    if (!line) return;
    var m = marks[line.id];
    line.el.classList.toggle('rv-on', !!m);
    line.el.classList.toggle('rv-noted', !!(m && m.m && m.m.trim()));
  }
  function closeBox() {
    openId = null;
    if (box.parentNode) box.parentNode.removeChild(box);
  }
  function openBox(line) {
    openId = line.id;
    area.value = marks[line.id].m || '';
    line.el.parentNode.insertBefore(box, line.el.nextSibling);
  }

  document.addEventListener('click', function (ev) {
    var p = ev.target.closest ? ev.target.closest('p.rv-line') : null;
    if (!p || ev.target.closest('a')) return;
    var sel = window.getSelection && String(window.getSelection());
    if (sel) return;                       // the reader is selecting text, not marking
    var line = byId[p.id.slice(1)];
    if (!line) return;
    if (!marks[line.id]) {
      marks[line.id] = { t: line.text, w: line.where, m: '', v: ver };
      save(); paint(line); count(); openBox(line);
    } else if (openId === line.id) {
      closeBox();
    } else {
      openBox(line);
    }
  });

  // ---- what goes on the clipboard ----
  function report() {
    var list = ordered();
    var out = ['[2048 디펜스 팀 대본 v' + ver + ' · 고칠 곳 ' + list.length + '개]', ''];
    list.forEach(function (x, i) {
      out.push((i + 1) + ') ' + x.m.w + (x.m.gone ? ' (지금 대본에는 없는 줄, v' + (x.m.v || '?') + ')' : ''));
      out.push('   ' + x.m.t);
      out.push('   → ' + (x.m.m && x.m.m.trim() ? x.m.m.trim().replace(/\n+/g, '\n     ') : '(메모 없음)'));
      out.push('');
    });
    return out.join('\n');
  }

  // ---- the bar at the bottom and the list sheet ----
  var bar = el('div', 'rv-bar');
  var counter = el('span', 'rv-count');
  bar.appendChild(counter);
  var listBtn = button('rv-btn', '목록', openSheet);
  var copyBtn = button('rv-btn rv-main', '복사', copy);
  bar.appendChild(listBtn);
  bar.appendChild(copyBtn);

  var toast = el('div', 'rv-toast');
  toast.setAttribute('role', 'status');
  var toastTimer = 0;
  function say(text) {
    toast.textContent = text;
    toast.classList.add('rv-show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('rv-show'); }, 2600);
  }

  function count() {
    var n = Object.keys(marks).length;
    counter.textContent = n ? '고칠 곳 ' + n + '개' : '줄을 누르면 표시';
    listBtn.disabled = copyBtn.disabled = !n;
  }

  var sheet = el('div', 'rv-sheet');
  sheet.hidden = true;
  var panel = el('div', 'rv-panel');
  sheet.appendChild(panel);
  sheet.addEventListener('click', function (ev) { if (ev.target === sheet) sheet.hidden = true; });

  function openSheet(asText) {
    panel.textContent = '';
    var list = ordered();
    panel.appendChild(el('h4', 'rv-h', '고칠 곳 ' + list.length + '개 · 대본 v' + ver));
    if (asText === true) {
      panel.appendChild(el('p', 'rv-tip', '자동 복사가 막혀 있습니다. 아래 글을 길게 눌러 모두 선택한 뒤 복사해 주세요.'));
      var ta = el('textarea', 'rv-out');
      ta.readOnly = true;
      ta.value = report();
      panel.appendChild(ta);
      setTimeout(function () { ta.focus(); ta.select(); }, 30);
    } else {
      var ul = el('ul', 'rv-list');
      list.forEach(function (x) {
        var li = el('li');
        li.appendChild(el('span', 'rv-where', x.m.w + (x.m.gone ? ' · 지금 대본에는 없는 줄' : '')));
        li.appendChild(el('span', 'rv-quote', x.m.t));
        if (x.m.m && x.m.m.trim()) li.appendChild(el('span', 'rv-note', '→ ' + x.m.m.trim()));
        var row = el('span', 'rv-row');
        if (x.line) {
          row.appendChild(button('rv-btn', '그 줄로', function () {
            sheet.hidden = true;
            openBox(x.line);
            x.line.el.scrollIntoView({ block: 'center' });
          }));
        }
        row.appendChild(button('rv-btn rv-quiet', '지우기', function () {
          delete marks[x.id]; save(); if (x.line) paint(x.line);
          if (openId === x.id) closeBox();
          count();
          if (Object.keys(marks).length) openSheet(); else sheet.hidden = true;
        }));
        li.appendChild(row);
        ul.appendChild(li);
      });
      panel.appendChild(ul);
    }
    var foot = el('div', 'rv-row rv-foot');
    foot.appendChild(button('rv-btn rv-quiet', '모두 지우기', function () {
      if (!window.confirm('표시한 ' + Object.keys(marks).length + '곳을 모두 지울까요? 되돌릴 수 없습니다.')) return;
      marks = {}; save(); closeBox();
      lines.forEach(paint); count(); sheet.hidden = true;
    }));
    foot.appendChild(button('rv-btn rv-main', '복사', copy));
    foot.appendChild(button('rv-btn', '닫기', function () { sheet.hidden = true; }));
    panel.appendChild(foot);
    sheet.hidden = false;
  }

  function copy() {
    var text = report();
    var done = function () { say('복사했습니다. 채팅에 붙여 넣어 주세요.'); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { openSheet(true); });
    } else {
      openSheet(true);
    }
  }

  // ---- put it all on the page ----
  if (lead) {
    var hint = el('p', 'lead rv-hint',
      '고칠 곳이 보이면 그 줄을 누르세요. 노랗게 표시되고 메모를 적을 수 있습니다. 다 읽은 뒤 아래 [복사]를 눌러 채팅에 붙여 넣으면 됩니다. 표시는 이 기기의 이 브라우저에만 남습니다.');
    lead.parentNode.insertBefore(hint, lead.nextSibling);
  }
  document.body.appendChild(bar);
  document.body.appendChild(sheet);
  document.body.appendChild(toast);
  document.body.classList.add('rv-ready');
  lines.forEach(paint);
  count();
})();
