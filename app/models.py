from collections import deque
import datetime

# Doctor list
DOCTORS = ["Dr. Smith", "Dr. Adams", "Dr. Lee", "Dr. Patel"]

# Patient storage
patients = []
doctor_queues = {doctor: deque() for doctor in DOCTORS}
emergency_queue = deque()

# Token counter
token_counter = {doctor: 1 for doctor in DOCTORS}


def register_patient(name, age, department, doctor, emergency=False):
    global token_counter
    token = token_counter[doctor]
    token_counter[doctor] += 1

    estimated_time = datetime.datetime.now() + datetime.timedelta(minutes=token*10)
    
    patient = {
        "name": name,
        "age": age,
        "department": department,
        "doctor": doctor,
        "token": token,
        "estimated_time": estimated_time.strftime("%H:%M"),
        "status": "Waiting",
        "emergency": emergency
    }
    patients.append(patient)

    if emergency:
        emergency_queue.append(patient)
    else:
        doctor_queues[doctor].append(patient)

    return patient


def get_queue(doctor):
    # Emergency patients first
    queue = [p for p in emergency_queue if p["doctor"] == doctor] + list(doctor_queues[doctor])
    return queue


def search_patient(keyword):
    result = []
    for patient in patients:
        if keyword.lower() in patient["name"].lower() or str(keyword) == str(patient["token"]):
            result.append(patient)
    return result


def mark_consulted(token):
    for patient in patients:
        if patient["token"] == token:
            patient["status"] = "Consulted"
            if patient in emergency_queue:
                emergency_queue.remove(patient)
            else:
                doctor_queues[patient["doctor"]].remove(patient)
            return patient
    return None


def get_department_workload():
    workload = {}
    for patient in patients:
        dept = patient["department"]
        if dept not in workload:
            workload[dept] = 0
        if patient["status"] == "Waiting":
            workload[dept] += 1
    return workload


def daily_summary():
    summary = []
    for patient in patients:
        summary.append({
            "token": patient["token"],
            "name": patient["name"],
            "doctor": patient["doctor"],
            "department": patient["department"],
            "status": patient["status"]
        })
    return summary
