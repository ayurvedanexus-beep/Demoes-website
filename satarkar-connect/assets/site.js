{
  // Mobile menu
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open);
      toggle.textContent = open ? 'बंद' : 'मेनू';
    });
  }

  // Taluka explorer. Positions follow real taluka HQ latitude/longitude, simplified.
  // Facts come from ZP Satara taluka pages, Wikipedia and Incredible India (see research notes).
  const T = [
    {id:'satara', mr:'सातारा', en:'Satara', x:224, y:275, facts:[
      'अजिंक्यतारा किल्ल्याच्या पायथ्याशी वसलेले शहर. छत्रपती शाहू महाराजांची राजधानी.',
      'भारतातील पहिली सैनिक स्कूल, सैनिक स्कूल सातारा (२३ जून १९६१).',
      'जवळच युनेस्को जागतिक वारसा असलेले कास पठार आणि सज्जनगड.'], src:'Wikipedia: Satara (city); Incredible India'},
    {id:'karad', mr:'कराड', en:'Karad', x:307, y:494, facts:[
      'कृष्णा आणि कोयना नद्यांचा प्रीतिसंगम.',
      'जिल्ह्यातील सर्वात जुने ज्ञात ठिकाण, इ.स.पू. सुमारे २०० मधील शिलालेख.',
      'कर्मवीर भाऊराव पाटील यांनी काले गावी ४ ऑक्टोबर १९१९ रोजी रयत शिक्षण संस्था सुरू केली.'], src:'ZP Satara; Wikipedia'},
    {id:'wai', mr:'वाई', en:'Wai', x:173, y:124, facts:[
      'बावधनची बगाड यात्रा: ८०० वर्षांहून जुनी परंपरा, होळी पौर्णिमा ते रंगपंचमी.',
      'बगाडाचा रथ लोखंडी खिळ्यांशिवाय बनवला जातो आणि खिल्लार बैल ओढतात.'], src:'Incredible India: Bagad Yatra'},
    {id:'mahabaleshwar', mr:'महाबळेश्वर', en:'Mahabaleshwar', x:68, y:141, facts:[
      'महाबळेश्वर स्ट्रॉबेरीला २०१० मध्ये GI मानांकन; देशातील सुमारे ८५% स्ट्रॉबेरी इथे.',
      'जिल्ह्याचा पश्चिम भाग: वर्षाला ५०० सेंमीहून अधिक पाऊस.',
      'प्रतापगड किल्ला.'], src:'Wikipedia: Mahabaleshwar strawberry; Satara district'},
    {id:'jaoli', mr:'जावळी', en:'Jaoli', x:146, y:208, facts:[
      'सह्याद्रीच्या पश्चिम घाटातील डोंगराळ तालुका.'], src:'माहिती लवकरच जोडली जाईल', pending:true},
    {id:'koregaon', mr:'कोरेगाव', en:'Koregaon', x:298, y:264, facts:[
      'साताऱ्याच्या पूर्वेकडील तालुका.'], src:'माहिती लवकरच जोडली जाईल', pending:true},
    {id:'khandala', mr:'खंडाळा', en:'Khandala', x:252, y:62, facts:[
      'नायगाव: क्रांतिज्योती सावित्रीबाई फुले यांचे जन्मगाव (३ जानेवारी १८३१) आणि राष्ट्रीय स्मारक.',
      'नीरा नदीकाठचे शिरवळ आणि वीर धरण.'], src:'ZP Satara: Khandala; Wikipedia'},
    {id:'phaltan', mr:'फलटण', en:'Phaltan', x:422, y:102, facts:[
      '"फलस्थान", म्हणजे फळांचे ठिकाण, यावरून नाव.',
      'संतोषगड किल्ला आणि नाईक निंबाळकर घराण्याचा इतिहास.'], src:'ZP Satara: Phaltan'},
    {id:'man', mr:'माण', en:'Man', x:472, y:264, facts:[
      'माणदेश: जिल्ह्याचा कमी पावसाचा पूर्व भाग.',
      'म्हसवडचा रथोत्सव आणि गोंदवले.'], src:'ZP Satara: Man; Wikipedia'},
    {id:'khatav', mr:'खटाव', en:'Khatav', x:431, y:326, facts:[
      'औंध संग्रहालय (१९३८), ८,००० हून अधिक वस्तूंचा संग्रह.',
      'मायणी पक्षी अभयारण्य: फ्लेमिंगो आणि सारस.',
      'कटगुण: महात्मा जोतीराव फुले यांचे मूळ गाव.'], src:'ZP Satara: Khatav'},
    {id:'patan', mr:'पाटण', en:'Patan', x:178, y:449, facts:[
      'कोयना धरण आणि कोयना जलविद्युत प्रकल्प.',
      'कोयना वन्यजीव अभयारण्य, त्यातच वासोटा किल्ला.'], src:'ZP Satara: Patan; Wikipedia: Koynanagar'}
  ];
  const svg = document.getElementById('tk-map');
  const panel = document.getElementById('tk-panel');
  const chips = document.getElementById('tk-chips');
  if (svg && panel) {
    const ns = 'http://www.w3.org/2000/svg';
    const by = Object.fromEntries(T.map(t => [t.id, t]));
    const ring = ['mahabaleshwar','wai','khandala','phaltan','man','khatav','karad','patan','jaoli','mahabaleshwar'];
    const pairs = T.filter(t => t.id !== 'satara').map(t => ['satara', t.id]);
    for (let i = 0; i < ring.length - 1; i++) pairs.push([ring[i], ring[i + 1]]);
    pairs.push(['wai','jaoli'], ['koregaon','khatav'], ['koregaon','khandala'], ['koregaon','karad']);
    const edges = document.createElementNS(ns, 'g');
    pairs.forEach(([a, b]) => {
      const l = document.createElementNS(ns, 'line');
      l.setAttribute('class', 'edge');
      l.setAttribute('x1', by[a].x); l.setAttribute('y1', by[a].y);
      l.setAttribute('x2', by[b].x); l.setAttribute('y2', by[b].y);
      edges.appendChild(l);
    });
    svg.appendChild(edges);
    const nodes = {};
    T.forEach(t => {
      const g = document.createElementNS(ns, 'g');
      g.setAttribute('class', 'tk');
      g.setAttribute('tabindex', '0');
      g.setAttribute('role', 'button');
      g.setAttribute('aria-label', t.mr + ' तालुका');
      const c = document.createElementNS(ns, 'circle');
      c.setAttribute('cx', t.x); c.setAttribute('cy', t.y);
      c.setAttribute('r', t.id === 'satara' ? 12 : 9);
      const tx = document.createElementNS(ns, 'text');
      const right = t.x > 400, below = ['karad','patan','mahabaleshwar','satara'].includes(t.id);
      tx.setAttribute('x', below ? t.x : (right ? t.x - 16 : t.x + 16));
      tx.setAttribute('y', below ? t.y + 32 : t.y - 14);
      tx.setAttribute('text-anchor', below ? 'middle' : (right ? 'end' : 'start'));
      tx.textContent = t.mr;
      g.append(c, tx);
      g.addEventListener('click', () => show(t.id));
      g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(t.id); } });
      svg.appendChild(g);
      nodes[t.id] = g;
    });
    const btns = {};
    if (chips) T.forEach(t => {
      const b = document.createElement('button');
      b.type = 'button'; b.textContent = t.mr;
      b.addEventListener('click', () => show(t.id));
      chips.appendChild(b); btns[t.id] = b;
    });
    function show(id) {
      const t = by[id];
      Object.entries(nodes).forEach(([k, g]) => g.classList.toggle('on', k === id));
      Object.entries(btns).forEach(([k, b]) => b.setAttribute('aria-pressed', k === id));
      const h = panel.querySelector('h3'), en = panel.querySelector('.en'), ul = panel.querySelector('ul'), src = panel.querySelector('.src');
      h.textContent = t.mr; en.textContent = t.en + ' taluka';
      ul.replaceChildren(...t.facts.map(f => { const li = document.createElement('li'); li.textContent = f; return li; }));
      src.textContent = (t.pending ? '' : 'स्रोत: ') + t.src;
    }
    show('satara');
  }

  // Prototype forms: in WordPress these become WPForms forms.
  document.querySelectorAll('form.form').forEach(f => {
    f.addEventListener('submit', e => {
      e.preventDefault();
      if (!f.reportValidity()) return;
      f.classList.add('sent');
      f.querySelector('.done')?.focus();
    });
  });

  // Join page: preselect the audience path from the link (#outside, #local, #help)
  const pick = document.querySelector('input[name=path][value="' + location.hash.slice(1) + '"]');
  if (pick) pick.checked = true;
}

