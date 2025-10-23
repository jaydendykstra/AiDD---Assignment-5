# Personal Website - Flask Version

This is a Flask-based personal website for Jayden Dykstra, converted from static HTML files.

## Project Structure

```
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── css/
│   └── style.css         # Main stylesheet
├── images/               # Image assets
│   ├── jayden-*.jpg      # Personal photos
│   └── *.svg             # Icons and graphics
├── script.js             # JavaScript functionality
└── templates/            # Jinja2 templates
    ├── base.html         # Base template with common layout
    ├── index.html        # Home page
    ├── about.html        # About page
    ├── resume.html       # Resume page
    ├── projects.html     # Projects page
    ├── contact.html      # Contact form page
    ├── thankyou.html     # Thank you page
    ├── 404.html          # 404 error page
    └── 500.html          # 500 error page
```

## Features

- **Responsive Design**: Mobile-first approach with modern CSS
- **Form Handling**: Contact form with server-side validation
- **Flash Messages**: User feedback for form submissions
- **Template Inheritance**: DRY principle with base template
- **Error Handling**: Custom 404 and 500 error pages
- **Static File Organization**: Proper Flask static file structure

## Installation & Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Flask application:**
   ```bash
   python app.py
   ```

3. **Access the website:**
   Open your browser and go to `http://localhost:5000`

## Routes

- `/` - Home page
- `/about` - About page
- `/resume` - Resume page
- `/projects` - Projects page
- `/contact` - Contact form (GET/POST)
- `/thankyou` - Thank you page

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Templates**: Jinja2
- **Styling**: Custom CSS with CSS Grid and Flexbox
- **Fonts**: Google Fonts (Inter, Playfair Display)

## Key Features Implemented

1. **Template Inheritance**: All pages extend `base.html`
2. **URL Generation**: Uses Flask's `url_for()` for dynamic URLs
3. **Form Processing**: Contact form with validation and flash messages
4. **Static File Serving**: Proper organization of CSS, JS, and images
5. **Error Handling**: Custom error pages for 404 and 500 errors
6. **Responsive Navigation**: Mobile-friendly navigation with active states

## Development Notes

- The application runs in debug mode by default
- Flash messages are styled and positioned for good UX
- All static files are properly organized in the `static/` directory
- Templates use Jinja2 syntax for dynamic content
- Form validation includes both client-side and server-side checks
