
/*Grabs the current time*/
var day = new Date();
//Grabs the current hour
var hour = day.getHours();
//Grabs the current minute
var minute = day.getMinutes();
//append a zero to minutes if less than 10
if (minute < 10){
    minute = "0" + minute;
}
//Determines whether or not the alarm for today has been silenced.
var alarm_silenced = false;

//Function is used to signal whent the alarm should go off
function alarm_ring(ring_time) {
    //Merges the hour and minute together
    current_time = hour + ":" + minute;
    //Determines whether or not the alarm should run at all
    if (alarm_silenced != true){
        //Determines whether or not the time matches to the alarm clock.
        if (current_time == ring_time){
            document.getElementById("alarm_button").style.visibility = "visible";
        }
        //TODO: PUSH DATA TO SYSTEM SO IT ACTUALLY PLAYS SOUND ON LOOP, BUTTON DOES NOT APPEAR DYNAMICALLY.
    }
    
}

//This function is used to build and send out that the alarm should go off
async function PostAlarmPlay(body){
    //Attempts to inform python program to start playing the alarm
    try {
        const res = await fetch("/data/alarm/play" , {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body),
        });
        //Used to inform user what errors are occurring if it does not send
        if (!res.ok){
            console.error("Update failed with status", res.status)
        }
    } catch (error) { //If the alarm function is unable to properly send data back
        console.error("Send request to play the alarm failed")
    }
}

//This function actually sends out the data.
async function sendAlarmPlay(){

}

//This function is used to update the page.
function silenceAlarm(){

}

//Used to update the html on the page.
async function refresh() {
    /*Grabs the data*/
    try{
    const res = await fetch("/data/alarm");
    const data = await res.json();
    alarm_ring(data);
        } catch (error) { //If something breaks, it can be checked why
        console.error("Data grab failed: ", error)
    } finally {
        timer = setTimeout(() => {
        //Restarts the timeout automatically
        refresh();
    }, 1000);
    }
}

// Continuously check every second, as this script and check are rather inexpensive.
refresh();