// Explore Satara: filter places by theme.
{
  const chips = document.querySelectorAll('.ex-chip');
  const items = document.querySelectorAll('#explore [data-themes]');
  const empty = document.querySelector('.ex-empty');
  chips.forEach(chip => chip.addEventListener('click', () => {
    const t = chip.dataset.theme;
    chips.forEach(c => c.setAttribute('aria-pressed', c === chip));
    let shown = 0;
    items.forEach(it => { const on = t === 'all' || it.dataset.themes.split(' ').includes(t); it.hidden = !on; if (on) { shown++; it.classList.add('in'); } });
    if (empty) empty.hidden = shown > 0;
  }));
}

// Motion: scroll reveals, count-up numbers, header shadow. Skipped when the visitor prefers reduced motion.
{
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const header = document.querySelector('.site-header');
  if (header) {
    const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 8);
    onScroll(); window.addEventListener('scroll', onScroll, {passive: true});
  }
  if (!reduce && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('anim');
    const groups = ['.ex-grid', '.dp-grid', '.dp-sectors', '.dp-chips', '.paths', '.values', '.pride', '.initiatives', '.numbers', '.steps', '.team', '.timeline', '.rule-list', '.tk-chips'];
    const singles = ['.ex-feature', '.dp-feature', '.dp-car', '.dp-aside > *', '.ex-chips', '.section .head', '.pledge blockquote', '.pledge .en', '.explorer .map', '.tk-panel', '.callout', '.charter > *', '.split > *', '.cta .wrap > *', '.form', '.prose > *', '.rules-full > *'];
    const els = [];
    groups.forEach(g => document.querySelectorAll(g).forEach(box => [...box.children].forEach((c, i) => { c.style.setProperty('--i', Math.min(i, 6)); els.push(c); })));
    singles.forEach(sel => document.querySelectorAll(sel).forEach(e => { if (!els.includes(e)) els.push(e); }));
    els.forEach(e => e.classList.add('rv'));
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (!en.isIntersecting) return;
      en.target.classList.add('in'); io.unobserve(en.target);
    }), {rootMargin: '0px 0px -8% 0px', threshold: 0.12});
    els.forEach(e => io.observe(e));

    // Count up the district numbers (Devanagari digits), keeping any suffix such as "लाख+".
    const D = '०१२३४५६७८९', toDev = n => String(n).replace(/\d/g, d => D[d]);
    const fmt = (n, comma) => comma ? toDev(n.toLocaleString('en-IN')) : toDev(n);
    document.querySelectorAll('.num strong').forEach(el => {
      const txt = el.textContent, m = txt.match(/^([०-९,]+)(.*)$/);
      if (!m) return;
      const target = parseInt(m[1].replace(/,/g, '').replace(/[०-९]/g, d => D.indexOf(d)), 10), comma = m[1].includes(',');
      const cio = new IntersectionObserver(([en]) => {
        if (!en.isIntersecting) return; cio.disconnect();
        const t0 = performance.now(), dur = 1400;
        const step = now => { const p = Math.min((now - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3);
          el.textContent = fmt(Math.round(target * e), comma) + m[2]; if (p < 1) requestAnimationFrame(step); else el.textContent = txt; };
        requestAnimationFrame(step);
      }, {threshold: 0.6});
      cio.observe(el);
    });
  }
}

