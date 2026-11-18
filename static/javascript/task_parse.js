/*Organizes the JSON and pushes it towards the HTML*/
function renderTasks(task) {
    task.forEach((row, i) => {
        /*Secretly storing the IDs*/
        const task_id = document.getElementById(`task_id${i + 1}`)

        if (task_id) task_id.textContent = row.id
        const name = document.getElementById(`task${i + 1}-name`) /*Added a +1, because the loop starts at zero*/
        if (name) name.textContent = row.name;

        /*This logic here is used to change the input received based on their value, making it easier for the user to complete their tasks easily*/
        if (row.type == 'goal'){
           if(row.completion == 1){
                document.getElementById(`task${i + 1}-input`).type ="checkbox"; /*Used for small values*/
           }
           else if(row.completion <= 8){
                var button = document.getElementById(`task${i + 1}-input`); /*Used for moderate values*/
                button.setAttribute("type","button")
                button.setAttribute("value", "press me")
           }
           else {
                /*Used to build the slider dynamically*/
                const completion_amt = row.completion
                var slider = document.getElementById(`dragbar${i + 1}-input`);
                slider.setAttribute("type", "range");
                slider.setAttribute("min", 0);
                slider.setAttribute("max", completion_amt);
                slider.setAttribute("value", 0)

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
                document.getElementById(`task${i + 1}-input`).type = 'checkbox'; /*Used for small values*/
           }
            else if(row.completion <= 8){
                var button = document.getElementById(`task${i + 1}-input`); /*Used for moderate values*/
                button.setAttribute("type","button")
                button.setAttribute("value", "press me")
           }
           else {  
                /*Used to build the slider dynamically*/
                const completion_amt = row.completion
                var slider = document.getElementById(`dragbar${i + 1}-input`);
                slider.setAttribute("type", "range");
                slider.setAttribute("min", 0);
                slider.setAttribute("max", completion_amt);
                slider.setAttribute("value", 0)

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
    });
}

/*Initializing variables that change dynamically*/
var buttonclicked = 0.00

/*This function is used to grab the updated data when the user does something in the task list*/
async function sendUpdate(task_input, identify_task) {
    var type = document.getElementById(task_input).type; /*Grabs the button type*/
    var task_id = document.getElementById(identify_task).textContent /*Grabs the task id*/
    var base_id = document.getElementById(identify_task).id /*Grabs the base id from the html*/

    const task_update = "/api/tasks/process";

    if (type == "checkbox"){
        var isclicked = clickedbox(task_input)
        /*This is used to send data back*/
        fetch(task_update, {
            method: "POST",
            headers: { "Content-Type": "application/json"},
            body: JSON.stringify({id: task_id, completion_progress: isclicked}),
        }).then(response => {
            if (response.redirected) {
                window.location = response.url
            }
        })
    }
    else if (type == "button"){
        /*This is used to send data back*/
        buttonclicked = clickedbutton(buttonclicked)
        fetch(task_update, {
            method: "POST",
            headers: { "Content-Type": "application/json"},
            body: JSON.stringify({id: task_id, completion_progress: buttonclicked}),
        }).then(response => {
            if (response.redirected) {
                window.location = response.url
            }
        })
        
    }
    else if (type == "range"){
        /*This is used to send data back*/
        text_rip = base_id.split("d");
        i = text_rip[1]
        dragbar = document.getElementById(`dragbar${i}-input`).value;
        fetch(task_update, {
            method: "POST",
            headers: { "Content-Type": "application/json"},
            body: JSON.stringify({id: task_id, completion_progress: dragbar}),
        }).then(response => {
            if (response.redirected) {
                window.location = response.url
            }
        })
        
    }
    else{
        console.log("Unknown input")
    }

}

/*Function used to verify if checkbox was clicked or not*/
function clickedbox(elementId) {
    var number = 0.00
    if(document.getElementById(elementId).checked){
        number = 1.00
        return number;
    } else {
        return number;
    }
}

/*Function used to verify how many times a button has been clicked*/
function clickedbutton(clicked) {
    clicked = clicked + 1
    return clicked
}

/*Function used to verify what the range in the drag-bar has been set to*/
function bardragged(dragged) {
    
    return dragged
}


/*Updates the data dynamically*/
async function refresh() {
    const tasks =  await fetch("/api/tasks");
    const data = await tasks.json();
    renderTasks((data))
}

refresh();