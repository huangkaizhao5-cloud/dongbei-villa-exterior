const config = JSON.parse(document.getElementById('gallery-data').textContent);
const { items, imageBase, imageExtension, zones: floorZones } = config;
const by = id => document.getElementById(id);
const rail = by('rail'), scene = by('scene'), zones = by('zones'), zoom = by('zoom');
let now = 0;
const imageURL = id => imageBase + id + imageExtension;
function choose(index) {
  location.hash = items[(index + items.length) % items.length][0];
}
items.forEach(([id, title], index) => {
  const button = document.createElement('button');
  const thumbnail = document.createElement('img');
  thumbnail.alt = '';
  thumbnail.src = imageURL(id);
  thumbnail.loading = 'lazy';
  button.append(thumbnail, document.createTextNode(title));
  button.onclick = () => choose(index);
  rail.appendChild(button);
});
for (const [index, x, y, width, height] of floorZones) {
  const button = document.createElement('button');
  Object.assign(button.style, { left: x + '%', top: y + '%', width: width + '%', height: height + '%' });
  button.title = items[index][1];
  button.setAttribute('aria-label', button.title);
  button.onclick = () => choose(index);
  zones.appendChild(button);
}
function align() {
  zones.style.width = scene.clientWidth + 'px';
  zones.style.height = scene.clientHeight + 'px';
}
new ResizeObserver(align).observe(scene);
scene.onload = align;
function show() {
  now = Math.max(0, items.findIndex(item => item[0] === location.hash.slice(1)));
  const [id, title, intro, note] = items[now];
  by('number').textContent = config.code + '   /   ' + String(now + 1).padStart(2, '0') + ' — ' + items.length;
  by('head').textContent = title;
  by('intro').textContent = intro;
  by('note').textContent = note;
  scene.alt = title;
  scene.src = imageURL(id);
  by('original').href = scene.src;
  const enlarged = zoom.querySelector('img');
  enlarged.src = scene.src;
  enlarged.alt = title;
  zones.hidden = !floorZones.length || id !== 'Plan';
  [...rail.children].forEach((button, index) => button.setAttribute('aria-current', String(index === now)));
  const active = rail.children[now];
  rail.scrollLeft = active.offsetLeft - rail.offsetLeft - rail.clientWidth / 2 + active.clientWidth / 2;
}
window.addEventListener('hashchange', show);
by('prev').onclick = () => choose(now - 1);
by('next').onclick = () => choose(now + 1);
scene.onclick = () => zoom.showModal();
zoom.onclick = () => zoom.close();
window.addEventListener('keydown', event => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.target.closest('input, textarea, select, [contenteditable="true"]')) return;
  if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
    event.preventDefault();
    choose(now + (event.key === 'ArrowLeft' ? -1 : 1));
  }
});
show();
