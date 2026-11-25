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

## Maintainers

Nolan Abbott - https://github.com/ThePresidentofTheUniverse

## Requirements and Modules
Here is a list of the modules required to install for the program to function as intended.
- Requests (python -m pip install requests)
- Flask (python -m pip install flask) || run with command (flask --app app run) || if debugging run (flask --app app run --debug)
- PyYAML (python -m pip install pyyaml)
- Visual Studio Build Tools for C++ (required for PyYaml to function) || https://visualstudio.microsoft.com/visual-cpp-build-tools/
- playsound4 (python -m pip install playsound4) || https://pypi.org/project/playsound4/
- Bootstrap (Just for documentation purposes) || https://getbootstrap.com/docs/6.0/getting-started/install/
- This site that helped me with understanding handling SQLite data: https://therenegadecoder.com/code/how-to-convert-sqlite3-rows-into-python-objects/

### APIs & other non-Python stuff
The following APIs were used for this project.
- Open-Meteo: https://open-meteo.com/
- IP Geolocation: https://ip-api.com/
- ipify: https://api.ipify.org
- SQLite: https://www.sqlite.org/

## Program Features

## Configrations

## Known Problems & Solutions

## Known Bugs, Issues and Problems
-Initial bootup can be funky. To fix, disable line 25 on main.py and then re-enable it on the next run.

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