
/*Essentially, this allows the program and javascript to continue while it waits for the network/system to grab the proper data. It temporarily stores placeholders while waiting.*/
async function refresh(){}

/*From my understanding, this is strictly for updating the webpage, anything back-end, like calling the APIs still needs to be done with a systemd service.*/
tick(); /*Immediately calls the function so it doesn't show blank info for the first second*/
refresh(); /*Immediately calls the data from the functions, so we do not have to wait for a second initially*/
setInterval(tick, 1000); /*Calls this function once, every 1000 milliseconds, constantly*/
setInterval(refresh, 10000); /*Calls this function oonce, every 1000 milliseconds, constantly*/