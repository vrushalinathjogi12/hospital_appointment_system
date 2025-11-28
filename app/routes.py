from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from .models import register_patient, get_queue, search_patient, mark_consulted, DOCTORS, daily_summary, get_department_workload
from .utils import generate_pdf
from tempfile import NamedTemporaryFile 

main = Blueprint('main', __name__)

@main.route('/')
def index():
    workload = get_department_workload()
    return render_template('index.html', doctors=DOCTORS, workload=workload)

@main.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        department = request.form['department']
        doctor = request.form['doctor']
        emergency = True if request.form.get('emergency') == 'on' else False

        patient = register_patient(name, age, department, doctor, emergency)
        flash(f"Patient Registered! Token: {patient['token']}, Estimated Time: {patient['estimated_time']}")
        return redirect(url_for('main.index'))
    
    return render_template('register.html', doctors=DOCTORS)


@main.route('/queue/<doctor>')
def queue(doctor):
    queue_list = get_queue(doctor)
    return render_template('queue.html', doctor=doctor, queue_list=queue_list)


@main.route('/search', methods=['GET', 'POST'])
def search():
    results = []
    if request.method == 'POST':
        keyword = request.form['keyword']
        results = search_patient(keyword)
    return render_template('search.html', results=results)


@main.route('/consulted/<int:token>')
def consulted(token):
    patient = mark_consulted(token)
    if patient:
        flash(f"Patient {patient['name']} marked as Consulted.")
    return redirect(url_for('main.index'))


@main.route('/report')
def report():
    # Create a temporary file
    temp_file = NamedTemporaryFile(delete=False, suffix=".pdf")
    pdf_path = temp_file.name
    temp_file.close()  # Close it so fpdf can write

    generate_pdf(summary=daily_summary(), filename=pdf_path)

    return send_file(pdf_path, as_attachment=True, download_name="daily_report.pdf")
