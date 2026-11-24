/*Declare global variables that obtain the current time*/
const thirdHour = 10800000; /*A constant value of a three-hour timespan.*/
const full_day = 86400000; /*A full-day in milliseconds.*/

let timer; /*Initialize a empty object to hold the timeout function*/
let time_name; /*Initialize an empty object to hold the name from python*/

/*Organizes the data from the JSON data pulled from the routes.*/
function updateSwatch(time){
    console.log(time);
    if (time != time_name){
        time_name = time
        //Switch-case that is used to allow an easy swap of the time.
        switch(time_name) {
            case "late_evening":
                document.documentElement.style.setProperty('--accent-color', '#12544F');
                document.documentElement.style.setProperty('--background-color', '#092328');
                document.documentElement.style.setProperty('--text-color', '#8BBB92');
                document.documentElement.style.setProperty('--border-color', '#2A835F');
                break;
            case "evening":
                document.documentElement.style.setProperty('--accent-color', '#B9E4E8');
                document.documentElement.style.setProperty('--background-color', '#092328');
                document.documentElement.style.setProperty('--text-color', '#167D8D');
                document.documentElement.style.setProperty('--border-color', '#EEEEEE');
                break;
            case "after_noon":
                document.documentElement.style.setProperty('--accent-color', '#90CAF9');
                document.documentElement.style.setProperty('--background-color', '#0D47A1');
                document.documentElement.style.setProperty('--text-color', '#2196F3');
                document.documentElement.style.setProperty('--border-color', '#E3F2FD');
                break;
            case "noon":
                document.documentElement.style.setProperty('--accent-color', '#76ABAE');
                document.documentElement.style.setProperty('--background-color', '#303841');
                document.documentElement.style.setProperty('--text-color', '#EFE8DD');
                document.documentElement.style.setProperty('--border-color', '#FF5722');
                break;
            case "late_morning":
                document.documentElement.style.setProperty('--accent-color', '#B0BA99');
                document.documentElement.style.setProperty('--background-color', '#4E220F');
                document.documentElement.style.setProperty('--text-color', '#F7F1DE');
                document.documentElement.style.setProperty('--border-color', '#9D6638');
                break;
            case "mid_morning":
                document.documentElement.style.setProperty('--accent-color', '#F3D2AF');
                document.documentElement.style.setProperty('--background-color', '#09251C');
                document.documentElement.style.setProperty('--text-color', '#F8EADC');
                document.documentElement.style.setProperty('--border-color', '#A55704');
                break;
            case "morning_dark":
                document.documentElement.style.setProperty('--accent-color', '#715A5A');
                document.documentElement.style.setProperty('--background-color', '#37353E');
                document.documentElement.style.setProperty('--text-color', '#D3DAD9');
                document.documentElement.style.setProperty('--border-color', '#44444E');
                break;
            case "midnight":
                document.documentElement.style.setProperty('--accent-color', '#0B192C');
                document.documentElement.style.setProperty('--background-color', '#000000');
                document.documentElement.style.setProperty('--text-color', '#FF6500');
                document.documentElement.style.setProperty('--border-color', '#1E3E62');
                break;
            default: //Defaults to midnight style
                document.documentElement.style.setProperty('--accent-color', '#0B192C');
                document.documentElement.style.setProperty('--background-color', '#000000');
                document.documentElement.style.setProperty('--text-color', '#FF6500');
                document.documentElement.style.setProperty('--border-color', '#1E3E62');
                break;

        }
    }
}


/*This allows the javascript to run still while it waits*/
async function refresh() {
    var now = new Date(); /*Grabs current day and time starting at midnight*/
    var current_time = new Date(now.getFullYear(), now.getMonth(), now.getDate()); /*Grabs the current time in milliseconds for today*/
    var current_ms = now - current_time; /*Math is done here to get the current time right now.*/
    /*Updates the time stored if it has changed and changes the background.*/
    try{
    const res = await fetch("/data/swatch");
    const data = await res.json();
    updateSwatch(data);
    } catch (error) {
        console.error("Data grab failed: ", error)
    } finally {
        timer = setTimeout(() => {
        console.log(current_ms);
        //Restarts the timeout automatically
        refresh()
    }, 5000);
    }
}

//run the refresh to start it.
refresh()