const menu = document.querySelector('.menu-button');
const nav = document.getElementById('primary');
const group = nav.querySelector('.nav-group');

function closeMenu() {
  menu.setAttribute('aria-expanded', 'false');
  group.open = false;
}

menu.addEventListener('click', () => {
  if (menu.getAttribute('aria-expanded') === 'true') closeMenu();
  else menu.setAttribute('aria-expanded', 'true');
});

document.addEventListener('click', event => {
  if (!event.target.closest('.masthead')) closeMenu();
  else if (!group.contains(event.target)) group.open = false;
});
document.addEventListener('focusin', event => {
  if (!event.target.closest('.masthead')) closeMenu();
  else if (!group.contains(event.target)) group.open = false;
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  if (group.open) {
    group.open = false;
    group.querySelector('summary').focus();
  } else if (menu.getAttribute('aria-expanded') === 'true') {
    closeMenu();
    menu.focus();
  }
});

// Search every record, including authors and entries in collapsed groups.
function enableFilters(catalogue) {
  const input = catalogue.querySelector('input');
  const select = catalogue.querySelector('select');
  const reset = catalogue.querySelector('button');
  const status = catalogue.querySelector('[role="status"]');
  const normalize = value => value.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  const groups = Array.from(catalogue.querySelectorAll('[data-group]'), section => ({
    section,
    count: section.querySelector('[data-count]'),
    link: section.id ? catalogue.querySelector('[href="#' + section.id + '"]') : null,
    rows: Array.from(section.querySelectorAll('[data-type]'), row => ({
      row,
      text: normalize([row.textContent, row.dataset.venue, row.querySelector('time')?.dateTime].join(' '))
    }))
  }));
  let filtering = false;

  function update() {
    const terms = normalize(input.value).trim().split(/\s+/).filter(Boolean);
    const active = Boolean(terms.length || select.value);
    let total = 0;
    for (const group of groups) {
      let matches = 0;
      for (const {row, text} of group.rows) {
        row.hidden = (select.value && row.dataset.type !== select.value) ||
          !terms.every(term => text.includes(term));
        if (!row.hidden) matches++;
      }
      group.section.hidden = !matches;
      if (group.link) group.link.hidden = !matches;
      if (group.section.tagName === 'DETAILS') {
        if (!filtering) group.wasOpen = group.section.open;
        group.section.open = active ? matches > 0 : group.wasOpen;
      }
      group.count.textContent = matches;
      total += matches;
    }
    filtering = active;
    reset.hidden = !active;
    status.textContent = active ? (total ? total + (total === 1 ? ' result' : ' results') : 'No results found') : '';
    const topics = catalogue.querySelector('.topics nav');
    if (topics) topics.hidden = total === 0;
  }
  input.addEventListener('input', update);
  select.addEventListener('change', update);
  reset.addEventListener('click', () => {
    input.value = select.value = '';
    update();
    input.focus();
  });
  window.addEventListener('pageshow', update);
}
document.querySelectorAll('[data-catalogue]').forEach(enableFilters);

const historyPanel = document.getElementById('citation-history');
if (historyPanel) {
  const showHistory = () => { historyPanel.open = true; };
  document.querySelector('a[href="#citation-history"]').addEventListener('click', showHistory);
  if (location.hash === '#citation-history') showHistory();
}
