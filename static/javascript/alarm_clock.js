
/*Sets the current time*/
new Date().toLocaleTimeString([], {hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false})

//Function is used to signal whent the alarm should go off
function alarm_ring(ring_time) {
    console.log(ring_time)
    //Stores the current time
    current_time = new Date().toLocaleTimeString();
    console.log(current_time)
}

//Used to update the html on the page.
async function refresh() {
    /*Grabs the data*/
    const res = await fetch("/data/alarm");
    const data = await res.json();
    alarm_ring(data)
}

//Call the function once to initialize it.
refresh()
// Continuously check every second, as this script and check are rather inexpensive.
setInterval(refresh(), 1000)