from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = [
    {"id": 1, "name": "geele ali farah", "faculty": "IT"},
    {"id": 2, "name": "xuurr ali jama", "faculty": "BBA"}
]

@app.route('/')
def home():
    return render_template('index.html', students=students)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        faculty = request.form['faculty']
        new_id = len(students) + 1
        students.append({"id": new_id, "name": name, "faculty": faculty})
        return redirect(url_for('home'))
    return render_template('add.html')

if __name__ == '__main__':
    app.run(debug=True)
