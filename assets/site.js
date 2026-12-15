const filters = document.querySelector('[data-filters]');

if (filters) {
  const projects = [...document.querySelectorAll('[data-category]')];
  const count = document.querySelector('[data-project-count]');
  filters.hidden = false;

  filters.addEventListener('click', (event) => {
    const button = event.target.closest('button[data-filter]');
    if (!button) return;

    const category = button.dataset.filter;
    for (const filter of filters.querySelectorAll('button')) {
      filter.setAttribute('aria-pressed', String(filter === button));
    }
    let visible = 0;
    for (const project of projects) {
      project.hidden = category !== 'all' && !project.dataset.category.split(' ').includes(category);
      if (!project.hidden) visible += 1;
    }
    count.textContent = `${visible} ${visible === 1 ? 'project' : 'projects'}`;
  });
}

const heroWord = document.querySelector('[data-hero-word]');
if (heroWord) {
  const hero = heroWord.closest('.hero');
  const words = ['production', 'performance', 'reliability', 'scale', 'impact'];
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let wordIndex = 0;
  let length = words[0].length;
  let phase = 'hold';
  let visible = true;
  let timer;

  function tick() {
    if (phase === 'hold') phase = 'delete';
    if (phase === 'delete') {
      length -= 1;
      if (length === 0) {
        wordIndex = (wordIndex + 1) % words.length;
        phase = 'type';
      }
    } else {
      length += 1;
      if (length === words[wordIndex].length) phase = 'hold';
    }
    heroWord.textContent = words[wordIndex].slice(0, length) + (phase === 'hold' ? '.' : '');
    heroWord.parentElement.toggleAttribute('data-holding', phase === 'hold');
    timer = setTimeout(tick, phase === 'hold' ? 2400 : length === 0 ? 250 : phase === 'delete' ? 55 : 95);
  }

  function syncAnimation() {
    clearTimeout(timer);
    const running = !reducedMotion.matches && !document.hidden && visible;
    hero.dataset.motionPaused = String(!running);
    heroWord.parentElement.toggleAttribute('data-animating', running);
    if (reducedMotion.matches) {
      wordIndex = 0;
      length = words[0].length;
      phase = 'hold';
      heroWord.textContent = 'production.';
    } else if (running) {
      timer = setTimeout(tick, phase === 'hold' ? 2400 : 95);
    }
    heroWord.parentElement.toggleAttribute('data-holding', phase === 'hold');
  }

  const observer = new IntersectionObserver(entries => {
    visible = entries[0].isIntersecting;
    syncAnimation();
  });
  observer.observe(hero);

  reducedMotion.addEventListener('change', syncAnimation);
  document.addEventListener('visibilitychange', syncAnimation);
  syncAnimation();
}
