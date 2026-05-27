async function fetchTasks() {
    const response = await fetch("/get_tasks");
    const tasks = await response.json();

    const taskList = document.getElementById("taskList");
    taskList.innerHTML = "";

    tasks.forEach((task, index) => {
        const li = document.createElement("li");

        li.innerHTML = `
            ${task}
            <button class="delete-btn" onclick="deleteTask(${index})">
                Delete
            </button>
        `;

        taskList.appendChild(li);
    });
}

async function addTask() {
    const input = document.getElementById("taskInput");
    const task = input.value;

    if (task.trim() === "") return;

    await fetch("/add_task", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ task })
    });

    input.value = "";

    fetchTasks();
}

async function deleteTask(index) {
    await fetch(`/delete_task/${index}`, {
        method: "DELETE"
    });

    fetchTasks();
}

fetchTasks();