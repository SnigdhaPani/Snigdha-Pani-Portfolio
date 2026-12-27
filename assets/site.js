const nav=document.querySelector('.nav'),burger=document.querySelector('.burger');
burger.onclick=()=>burger.setAttribute('aria-expanded',nav.classList.toggle('open'));
nav.querySelectorAll('li a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');burger.setAttribute('aria-expanded',false)}));
const btns=[...document.querySelectorAll('.filters button')];
function filter(k){btns.forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===k));document.querySelectorAll('.card').forEach(c=>c.hidden=k!=='all'&&!c.dataset.k.split(' ').includes(k))}
btns.forEach(b=>b.onclick=()=>filter(b.dataset.f));
document.querySelectorAll('[data-go]').forEach(a=>a.addEventListener('click',()=>filter(a.dataset.go)));
