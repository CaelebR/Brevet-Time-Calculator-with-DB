# ACP Brevet Time Calculator

**Author:** Caeleb Renner  
**Email:** caeleb@example.com  
**Course:** CIS 322 – Software Engineering  
**Project:** ACP Brevet Time Calculator with Flask and AJAX

---

## Overview

This project implements an ACP-sanctioned brevet controle time calculator, replicating the official Randonneurs USA (RUSA) calculator with a modern web interface. The application calculates the open and close times for each brevet control point based on official ACP rules, providing instant feedback via AJAX as control distances are entered. You can add the calculated times to a database then view the saved times.

---

## What is a Brevet and Controle Times?

A **brevet** is a long-distance cycling event where riders must pass through predefined control points (controls) within specified open and close time windows.

- **Open Time:** The earliest time a rider may arrive at the control.
- **Close Time:** The latest time a rider may arrive without penalty.

Correct calculation of these times is crucial for event fairness and compliance with ACP regulations.

---

## Features

- Dynamic calculation of open and close times as control distances are input.
- Backend logic implemented in Python (`acp_times.py`) following official ACP rules.
- Responsive web UI using Flask and AJAX for seamless user experience.
- Includes automated tests validating time calculations against official standards.

---

## Brevet Controle Time Calculation Rules

The time calculations follow the official ACP rules, documented here:  
https://rusa.org/pages/acp-brevet-control-times-calculator  
and the detailed algorithm at:  
https://rusa.org/octime_alg.html

### Open Time Calculation

- Based on segment speeds defined by ACP for different distance ranges.
- Riders start at the brevet start time.
- Open time for a control is the sum of times to cover each segment up to the control distance, calculated at the **maximum speeds** allowed.

| Segment Distance (km) | Max Speed (km/h) |
|----------------------|------------------|
| 0–200                | 34               |
| 200–400              | 32               |
| 400–600              | 30               |
| 600–1000             | 28               |
| 1000–1300            | 26               |

- Open time is rounded to the nearest minute.

### Close Time Calculation

- Controls up to 60 km use a special French rule:  
  `close_time = brevet_start + 1 hour + (control_distance / 20 km/h)`  
  This ensures early controls don't close before the start.
- For distances over 60 km, close time is the sum of times to cover each segment up to the control distance, calculated at the **minimum speeds** allowed.

| Segment Distance (km) | Min Speed (km/h) |
|----------------------|------------------|
| 0–200                | 15               |
| 200–400              | 15               |
| 400–600              | 15               |
| 600–1000             | 11.428           |
| 1000–1300            | 13.333           |

- Close time is rounded to the nearest minute.
- Control distances beyond the brevet nominal distance are treated as equal to the brevet distance.

### Additional Notes

- The official brevet distances supported are: 200, 300, 400, 600, and 1000 km.
- Negative distances or invalid brevet distances raise an error.
- Control at 0 km (the start) closes exactly one hour after the start time.

---

## Installation and Setup

### Setup Instructions
This project uses Docker Compose to run both the Flask web app and a MongoDB database together.

From the project root directory, run:

docker-compose up --build


This command will:

Build the Flask app Docker image.

Start the Flask web app container.

Start the MongoDB container.

Link the Flask app to MongoDB automatically.

Access the Application

Once the containers are running, open your browser and go to:

http://localhost:8000


You will see the ACP Brevet Time Calculator interface connected to the MongoDB backend.

## Running Tests

Enter the running web container's shell:

docker-compose exec web bash


Inside the container, run the tests with:

python test_app.py


You should see output indicating whether the Submit and Display tests passed.

Exit the container shell by typing:

exit


