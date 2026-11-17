/*Give each of the un-named columns a name*/
const TASK_COLUMNS = ["name", "completion", "type", "category"]

/*Used to bind the names to their rows*/
function nameColumns(rawColumns) {
    return rawColumns.map(column => 
        Object.fromEntries(TASK_COLUMNS.map((name, i) => [name, column[i]]))
    );
}




/*Organizes the JSON and pushes it towards the HTML*/
function renderTasks(task) {   

    console.log((task["name"]));
};

async function refresh() {
    const tasks = await fetch("/api/tasks");
    const data = await tasks.json();
    renderTasks((nameColumns(data)))
}

refresh();