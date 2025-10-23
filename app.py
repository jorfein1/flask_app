from flask import Flask, render_template, request, redirect, url_for
import os
import DAL

app = Flask(__name__)

# Ensure database exists on first run
DB_PATH = os.path.join(os.path.dirname(__file__), "projects.db")
if not os.path.exists(DB_PATH):
    DAL.init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/index')
def index():
    return redirect(url_for('home'))

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/projects')
def projects():
    projects = DAL.get_all_projects()
    return render_template('projects.html', projects=projects)

@app.route('/add', methods=['GET', 'POST'])
def add_project():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        image_file_name = request.form.get('image_file_name', '').strip()
        if title and description:
            DAL.add_project(title, description, image_file_name)
        return redirect(url_for('projects'))

    return render_template('add_project.html')

@app.route('/delete/<int:project_id>')
def delete_project(project_id):
    DAL.delete_project(project_id)
    return redirect(url_for('projects'))

@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

if __name__ == "__main__":
    app.run(debug=True)