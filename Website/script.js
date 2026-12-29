const topics = [
  "Python fundamentals", "Control flow", "Data structures", "Functions",
  "Object-oriented programming", "Exception handling", "File handling",
  "Advanced concepts", "Practical exercises"
];
const list = document.getElementById("topics");
const progress = document.getElementById("progress");

let done = [];
try { done = JSON.parse(localStorage.getItem("done")) || []; } catch (e) {}

function showProgress() {
  progress.textContent = `${done.length} of ${topics.length} topics completed`;
}

topics.forEach(topic => {
  const item = document.createElement("li");
  item.innerHTML = `<label><input type="checkbox"><span>${topic}</span></label>`;
  const box = item.querySelector("input");
  box.checked = done.includes(topic);
  box.addEventListener("change", () => {
    done = box.checked ? [...done, topic] : done.filter(t => t !== topic);
    try { localStorage.setItem("done", JSON.stringify(done)); } catch (e) {}
    showProgress();
  });
  list.appendChild(item);
});

document.getElementById("search").addEventListener("input", event => {
  const query = event.target.value.toLowerCase();
  [...list.children].forEach(item => {
    item.hidden = !item.textContent.toLowerCase().includes(query);
  });
});

showProgress();