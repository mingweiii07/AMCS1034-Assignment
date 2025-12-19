Event Manager Pro
Event Manager Pro is a desktop application designed to help users plan events efficiently. It combines task tracking, guest management, and budgeting into a single, cohesive interface.

📂 Project Structure
For the code to run, you must keep the files in the same directory:
 - main.py: The Graphical User Interface (GUI) built with Tkinter.
 - backend.py: The logic and data management classes.
 - *.json: (Auto-generated) Data files for tasks, budget, guests, and timers.

🚀 Getting Started
1. Prerequisites
 - Python 3.x installed on your system.
 - No external libraries are required (uses standard libraries like tkinter, json, and os).

2. Setup Instructions
   
   2.1 Download both main.py and backend.py.
 
   2.2 Place them in the same folder.
 
   2.3 Open your terminal or command prompt.
 
   2.4 Navigate to that folder and run:

           python main.py

🛠 Features & Configuration
Data Persistence
The app uses JSON files to ensure your data is saved even after you close the program.
Tasks: Saved in tasks_checklist.json

- Budget: Saved in budget_data.json
- Guests: Saved in guest_list.json
- Guests: Saved in guest_list.json
- Timer: Saved in countdown_data.json

              Module Descriptions
  
      Module	             Description
      Guest Manager	     Prevents duplicate entries and tracks RSVP status.
      Task Checklist	     Supports custom deadlines and "Mark as Done" functionality.
      Budget Tracker	     Calculates the "Difference" between planned and actual spending.
      Countdown	         Calculates days remaining based on the system clock.

⚠️ Troubleshooting
- ImportError: If you get an error saying backend not found, ensure the file is named exactly backend.py and is in the same folder as main.py.
- JSON Errors: If a data file becomes corrupted, you can delete the .json files; the application will automatically create fresh, empty ones upon restart.
- Linux Users: If the window doesn't open, install the Tkinter backend using: sudo apt-get install python3-tk








