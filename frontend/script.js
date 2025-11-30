// frontend/script.js

const API_ENDPOINT = '/api/tasks/score/';
const taskListDiv = document.getElementById('task-list');

async function fetchTaskScores() {
    try {
        // NOTE: In a real environment, you might need to handle CORS and use a full URL
        const response = await fetch(API_ENDPOINT);
        const tasks = await response.json();

        taskListDiv.innerHTML = ''; // Clear loading message

        if (tasks.length === 0) {
            taskListDiv.innerHTML = '<p>No tasks found. Add some data via the Django Admin!</p>';
            return;
        }

        tasks.forEach(task => {
            const taskElement = document.createElement('div');
            taskElement.className = 'task-item';
            taskElement.innerHTML = `
                <h2>${task.title}</h2>
                <p>Priority: ${task.priority} | Est. Time: ${task.estimated_time}h</p>
                <p>Calculated Score: <span class="score">${task.score}</span></p>
            `;
            taskListDiv.appendChild(taskElement);
        });

    } catch (error) {
        console.error('Error fetching task scores:', error);
        taskListDiv.innerHTML = '<p style="color: red;">Error loading data from the API.</p>';
    }
}

fetchTaskScores();