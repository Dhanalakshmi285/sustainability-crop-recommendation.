
// Frontend: sends input to backend /api/recommend and renders results + Chart.js
async function recommend(){
  const inputs = {
    soil: document.getElementById('soil').value,
    rainfall: Number(document.getElementById('rainfall').value),
    temperature: Number(document.getElementById('temperature').value),
    water: Number(document.getElementById('water').value),
    season: document.getElementById('season').value,
    top_n: 6
  };
  try{
    const resp = await fetch('/api/recommend', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(inputs)
    });
    const data = await resp.json();
    renderRecommendations(data.results);
    renderChart(data.all);
  }catch(err){
    console.error(err);
    alert('Failed to contact backend. Make sure the Flask server is running (python app.py).');
  }
}

function renderRecommendations(list){
  const cont = document.getElementById('recommendations');
  const expl = document.getElementById('explanations');
  cont.innerHTML = '';
  expl.innerHTML = '';
  list.forEach(item => {
    const el = document.createElement('div');
    el.className = 'recommend-item';
    el.innerHTML = `<div><strong>${item.name}</strong><div class="small">Score: ${item.score}</div></div><div class="small">${item.season.join(', ')}</div>`;
    cont.appendChild(el);

    const li = document.createElement('li');
    li.textContent = item.name + ': ' + item.explanation.join('; ');
    expl.appendChild(li);
  });
}

let chartInstance = null;
function renderChart(all){
  const ctx = document.getElementById('scoreChart').getContext('2d');
  const labels = all.map(a => a.name);
  const data = all.map(a => a.score);
  if(chartInstance) chartInstance.destroy();
  chartInstance = new Chart(ctx, {
    type: 'bar',
    data: { labels, datasets: [{ label: 'Sustainability score', data }]},
    options: {
      scales: { y: { beginAtZero: true, max: 120 } },
      plugins: { legend: { display: false } }
    }
  });
}

document.getElementById('recommendBtn').addEventListener('click', recommend);
// initial call
recommend();
