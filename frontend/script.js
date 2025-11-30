const API = "http://127.0.0.1:8000/api/tasks/";

const showToast = msg => {
  const t = document.getElementById("toast");
  t.innerHTML = msg;
  t.style.opacity = 1;
  setTimeout(() => (t.style.opacity = 0), 2500);
};

document.getElementById("addTaskBtn").onclick = async () => {
  const task = {
    title: title.value,
    due_date: due_date.value,
    estimated_hours: estimated_hours.value,
    importance: importance.value,
    dependencies: []
  };

  await fetch(API, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(task)
  });

  showToast("Task Added Successfully 🎉");
  loadTasks();
};

async function loadTasks() {
  const res = await fetch(API);
  const data = await res.json();

  const body = document.getElementById("tasksBody");
  body.innerHTML = "";

  data.forEach(t => {
    body.innerHTML += `
      <tr>
        <td>${t.title}</td>
        <td>${t.due_date}</td>
        <td>${t.estimated_hours}</td>
        <td>${t.importance}</td>
        <td><button class="delete-btn" onclick="del(${t.id})">Delete</button></td>
      </tr>`;
  });
}

async function del(id) {
  await fetch(API + id + "/", {method: "DELETE"});
  showToast("Task Deleted 🚮");
  loadTasks();
}

document.getElementById("analyzeBtn").onclick = async () => {
  const res = await fetch(API + "suggest/");
  const { top3 } = await res.json();

  const box = document.getElementById("suggestionCards");
  box.innerHTML = "";

  const labels = [];
  const scores = [];

  top3.forEach(t => {
    box.innerHTML += `
      <div class="card" style="border-left:6px solid #007aff; text-align:left;">
        <strong>${t.title}</strong><br>
        Score: ${t.score}<br>
        <small>${t.explanation}</small>
      </div>`;

    labels.push(t.title);
    scores.push(t.score);
  });

  renderChart(labels, scores);
  showToast("Analysis Completed 📊");
};

let chartObject = null;

function renderChart(labels, data) {
  if (chartObject) chartObject.destroy();

  chartObject = new Chart(
    document.getElementById("scoreChart"),
    {
      type: "bar",
      data: {
        labels,
        datasets: [{
          label: "Priority Score",
          data,
          backgroundColor: "#007aff66",
          borderColor: "#007aff",
          borderWidth: 2,
          borderRadius: 8
        }]
      }
    }
  );
}

loadTasks();
