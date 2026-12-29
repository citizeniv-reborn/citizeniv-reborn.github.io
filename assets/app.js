(function () {
	var S = window.SITE || {}, $ = function (q, e) { return (e || document).querySelector(q); }, $$ = function (q, e) { return [].slice.call((e || document).querySelectorAll(q)); };
	// on Ukrainian and Russian pages window.L holds the words of this file
	var L = window.L || {}, BASE = document.documentElement.dataset.base || '', LANG = document.documentElement.lang; function T(s) { return L[s] || s; }
	function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
	function copy(text, button) {
		var was = button.textContent;
		function done(ok) { button.textContent = ok ? T('Copied') : T('Failed'); setTimeout(function () { button.textContent = was; }, 1200); }
		function old() { var t = el('textarea'); t.value = text; t.style.position = 'fixed'; t.style.opacity = 0; document.body.appendChild(t); t.select(); var ok = false; try { ok = document.execCommand('copy'); } catch (e) {} t.remove(); button.focus(); done(ok); }
		if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(function () { done(true); }, old); else old();
	}

	// language: the choice is remembered. In files opened from the disk some browsers remember nothing between pages, there the address carries it
	var kept = /[?&]lang=en\b/.test(location.search);
	function carry(a) { if (kept && /^[\w-]+\.html/.test(a.getAttribute('href') || '')) a.href = a.getAttribute('href').replace(/\.html(\?lang=en)?/, '.html?lang=en'); }
	if (kept) { try { localStorage.setItem('lang', 'en'); if (location.protocol !== 'file:') { kept = false; history.replaceState(null, '', location.pathname + location.hash); } } catch (e) {} }
	$$('.lang a').forEach(function (a) {
		var href = a.getAttribute('href') + (a.dataset.lang === 'en' ? '?lang=en' : '');
		a.onclick = function () { try { localStorage.setItem('lang', a.dataset.lang); } catch (e) {} a.href = href + location.hash; };
	});
	$$('a[href]').forEach(function (a) { if (!a.dataset.lang) carry(a); });

	// links from site-config.js
	$$('[data-link]').forEach(function (a) { var u = S[a.dataset.link]; if (u && /^https?:\/\//.test(u)) a.href = u; else a.remove(); });
	var repo = /^[\w.-]+\/[\w.-]+$/.test(S.clientRepo || '') ? S.clientRepo : '';
	function web(u) { return /^files\//.test(u || '') ? BASE + u : /^https?:\/\//.test(u || '') ? u : ''; }
	var boxes = { client: repo ? 'https://github.com/' + repo + '/releases/latest' : web(S.clientUrl), update: web(S.updateUrl), server: web(S.serverUrl), redrp: web(S.redrpUrl) };
	$$('[data-get]').forEach(function (box) {
		var url = boxes[box.dataset.get];
		if (!url) { box.appendChild(el('p', 'none', T('No link yet. Add it in assets/site-config.js.'))); return; }
		var a = el('a', 'get', box.dataset.label); a.href = url; box.appendChild(a); var info = el('p'); box.appendChild(info);
		if (box.dataset.get === 'client' && repo && window.fetch) fetch('https://api.github.com/repos/' + repo + '/releases/latest').then(function (r) { return r.ok ? r.json() : null; }).then(function (r) {
			if (!r) return; var z = (r.assets || []).filter(function (x) { return /^client-\d+\.zip$/.test(x.name); })[0];
			if (z) { a.href = z.browser_download_url; info.textContent = (r.name || r.tag_name) + ', ' + Math.round(z.size / 1048576) + ' ' + T('MB') + ', ' + new Date(r.published_at).toLocaleDateString(LANG === 'en' ? 'en-GB' : LANG, { day: 'numeric', month: 'long', year: 'numeric' }); }
		}).catch(function () {});
	});

	// code: copy buttons
	$$('.code').forEach(function (c) { var b = el('button', 'copy', T('Copy')); b.type = 'button'; b.onclick = function () { copy($('code', c).textContent.replace(/\n$/, ''), b); }; c.appendChild(b); });
	$$('.models button').forEach(function (b) { b.onclick = function () { copy(b.dataset.name, $('b', b)); }; });

	// contents: which part is being read
	var links = $$('.toc a'), parts = links.map(function (a) { return document.getElementById(decodeURIComponent(a.hash.slice(1))); });
	if (links.length) { var mark = function () { var k = 0; parts.forEach(function (p, i) { if (p && p.getBoundingClientRect().top < 140) k = i; }); links.forEach(function (a, i) { a.classList.toggle('on', i === k); }); }; addEventListener('scroll', mark, { passive: true }); mark(); }

	// home: the lines leave together and turn down one after another
	var map = $('.map');
	if (map) {
		var svg = $('svg', map), paths = $$('path', svg);
		var draw = function () {
			var box = map.getBoundingClientRect(); if (getComputedStyle(svg).display === 'none') return;
			$$('.col', map).forEach(function (col, i) {
				var h = $('.bullet', col).getBoundingClientRect(), x = h.left + h.width / 2 - box.left, y = 98 - i * 13, r = 24 + i * 4;
				var d = 'M' + (-box.left - 20) + ' ' + y + 'H' + (x - r) + 'Q' + x + ' ' + y + ' ' + x + ' ' + (y + r) + 'V' + (h.top - box.top + 8);
				paths[i].setAttribute('d', d); paths[i].style.setProperty('--len', Math.ceil(paths[i].getTotalLength()) + 2);
			});
		};
		draw(); addEventListener('resize', draw); if (document.fonts) document.fonts.ready.then(draw);
	}

	// descriptions of natives in the language of the page
	function translate() { var t = window.NATIVE_TR; if (!t || !window.NATIVES || t.done) return; t.done = true; window.NATIVE_CATS = t.cats; window.NATIVES.forEach(function (n) { if (t.d[n[0]]) n[5] = t.d[n[0]]; }); }
	translate();

	// natives
	var N = window.NATIVES, CATS = window.NATIVE_CATS || [], page = $('#natives');
	function example(n) {
		var out = n[4].slice(), args = n[2] ? n[2].split(',') : [];
		return (out.length ? 'local ' + out.join(', ') + ' = ' : '') + n[0] + '(' + args.join(', ') + ')';
	}
	// what is known from the code of the game: n[7] types of parameters, n[8] marks, n[9] the returned value or the types of all parameters the game reads
	var TYPES = { f: T('fractional number, for example 1.0'), i: T('whole number'), b: T('true or false'), s: T('text'), P: T('ped'), V: T('car'), O: T('object'), U: T('player ID'), m: T('model hash'), '?': T('unknown') };
	var MARKS = [[1, T('does nothing')], [4, T('hidden parameters')], [8, T('doubtful')]];
	function direct(n) {
		var names = n[4].length < 2 && n[2] ? n[2].split(',') : [], sample = { f: '0.0', b: 'true' };
		var args = n[9].split('').map(function (t, i) { return names[i] || sample[t] || '0'; });
		return 'Citizen.InvokeNative(0x' + ('0000000' + n[1].toString(16).toUpperCase()).slice(-8) + ', ' + args.concat(n[4].length === 1 ? ['Citizen.ResultAsInteger()'] : []).join(', ') + ')';
	}
	if (page && N) {
		var q = $('#nq'), cat = $('#nc'), list = $('#nl'), count = $('#ncount'), more = $('#nm'), shown = 0, found = [];
		CATS.forEach(function (c, i) { var o = el('option', '', c); o.value = i; if (i === CATS.length - 1) cat.insertBefore(o, cat.options[1]); else cat.appendChild(o); });
		var row = function (n, open) {
			var w = el('div', 'nat'), b = el('button'); b.type = 'button'; b.setAttribute('aria-expanded', 'false');
			b.appendChild(el('b', '', n[0])); b.appendChild(el('span', '', '(' + n[2].replace(/,/g, ', ') + ')')); MARKS.forEach(function (m) { if (n[8] & m[0]) { b.appendChild(document.createTextNode(' ')); b.appendChild(el('i', 'mark' + m[0], m[1])); } }); if (n[5]) b.appendChild(el('em', '', n[5])); w.appendChild(b);
			b.onclick = function () {
				var m = $('.more', w); if (m) { m.remove(); b.setAttribute('aria-expanded', 'false'); return; }
				m = el('div', 'more'); b.setAttribute('aria-expanded', 'true');
				var block = function (text) { var c = el('div', 'code'), p = el('pre'), k = el('code', '', text); p.appendChild(k); c.appendChild(p); var cb = el('button', 'copy', T('Copy')); cb.type = 'button'; cb.onclick = function () { copy(text, cb); }; c.appendChild(cb); m.appendChild(c); };
				if (n[8] & 1) m.appendChild(el('p', '', T('This function is empty in GTA IV 1.0.7.0, calling it has no effect.') + (n[8] & 2 ? ' ' + T('It always returns') + ' ' + n[9] + '.' : '')));
				if (n[8] & 8) m.appendChild(el('p', '', T('Alexander Blade marked it as broken in his list. It has code, but it may do nothing useful or crash the game.')));
				block(example(n));
				if (n[8] & 4) { m.appendChild(el('p', '', T('The game reads more parameters here than the client passes, so the last ones are lost. To pass them all, call the function directly. Number of parameters:') + ' ' + n[9].length + '.')); block(direct(n)); }
				if (n[2]) { var t = el('dl'); n[2].split(',').forEach(function (x, i) { t.appendChild(el('dt', '', x)); t.appendChild(el('dd', '', TYPES[(n[7] || '')[i] || '?'])); }); m.appendChild(t); }
				var d = el('dl'); [[T('Section'), CATS[n[3]]]].concat(n[1] ? [[T('Hash'), '0x' + ('0000000' + n[1].toString(16).toUpperCase()).slice(-8)], [T('Original name'), n[0].replace(/([a-z0-9])(?=[A-Z])/g, '$1_').toUpperCase()]] : []).concat(n[6] ? [[T('Player ID'), T('Accepts IDs above 31 on servers with more than 32 slots')]] : []).forEach(function (x) { d.appendChild(el('dt', '', x[0])); d.appendChild(el('dd', '', x[1])); });
				m.appendChild(d); if (!n[1]) { var lk = el('a', '', T('Description and examples')); lk.href = 'own-natives.html#' + n[0].toLowerCase(); var lp = el('p'); lp.appendChild(lk); m.appendChild(lp); } w.appendChild(m); try { history.replaceState(null, '', '#' + n[0]); } catch (e) {}
			};
			if (open) b.onclick(); return w;
		};
		var add = function () { found.slice(shown, shown + 80).forEach(function (n) { list.appendChild(row(n)); }); shown = Math.min(found.length, shown + 80); more.hidden = shown >= found.length; };
		var filter = function () {
			var words = q.value.toLowerCase().replace(/_/g, '').split(/\s+/).filter(Boolean), c = cat.value;
			found = N.filter(function (n) { if (c === 'known' ? !n[5] : c.charAt(0) === 'm' ? !(n[8] & +c.slice(1)) : c !== '' && n[3] !== +c) return false; var t = (n[0] + ' ' + n[2] + ' ' + (n[5] || '') + ' 0x' + ('0000000' + n[1].toString(16)).slice(-8)).toLowerCase(); return words.every(function (w) { return t.indexOf(w) >= 0; }); });
			if (words.length) { var w0 = words.join(''); found.sort(function (a, b) { return rank(a, w0) - rank(b, w0); }); }
			list.textContent = ''; shown = 0; count.textContent = found.length ? T('Found') + ': ' + found.length : T('Nothing found. Try part of a name, for example car or blip.'); add();
		};
		var rank = function (n, w) { var t = n[0].toLowerCase(); return t === w ? 0 : t.indexOf(w) === 0 ? 1 : t.indexOf(w) > 0 ? 2 : 3; };
		q.oninput = cat.onchange = filter; more.onclick = add;
		var openHash = function () { var h = decodeURIComponent(location.hash.slice(1)), n = N.filter(function (x) { return x[0] === h; })[0]; if (!n) return false; q.value = h; cat.value = ''; filter(); var b = $('button', list); if (b && b.getAttribute('aria-expanded') === 'false') b.click(); return true; };
		if (!openHash()) filter(); addEventListener('hashchange', openHash);
	}

	// search
	var dlg = $('#search'), inp = $('input', dlg), hits = $('.hits', dlg), sel = 0;
	function load(cb) {
		var tail = LANG === 'en' ? '' : '-' + LANG, files = [];
		if (!window.INDEX) files.push('search-index' + tail + '.js'); if (!window.NATIVES) files.push('natives.js'); if (tail && !window.NATIVE_TR) files.push('natives' + tail + '.js');
		var left = files.length; if (!left) return cb();
		files.forEach(function (f) { var s = el('script'); s.src = BASE + 'assets/' + f; s.onload = s.onerror = function () { if (!--left) { translate(); cb(); } }; document.head.appendChild(s); });
	}
	function marked(node, text, words) { var i = 0, low = text.toLowerCase(); while (i < text.length) { var best = -1, len = 0; words.forEach(function (w) { var p = low.indexOf(w, i); if (p >= 0 && (best < 0 || p < best)) { best = p; len = w.length; } }); if (best < 0) break; node.appendChild(document.createTextNode(text.slice(i, best))); node.appendChild(el('mark', '', text.slice(best, best + len))); i = best + len; } node.appendChild(document.createTextNode(text.slice(i))); }
	function search() {
		var words = inp.value.toLowerCase().split(/\s+/).filter(Boolean); hits.textContent = ''; sel = 0; if (!words.length) return;
		var out = [];
		(window.INDEX || []).forEach(function (p) {
			var t = (p.t + ' ' + p.h + ' ' + p.x).toLowerCase(); if (!words.every(function (w) { return t.indexOf(w) >= 0; })) return;
			var score = 0; words.forEach(function (w) { if (p.t.toLowerCase().indexOf(w) >= 0) score += 6; if (p.h.toLowerCase().indexOf(w) >= 0) score += 4; });
			var at = p.x.toLowerCase().indexOf(words[0]), from = Math.max(0, at - 40); out.push({ s: score + 1, u: p.u, l: p.l, t: p.h ? p.t + ': ' + p.h : p.t, d: at < 0 ? p.x.slice(0, 110) : (from ? '…' : '') + p.x.slice(from, from + 120) });
		});
		var w = words.join('').replace(/_/g, '');
		(window.NATIVES || []).forEach(function (n) { var i = n[0].toLowerCase().indexOf(w); if (i < 0) return; out.push({ s: n[0].length === w.length ? 20 : i === 0 ? 3.5 : n[5] ? 2.5 : .5, u: 'natives.html#' + n[0], l: 6, t: n[0], d: n[5] || '(' + n[2].replace(/,/g, ', ') + ')' }); });
		out.sort(function (a, b) { return b.s - a.s; });
		if (!out.length) { hits.appendChild(el('p', '', T('Nothing found. Try another word or a function name.'))); return; }
		out.slice(0, 40).forEach(function (r, i) { var a = el('a', 'l' + r.l + (i ? '' : ' on')); a.setAttribute('href', r.u); carry(a); a.appendChild(el('span', 'bullet', r.l)); var d = el('span'), b = el('b'); marked(b, r.t, words); d.appendChild(b); var s = el('small'); marked(s, r.d, words); d.appendChild(s); a.appendChild(d); a.onclick = function () { dlg.close(); }; hits.appendChild(a); });
	}
	function open() { load(search); if (!dlg.open) dlg.showModal(); inp.select(); }
	$$('.find').forEach(function (b) { b.onclick = open; });
	addEventListener('keydown', function (e) { var typing = /INPUT|TEXTAREA|SELECT/.test((e.target || {}).tagName); if ((e.ctrlKey || e.metaKey) && e.code === 'KeyK' || !typing && e.key === '/') { e.preventDefault(); open(); } });
	inp.oninput = search;
	inp.onkeydown = function (e) { var a = $$('a', hits); if (!a.length) return; if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); a[sel].classList.remove('on'); sel = (sel + (e.key === 'ArrowDown' ? 1 : a.length - 1)) % a.length; a[sel].classList.add('on'); a[sel].scrollIntoView({ block: 'nearest' }); } };
	$('form', dlg).onsubmit = function (e) { e.preventDefault(); var a = $$('a', hits)[sel]; if (a) a.click(); };
	dlg.onclick = function (e) { if (e.target === dlg) dlg.close(); };
})();
