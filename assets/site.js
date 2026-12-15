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
