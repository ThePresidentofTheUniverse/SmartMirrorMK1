/*Declare global variables that obtain the current time*/
var day = new Date(); /*Grabs current day and time*/
var current_hour = day.getHours() /*Extracts the hour in military time*/
console.log(current_hour)
if (current_hour % 2 == 0){
    console.log("True")
} else {
    console.log("false")
}

/*Organizes the data from the JSON data pulled from the routes.*/
function updateSwatch(time){
    console.log(time)
    document.getElementById().style
}

/*This allows the javascript to run still while it waits*/
async function refresh() {
    const res = await fetch("/data/swatch");
    const data = await res.json();
    updateSwatch(data);
}


refresh()

/*setTimeout(refresh, grab_hour) /*Calls this function once every three hours*/

/*10800000 is a three hour time-span*/