document.addEventListener('DOMContentLoaded', function(){
# const filters = document.querySelectorAll('.filter');
# const list = document.getElementById('resources-list');
# const countEl = document.getElementById('resources-count');
#
# function loadResources(type){
# let url = '/api/resources';
# if(type && type !== 'all') url += '?type=' + encodeURIComponent(type);
# countEl.textContent = 'Loading...';
# fetch(url).then(r => r.json()).then(data => {
# countEl.textContent = data.count + ' resources found.';
# list.innerHTML = '';
# data.resources.forEach(r => {
# const card = document.createElement('div');
# card.className = 'resource-card';
# card.innerHTML = `<h3>${r.title}</h3><p>${r.content}</p><p><small>${r.date}${r.due ? ' • Due: '+r.due : ''}</small></p>`;
# list.appendChild(card);
# });
# }).catch(err => {
# countEl.textContent = 'Failed to load resources.';
# list.innerHTML = '';
# })
# }
#
# filters.forEach(btn => {
# btn.addEventListener('click', function(){
# filters.forEach(b=>b.classList.remove('active'));
# this.classList.add('active');
# loadResources(this.dataset.type);
# })
# })
#
# // initial load
# loadResources('all');
#});