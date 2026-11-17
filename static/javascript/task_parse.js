/*Organizes the JSON and pushes it towards the HTML*/
function renderTasks(task) {   

    let len = task.length; /*Grab the length of the task list*/

    task.forEach((row, i) => {
        const name = document.getElementById(`task${i + 1}-name`) /*Added a +1, because the loop starts at zero*/
        if (name) name.textContent = row.name;
    });

}

/*Updates the data dynamically*/
async function refresh() {
    const tasks =  await fetch("/api/tasks");
    const data = await tasks.json();
    renderTasks((data))
}

refresh();