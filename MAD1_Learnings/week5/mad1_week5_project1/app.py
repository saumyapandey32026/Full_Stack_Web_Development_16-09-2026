# Mini Student Task & Grade Tracker

from flask import Flask, render_template, request, redirect, url_for, jsonify

# Flask ऐप शुरू कर रहे हैं (यह हमारे घर का मेन रिसेप्शनिस्ट है)
app = Flask(__name__)

# ==============================================================================
# 1. MODEL (डेटा और ज्ञान - हमारी नकली डेटाबेस टेबल)
# ==============================================================================
# असली प्रोजेक्ट में यहाँ SQLite/SQLAlchemy होगा, अभी समझने के लिए Python की List रखी है।
# MVC नियम: डेटा सिर्फ यहाँ रहेगा, डिज़ाइन (HTML) को इससे कोई मतलब नहीं।
students_db = [
    {"id": 1, "name": "Aarav Sharma", "course": "MAD 1", "marks": 88},
    {"id": 2, "name": "Priya Verma", "course": "DBMS", "marks": 92}
]


# ==============================================================================
# 2. CONTROLLERS & ROUTES (दरवाज़ों की नेमप्लेट्स और HTTP Verbs)
# ==============================================================================

# ------------------------------------------------------------------------------
# [R - READ] होमपेज: सभी छात्रों की लिस्ट दिखाना
# ------------------------------------------------------------------------------
# '/' का मतलब है वेबसाइट का मुख्य दरवाज़ा (Homepage)।
# methods=['GET'] का मतलब: यूजर सिर्फ पेज "देखने" आया है, डेटा बदलने नहीं।
@app.route('/', methods=['GET'])
def home():
    # Controller ने Model (students_db) से डेटा लिया और View (index.html) को दे दिया।
    return render_template('index.html', students=students_db)


# ------------------------------------------------------------------------------
# [C - CREATE] नया छात्र डेटाबेस में जोड़ना
# ------------------------------------------------------------------------------
# '/add' एक कस्टमाइज्ड नाम है (आप '/naya-student' भी रख सकते थे)।
# methods=['POST'] का मतलब: यूजर फॉर्म भरकर नया डेटा "भेज/सेव" करने आया है।
@app.route('/add', methods=['POST'])
def add_student():
    # 1. HTML फॉर्म के <input name="..."> से यूजर का टाइप किया डेटा निकालना
    name = request.form.get('student_name')
    course = request.form.get('course_name')
    marks = request.form.get('marks')

    # 2. नया रिकॉर्ड बनाना (Model को अपडेट करना)
    new_id = len(students_db) + 1
    new_student = {
        "id": new_id,
        "name": name,
        "course": course,
        "marks": int(marks)
    }
    students_db.append(new_student)

    # 3. काम पूरा होने के बाद यूजर को वापस होमपेज ('/') पर भेज देना (Redirect)
    return redirect(url_for('home'))


# ------------------------------------------------------------------------------
# [U - UPDATE] किसी छात्र के नंबर बदलना (इसके 2 हिस्से होते हैं: फॉर्म दिखाना + सेव करना)
# ------------------------------------------------------------------------------
# हिस्सा A: पुराना डेटा भरा हुआ Edit फॉर्म दिखाना (GET)
# <int:student_id> एक डायनामिक URL है। जैसे: /edit/1 या /edit/2
@app.route('/edit/<int:student_id>', methods=['GET'])
def edit_page(student_id):
    # डेटाबेस में उस ID वाले छात्र को ढूंढना
    student = next((s for s in students_db if s["id"] == student_id), None)
    return render_template('edit.html', student=student)

# हिस्सा B: फॉर्म से आए नए नंबरों को डेटाबेस में सेव करना (POST)
# नोट: HTML फॉर्म सीधे PUT नहीं भेज सकता, इसलिए वेब ऐप्स में अपडेट के लिए POST यूज़ करते हैं।
@app.route('/update/<int:student_id>', methods=['POST'])
def update_student(student_id):
    student = next((s for s in students_db if s["id"] == student_id), None)
    if student:
        # पुराने डेटा की जगह फॉर्म से आया नया डेटा डालना
        student["name"] = request.form.get('student_name')
        student["course"] = request.form.get('course_name')
        student["marks"] = int(request.form.get('marks'))
    
    return redirect(url_for('home'))


# ------------------------------------------------------------------------------
# [D - DELETE] किसी छात्र का रिकॉर्ड हमेशा के लिए मिटाना
# ------------------------------------------------------------------------------
# जब यूजर Delete बटन दबाएगा, तो ब्राउज़र /delete/1 पर GET रिक्वेस्ट भेजेगा।
@app.route('/delete/<int:student_id>', methods=['GET'])
def delete_student(student_id):
    global students_db
    # उस ID को छोड़कर बाकी सभी छात्रों को लिस्ट में रखना
    students_db = [s for s in students_db if s["id"] != student_id]
    return redirect(url_for('home'))


# ==============================================================================
# 3. API (जब इंसान नहीं, बल्कि कोई Mobile App या दूसरा प्रोग्राम डेटा मांगे)
# ==============================================================================
# ध्यान दें: ऊपर के सारे रास्ते सुंदर HTML पेज लौटा रहे थे।
# यह रास्ता भी '@app.route' से ही बना है, बस यह HTML की जगह शुद्ध डेटा (JSON) लौटाएगा।
@app.route('/api/students', methods=['GET'])
def api_get_students():
    # jsonify Python की लिस्ट को इंटरनेट की यूनिवर्सल भाषा (JSON) में बदल देता है।
    return jsonify({
        "status": "success",
        "total_students": len(students_db),
        "data": students_db
    })


# सर्वर को चालू करने का इंजन (debug=True से कोड बदलते ही सर्वर खुद रीस्टार्ट हो जाता है)
if __name__ == '__main__':
    app.run(debug=True)
