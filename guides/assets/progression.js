// Progressive enhancement: the original guide remains readable without JavaScript.
const article = document.querySelector('.guide-article');
const sections = [...article.querySelectorAll(':scope > section')];
const sidebarLinks = [...document.querySelectorAll('.guide-sidebar a[href^="#"]')];

for (const section of sections) {
  const lists = [...section.querySelectorAll('.progression-route')];
  if (!lists.length) continue;

  const steps = lists.flatMap(list => [...list.children].map((item, index) => {
    let heading = list.previousElementSibling;
    while (heading && !/^H[234]$/.test(heading.tagName)) heading = heading.previousElementSibling;
    return { item, group: heading?.textContent.trim() || section.querySelector('h2').textContent.trim(), number: (Number(list.getAttribute('start')) || 1) + index };
  }));
  const details = document.createElement('details');
  details.className = 'progression-full';
  const summary = document.createElement('summary');
  summary.textContent = 'Full route and context';
  details.append(summary);
  const title = section.querySelector(':scope > h2');
  while (title.nextSibling) details.append(title.nextSibling);
  section.append(details);

  const viewer = document.createElement('div');
  viewer.className = 'progression-viewer';
  const label = document.createElement('label');
  label.textContent = 'Choose a step';
  const select = document.createElement('select');
  label.append(select);
  let group;
  let lastGroup;
  steps.forEach((step, index) => {
    if (step.group !== lastGroup) {
      group = document.createElement('optgroup');
      group.label = step.group;
      select.append(group);
      lastGroup = step.group;
    }
    const option = document.createElement('option');
    option.value = index;
    option.textContent = `${step.number}. ${step.item.querySelector('h3, h4, h5').textContent.trim()}`;
    group.append(option);
  });
  const content = document.createElement('div');
  content.className = 'progression-step';
  content.setAttribute('aria-live', 'polite');
  const controls = document.createElement('div');
  controls.className = 'progression-controls';
  const previous = document.createElement('button');
  previous.type = 'button';
  previous.textContent = 'Previous step';
  const count = document.createElement('span');
  const next = document.createElement('button');
  next.type = 'button';
  next.textContent = 'Next step';
  controls.append(previous, count, next);
  viewer.append(label, content, controls);
  details.before(viewer);
  function showStep(index) {
    select.value = index;
    const step = steps[index];
    const clone = step.item.cloneNode(true);
    clone.querySelectorAll('[id]').forEach(node => node.removeAttribute('id'));
    content.replaceChildren(...clone.childNodes);
    count.textContent = `${index + 1} / ${steps.length}`;
    previous.disabled = index === 0;
    next.disabled = index === steps.length - 1;
  }
  select.addEventListener('change', () => showStep(Number(select.value)));
  previous.addEventListener('click', () => showStep(Number(select.value) - 1));
  next.addEventListener('click', () => showStep(Number(select.value) + 1));
  showStep(0);
}

function showSection() {
  let target = null;
  try { target = document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch { /* Ignore malformed fragments. */ }
  const selected = target?.closest('.guide-article > section') || sections[0];
  sections.forEach(section => { section.hidden = section !== selected; });
  sidebarLinks.forEach(link => {
    if (link.hash === `#${selected.id}`) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  });
  if (target && target !== selected) {
    let parent = target.parentElement;
    while (parent && parent !== selected) {
      if (parent.tagName === 'DETAILS') parent.open = true;
      parent = parent.parentElement;
    }
    requestAnimationFrame(() => target.scrollIntoView());
  }
}
document.body.classList.add('progression-enhanced');
window.addEventListener('hashchange', showSection);
showSection();

// Reveal every section for printing and restore the selected section afterwards.
let printDetails = [];
window.addEventListener('beforeprint', () => {
  sections.forEach(section => { section.hidden = false; });
  printDetails = [...article.querySelectorAll('details')].map(details => [details, details.open]);
  printDetails.forEach(([details]) => { details.open = true; });
});
window.addEventListener('afterprint', () => {
  printDetails.forEach(([details, wasOpen]) => { details.open = wasOpen; });
  showSection();
});
