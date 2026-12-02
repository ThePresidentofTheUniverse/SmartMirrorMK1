# Smart Mirror MK1

### Table of Contents
- [Summary](#summary)
- [Maintainers](#maintainers)
- [Requirements](#requirements-and-modules)
- [Program Features](#program-features)
- [Configurations](#configrations)
- [Problems & Solutions](#known-problems--solutions)
- [Known Bugs](#known-bugs-issues-and-problems)
- [Artificial Intelligence Disclosure](#artificial-intelligence-disclosure)

## Summary
This is a program that is designed to give the basics for a fully functional smart-mirror dashbaord that would be used by the general-public. It is meant to contain sets of useful information that one would need to know throughout their daily life. This includes features like an alarm clock, a daily task list and the current weather. The program uses a Python backend with the usage of YAML and SQLite to store information that the program needs to run. It uses Flask and Javascript for the front-end of the program. Additional, the program is required to run on a *Linux* operating system, as systemd services are used to maintain and update the data in the program.

## Maintainers

Nolan Abbott - https://github.com/ThePresidentofTheUniverse

## Requirements and Modules
Here is a list of the modules required to install for the program to function as intended.
- Requests (python -m pip install requests)
- Flask (python -m pip install flask) || run with command (flask --app app run) || if debugging run (flask --app app run --debug)
- PyYAML (python -m pip install pyyaml)
- Visual Studio Build Tools for C++ (required for PyYaml to function) || https://visualstudio.microsoft.com/visual-cpp-build-tools/
- playsound4 (python -m pip install playsound4) || https://pypi.org/project/playsound4/
- a Linux OS (used for the systemd services).

### APIs & other non-Python stuff
The following APIs were used for this project.
- Philosophy API: https://philosophyapi.pythonanywhere.com
- Open-Meteo: https://open-meteo.com/
- IP Geolocation: https://ip-api.com/
- ipify: https://api.ipify.org
- SQLite: https://www.sqlite.org/

### Systemd service files and timers
For this project to run and update data automatically as the day progresses, some systemd timers and service files were created. They can be found in the *deploy/systemd* directory in this project. To use these services and timers put them in */etc/systemd/system/*. For each directory, sub directory and python script, you will need to grant executable permission (*sudo chmod +x /folder/path/here*).
**NOTICE:** If you want the data to be able to update dynamically while Flask runs, run this in the sqlite3 terminal: *PRAGMA journal_mode=WAL;*

### Autostart the program
To have the program automatically get pulled up at initial boot, set Firefox to *Autostart* in the *Apps* section of the Linux settings. After that go to the *Settings* in Firefox and type *default* into the setting's searchbar. Look for the **Homepage** section and set it to a *Custom URLs...*. Add the following loop-back address so the program can pull it on boot-up: *http://127.0.0.1:5000*. If you want it to default to fullscreen, find or use this auto-fullscreen addon for Firefox: https://addons.mozilla.org/en-US/firefox/addon/autofullscreen/

## Program Features
- Clock/Alarm: At the top of the program's screen, there is a 12-hour clock to show the current time. Additionally, when the alarm function goes off, the snooze button will appear up here as well, allowing you to silence it. The alarm plays audio, with it playing three beeps in succession, taking a short rest, and then playing the three beeps again.
- Current Weather: On the left side of the program, there is a large section that shows the current weather now, the weather an hour from now, and the weather two hours from now. With the systemd file, this data is updated every fifteen minutes. This section will also give you some basic recommendations when it comes to what you should wear for today or expect for today.
- Quote of the Day: This presents a random, philosophical quote of the day, swapping it for a new quote at the end of the day. The program calls these quotes from an API and stores six of them in SQLite as well, just in-case the API goes down or it cannot request data from the API anymore. After initial start-up, a random quote is swapped out for another random quote once per day. This is found on the right-side of the screen.
- Tasks for Today: This presents daily tasks that need to get done for the current day. This consists of *daily tasks* (something you do everyday), *weekday tasks* (something that needs to get done on this specific day of the week) and *random tasks* (filler tasks that are meant to challenge you into having a more productive and interesting day). Depending on the type of task, it can either be marked-off with a check-box, be pressed by a button multiple times to signal how close you are to completion, or a dragbar, which is used for tasks that require a larger amount of work to be done. These tasks are swapped out at the end of the day and the data is held in a SQLite table. This is found on the right-side of the screen.
- Dynamic Background: At every third hour, the program will swap its color palette out. These are a pre-determined set of colors that are used specifically to allow the mirror affect to work as intended.

## Configrations
Alarm Times:
To change the times of the alarm functionality, find the *alarm_times.yaml* file and change the time using a 24-hour based or military-time based format. Adding multiple alarms will prevent the alarm clock function from working properly.

Daily Tasks:
To add additional tasks to the task list, find the *tasks.yaml* file and add/remove the tasks as you wish. Please note that the tasks are categorized as follows;
- Daily Tasks: These are tasks that will always appear everyday on the 
- Weekday Tasks:
- Random Tasks:

## Known Problems & Solutions
- Occasionally, the weather API may not load properly or will timeout, resulting in the program being unable to start-up. This can be resolved by waiting briefly, as the API might be getting too many requests and has temporarily blocked the program.
- The sound functionality might not work on Linux without the installation of *gstreamer*.

## Known Bugs, Issues and Problems
- Occasionally, the APIs might timeout and prevent the program from booting up properly.

## Artificial Intelligence Disclosure
During this project, I used artifical intelligence when absolutely stuck on new concepts that I was not unsure of or could not find proper information on, this includes:
- nested dictionaries (looked like JSON, so I was lost).
- Troubleshooting SQLite queries.
- Understanding and learning how Javascript works, its purpose and when to use it.
- Did a lot of heavy lifting initially when it came to understanding how to pass data between javascript and flask.
- Learning and understanding when a systemd service should be used.

When using artificial intelligence, it is important to use it in a manner to where you can still explain what it is doing and why. I have found that it works exceptionally well for learning when treating it as a tutor or an advanced browser. In my case, most of the coding was done by me still, where artificial intelligence was used in conjunction with sources like Stack Overflow, Reddit, W3Schools and official documentation provided by the APIs and systems I have ended up using in this project.

---
[Back to Top](#smart-mirror-mk1)