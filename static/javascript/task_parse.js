/*Organizes the JSON and pushes it towards the HTML*/
function renderTasks(task) {

    task.forEach((row, i) => {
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

/*Updates the data dynamically*/
async function refresh() {
    const tasks =  await fetch("/api/tasks");
    const data = await tasks.json();
    renderTasks((data))
}

refresh();