// Photo carousels on taluka posts: arrows, dots, keyboard; native swipe via scroll-snap.
document.querySelectorAll('[data-car]').forEach(car => {
  const track = car.querySelector('.dp-track');
  const slides = [...track.children];
  const prev = car.querySelector('.dp-prev'), next = car.querySelector('.dp-next');
  const dots = car.querySelector('.dp-dots');
  if (slides.length < 2) { prev.hidden = next.hidden = true; return; }
  slides.forEach(() => dots.appendChild(document.createElement('span')));
  let cur = 0;
  const go = i => { i = Math.max(0, Math.min(slides.length - 1, i)); track.scrollTo({ left: slides[i].offsetLeft, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); };
  const update = () => {
    cur = Math.round(track.scrollLeft / track.clientWidth);
    [...dots.children].forEach((d, i) => d.classList.toggle('on', i === cur));
    prev.disabled = cur === 0; next.disabled = cur === slides.length - 1;
    slides.forEach((s, i) => s.setAttribute('aria-hidden', i === cur ? 'false' : 'true'));
  };
  prev.addEventListener('click', () => go(cur - 1));
  next.addEventListener('click', () => go(cur + 1));
  track.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); } });
  let t; track.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(update, 60); }, { passive: true });
  addEventListener('resize', update);
  update();
});
