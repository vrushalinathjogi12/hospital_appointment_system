**Hospital Appointment & Queue Management System**
Project Overview

; This project simulates a real-time Hospital OPD (Out-Patient Department) appointment and queue management system. It allows hospital staff to manage patient registration, doctor queues, consultation tracking, and daily reports. The system is built with Python (Flask) and features a responsive web interface.

**Key Features**

; Patient Registration: Add patients with name, age, department, and doctor.

; Token Generation: Auto-generate tokens for each doctor.

; Doctor Queues: Separate queues for each doctor, including emergency priority patients.

; Consultation Tracking: Mark patients as "Consulted" after the consultation.

; Search System: Search patients by name or token number.

; Estimated Appointment Time: Auto-assign consultation time based on token.

; Department Workload Analytics: View the number of pending patients in each department.

; Daily OPD Summary: Export patient list and daily summary to PDF.

**Premium Features**

; Emergency Priority Queue: Emergency patients are served first in the queue.

; Next Available Time Calculation: Estimated consultation time automatically updates based on token.

; Department-wise Analytics: View workload of each department at a glance.

; Download Daily Report: Export all patient data for the day in PDF format.

**Technologies Used**

; Python 3.x

; Flask (Web Framework)

; Bootstrap 5 (Frontend UI)

; FPDF (PDF Report Generation)

; HTML, CSS, JavaScript

**Project Structure**
hospital_appointment_system/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── models.py
│   ├── utils.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── register.html
│   │   ├── queue.html
│   │   ├── search.html
│   │   └── report.html
│   └── static/
│       ├── css/style.css
│       └── js/script.js
│
├── run.py
└── requirements.txt