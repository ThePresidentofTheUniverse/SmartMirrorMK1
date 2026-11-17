/*Organizes the JSON and pushes it towards the HTML*/
function renderTasks(task) {   

    let len = task.length; /*Grab the length of the task list*/

    /*Initialize each task section*/
    dailies =  []
    weekdays = []
    randoms = []
   
    /*Store the tasks by their respective sections*/
    for (let i = 0; i < len; i++){
        const split_id = task[i]['id'].split("_");

        if (split_id[0] == "daily"){
            dailies.push({
                id: task[i]["id"],
                name: task[i]["name"],
                completion: task[i]["completion"],
                type: task[i]["type"]
            })
        }
        else if (split_id[0] == "random"){
            randoms.push({
                id: task[i]["id"],
                name: task[i]["name"],
                completion: task[i]["completion"],
                type: task[i]["type"]
            })
        }
        else
            weekdays.push({
                id: task[i]["id"],
                name: task[i]["name"],
                completion: task[i]["completion"],
                type: task[i]["type"]
            })
        
    }
    console.log(dailies)
    console.log(weekdays)
    console.log(randoms)
    /*TODO: attempting to dynamically pass data from Javascript to flask, relevant link on how Javascript and flask work together: https://flask.palletsprojects.com/en/stable/patterns/javascript/*/
    /*NOTE: Data needs to be save some way as well, so the program knows what was checked off and what wasn't. Might just do a TXT file that is cleared by the end of the day.*/
    
}

async function refresh() {
    const tasks =  await fetch("/api/tasks");
    const data = await tasks.json();
    renderTasks((data))
}

refresh();