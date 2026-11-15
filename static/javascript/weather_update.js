/*Give each of the un-named columns a name*/
const COLUMNS = ["hour", "temperature", "cloud_coverage", "wind_speed", "rain", "showers", "snowfall", "wind_direction", "uv_index"]

/*Binds the names to the rows*/
function nameColumns(rawColumns) {
    return rawColumns.map(column =>
        Object.fromEntries(COLUMNS.map((name, i) => [name, column[i]]))
    );
}

/*Organizes the data from the JSON data pulled from above and pushes it towards html*/
function renderWeather(weather) {
    weather.forEach((row, i) => {
            /*Querying each data and then presenting them to the html in a safe manner (prevents missing data from breaking the program).*/
            const te = document.getElementById(`hour${i}-temp`);
            if (te) te.textContent = row.temperature;
            
            const cc = document.getElementById(`hour${i}-cloud_cover`); 
            if (cc) cc.textContent = row.cloud_coverage;

            const ws = document.getElementById(`hour${i}-wind_speed`);
            if (ws) ws.textContent = row.wind_speed;
            
            const ra = document.getElementById(`hour${i}-rain`);
            if (ra) ra.textContent = row.rain;
            
            const sh = document.getElementById(`hour${i}-showers`);
            if (sh) sh.textContent = row.showers;
            
            const sf = document.getElementById(`hour${i}-snowfall`);
            if (sf) sf.textContent = row.snowfall;
            
            const wd = document.getElementById(`hour${i}-wind_direction`);
            if (wd) wd.textContent = row.wind_direction;
            
            const uv = document.getElementById(`hour${i}-uv`);
            if (uv) uv.textContent = row.uv_index;
            
    });
}

/*Essentially, this allows the program and javascript to continue while it waits for the network/system to grab the proper data. It temporarily stores placeholders while waiting.*/
async function refresh(){
    const raw = JSON.parse(document.getElementById("weather-data").textContent);
    renderWeather(nameColumns(raw));
}

/*From my understanding, this is strictly for updating the webpage, anything back-end, like calling the APIs still needs to be done with a systemd service.*/
refresh(); /*Immediately calls the data from the functions, so we do not have to wait for a second initially*/
setInterval(refresh, 1800000); /*Calls this function oonce, every 1800000 milliseconds (30 minutes), constantly*/