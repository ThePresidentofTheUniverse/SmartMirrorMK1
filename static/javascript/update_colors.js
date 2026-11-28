let timer; /*Initialize a empty object to hold the timeout function*/
let time_name; /*Initialize an empty object to hold the name from python*/

/*Organizes the data from the JSON data pulled from the routes.*/
function updateSwatch(time){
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
                document.documentElement.style.setProperty('--accent-color', '#612D53');
                document.documentElement.style.setProperty('--background-color', '#2C2C2C');
                document.documentElement.style.setProperty('--text-color', '#F3F4F4');
                document.documentElement.style.setProperty('--border-color', '#853953');
                break;
            case "noon":
                document.documentElement.style.setProperty('--accent-color', '#76ABAE');
                document.documentElement.style.setProperty('--background-color', '#303841');
                document.documentElement.style.setProperty('--text-color', '#EFE8DD');
                document.documentElement.style.setProperty('--border-color', '#FF5722');
                break;
            case "late_morning":
                document.documentElement.style.setProperty('--accent-color', '#150050');
                document.documentElement.style.setProperty('--background-color', '#000000');
                document.documentElement.style.setProperty('--text-color', '#FB2576');
                document.documentElement.style.setProperty('--border-color', '#3F0071');
                break;
            case "mid_morning":
                document.documentElement.style.setProperty('--accent-color', '#1F150C');
                document.documentElement.style.setProperty('--background-color', '#000000');
                document.documentElement.style.setProperty('--text-color', '#E1DCC9');
                document.documentElement.style.setProperty('--border-color', '#412D15');
                break;
            case "morning_dark":
                document.documentElement.style.setProperty('--accent-color', '#830000');
                document.documentElement.style.setProperty('--background-color', '#000000');
                document.documentElement.style.setProperty('--text-color', '#FF0000');
                document.documentElement.style.setProperty('--border-color', '#BC0202');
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
        //Restarts the timeout automatically
        refresh()
    }, 5000);
    }
}

//run the refresh to start it.
refresh();