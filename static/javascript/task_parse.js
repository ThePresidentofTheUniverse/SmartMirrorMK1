const taskTypes = {};// slot number -> "goal" or "limit"
/*Organizes the JSON and pushes it towards the HTML*/
function renderTasks(task) {
    
    task.forEach((row, i) => {
        taskTypes[i + 1] = row.type;
        /*Secretly storing the IDs*/
        const task_id = document.getElementById(`task_id${i + 1}`)
        if (task_id) task_id.textContent = row.id
        /*Secretly storing the amount to completion.*/
        const completion = document.getElementById(`completion_id${i + 1}`)
        if (completion) completion.textContent = row.completion

        const progress = row.progress ?? 0;
        

        const name = document.getElementById(`task${i + 1}-name`) /*Added a +1, because the loop starts at zero*/
        if (name) name.textContent = row.name;

        /*This logic here is used to change the input received based on their value, making it easier for the user to complete their tasks easily*/
        if (row.type == 'goal'){
           if(row.completion == 1){
                document.getElementById(`task${i + 1}-input`).checked = progress >= row.completion; /*Used for small values*/
           }
           else if(row.completion <= 8){
                var button = document.getElementById(`task${i + 1}-input`); /*Used for moderate values*/
                button.setAttribute("type","button")
                button.setAttribute("value", `${progress} / ${row.completion}`)
           }
           else {
                const completion_amt = row.completion
                /*Used to build the slider dynamically*/
                var slider = document.getElementById(`dragbar${i + 1}-input`);
                slider.setAttribute("type", "range");
                slider.setAttribute("min", 0);
                slider.setAttribute("max", completion_amt);
                slider.setAttribute("value", progress)

                /*This un-hides the value using JQuery*/
                $(`#drag-bar-value${i + 1}`).show();
                $(`#task${i + 1}-input`).hide();

                /*This builds and sets up the value*/
                var numeric_output = document.getElementById(`task${i+1}-value`);
                numeric_output.innerHTML = slider.value;
                /*Update the slider value on input*/
                slider.oninput = function () {
                    numeric_output.innerHTML = this.value;
                }       
            }
        }
        else if (row.type == 'limit'){
            if(row.completion == 1){
                document.getElementById(`task${i + 1}-input`).checked = progress >= row.completion; /*Used for small values*/
           }
            else if(row.completion <= 8){
                var button = document.getElementById(`task${i + 1}-input`); /*Used for moderate values*/
                button.setAttribute("type","button")
                button.setAttribute("value", `${progress} / ${row.completion}`)
           }
           else {  
                const completion_amt = row.completion
                /*Used to build the slider dynamically*/
                var slider = document.getElementById(`dragbar${i + 1}-input`);
                slider.setAttribute("type", "range");
                slider.setAttribute("min", 0);
                slider.setAttribute("max", completion_amt);
                slider.setAttribute("value", progress)

                /*This un-hides the value using JQuery*/
                $(`#drag-bar-value${i + 1}`).show();
                $(`#task${i + 1}-input`).hide();

                /*This builds and sets up the value*/
                var numeric_output = document.getElementById(`task${i+1}-value`);
                numeric_output.innerHTML = slider.value;
                /*Update the slider value on input*/
                slider.oninput = function () {
                    numeric_output.innerHTML = this.value;
                }
           }
        }
        else{
            console.log("Unkown type detected.")
        }

        updatedata(progress, `task_id${i + 1}`, row.completion)
    
    });
}

/*This function is used to grab the updated data when the user does something in the task list*/
async function postUpdate(body, base_id, completion) {
    try {
        const res = await fetch("/data/tasks/process", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body),
        });
        if (!res.ok) {
            console.error("Update failed with status", res.status);
            return;
        }
        const data = await res.json();
        updatedata(data.progress, base_id, completion);
    } catch (err) {
        console.error("Update request failed:", err);
    }
}

async function sendUpdate(task_input, identify_task, completion_id) {
    const input = document.getElementById(task_input);
    const task_id = document.getElementById(identify_task).textContent.trim();
    const completion = document.getElementById(completion_id).textContent;
    const n = identify_task.replace("task_id", "");

    if (input.type === "checkbox") {
        postUpdate({ id: task_id, completion_progress: input.checked ? 1 : 0 }, identify_task, completion);
    } else if (input.type === "button") {
        postUpdate({ id: task_id }, identify_task, completion);       // the server adds one
    } else if (input.type === "range") {
        const dragbar = document.getElementById(`dragbar${n}-input`).value;
        postUpdate({ id: task_id, completion_progress: Number(dragbar) }, identify_task, completion);
    } else {
        console.log("Unknown input");
    }
}


/*Function used to return the updated data*/
function updatedata(progress, item_id, completion) {
    const n = item_id.replace("task_id", "");
    progress = Number(progress);
    completion = Number(completion);

    const input  = document.getElementById(`task${n}-input`);
    const slider = document.getElementById(`dragbar${n}-input`);
    const output = document.getElementById(`task${n}-value`);
    const line   = document.getElementById(`line${n}`);
    const done   = progress >= completion;

    // Show the progress in whichever control this task uses
    if (input && input.type === "button")   input.value = `${progress} / ${completion}`;
    if (input && input.type === "checkbox") input.checked = done;
    if (slider && slider.type === "range") {
        slider.value = progress;
        if (output) output.innerHTML = progress;
    }

    // Cross off and lock finished goals (limits only display their numbers)
    if (taskTypes[n] === "goal") {
        if (line) {
            line.style.color = done ? "gray" : "#8BBB92";
            line.style.textDecoration = done ? "line-through" : "none";
        }
    }
}

/*Updates the data dynamically*/
async function refresh() {
    const tasks =  await fetch("/data/tasks");
    const data = await tasks.json();
    renderTasks((data))
}

refresh();