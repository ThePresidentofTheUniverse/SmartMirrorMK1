/*Something quick I had AI generate, so I can understand how to properly work with JavaScript*/

/*Reads the time*/
new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false });

/*uses the time from above and associates it with the id "clock".*/
function tick() {
  document.getElementById("clock").textContent =
    new Date().toLocaleTimeString();
}

/*From my understanding, this is strictly for updating the webpage, anything back-end, like calling the APIs still needs to be done with a systemd service.*/
tick(); /*Immediately calls the function so it doesn't show blank info for the first second*/
setInterval(tick, 1000); /*Calls this function once, every 1000 milliseconds, constantly*/