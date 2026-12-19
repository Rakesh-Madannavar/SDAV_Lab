const content=document.getElementById('content');
const buttons=[...document.querySelectorAll('.nav button')];

function setActive(page){buttons.forEach(button=>button.classList.toggle('active',button.dataset.page===page))}

function renderHome(){
content.innerHTML=`<section class="hero"><div class="eyebrow">AIML Laboratory</div><h1>Discrete Probability Distributions</h1><p>A simple learning application for exploring important discrete probability distributions. Select a module above to begin.</p></section><section class="grid"><article class="card module" data-go="binomial"><span class="badge">Available</span><h2>Binomial Distribution</h2><p>Calculate the probability of exactly <em>x</em> successes in a fixed number of independent trials.</p></article><article class="card module" data-go="poisson"><span class="badge">Available</span><h2>Poisson Distribution</h2><p>Calculate probabilities for the number of occurrences of an event in a fixed interval.</p></article><article class="card module" data-go="geometric"><span class="badge">Available</span><h2>Geometric Distribution</h2><p>Calculate the probability that the first success occurs on a particular trial.</p></article></section>`;
document.querySelectorAll('[data-go]').forEach(card=>card.onclick=()=>route(card.dataset.go));
}

function route(page){
setActive(page);
if(page==='home')renderHome();
if(page==='binomial')renderBinomial();
if(page==='poisson')renderPoisson();
if(page==='geometric')renderGeometric();
}

buttons.forEach(button=>button.onclick=()=>route(button.dataset.page));
renderHome();
