from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
import os
from DAL import dal

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  

# Serve static files from the root directories
@app.route('/css/<path:filename>')
def css_files(filename):
    return send_from_directory('css', filename)

@app.route('/images/<path:filename>')
def images_files(filename):
    return send_from_directory('images', filename)

@app.route('/js/<path:filename>')
def js_files(filename):
    return send_from_directory('.', filename)

# Routes
@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/resume')
def resume():
    """Resume page"""
    return render_template('resume.html')

@app.route('/projects')
def projects():
    """Projects page"""
    projects = dal.get_all_projects()
    return render_template('projects.html', projects=projects)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page with form handling"""
    if request.method == 'POST':
        # Get form data
        first_name = request.form.get('firstName')
        last_name = request.form.get('lastName')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirmPassword')
        
        # Basic validation
        if not first_name or not last_name or not email or not password or not confirm_password:
            flash('All fields are required.', 'error')
            return render_template('contact.html')
        
        if password != confirm_password:
            flash('Passwords do not match.', 'error')
            return render_template('contact.html')
        
        if len(password) < 8:
            flash('Password must be at least 8 characters long.', 'error')
            return render_template('contact.html')
        
        # If validation passes, redirect to thank you page
        flash('Thank you for your submission!', 'success')
        return redirect(url_for('thankyou'))
    
    return render_template('contact.html')

@app.route('/thankyou')
def thankyou():
    """Thank you page after form submission"""
    return render_template('thankyou.html')

@app.route('/add_project', methods=['GET', 'POST'])
def add_project():
    """Add new project page"""
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        image_filename = request.form.get('image_filename')
        
        # Basic validation
        if not title or not description or not image_filename:
            flash('All fields are required.', 'error')
            return render_template('add_project.html')
        
        # Add project to database
        try:
            project_id = dal.add_project(title, description, image_filename)
            flash(f'Project "{title}" added successfully!', 'success')
            return redirect(url_for('projects'))
        except Exception as e:
            flash(f'Error adding project: {str(e)}', 'error')
            return render_template('add_project.html')
    
    return render_template('add_project.html')

@app.route('/delete_project/<int:project_id>')
def delete_project(project_id):
    """Delete a project"""
    try:
        if dal.delete_project(project_id):
            flash('Project deleted successfully!', 'success')
        else:
            flash('Project not found.', 'error')
    except Exception as e:
        flash(f'Error deleting project: {str(e)}', 'error')
    
    return redirect(url_for('projects'))

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
