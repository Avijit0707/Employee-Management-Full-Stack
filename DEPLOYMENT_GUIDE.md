# Django Employee Management System - PythonAnywhere Deployment Guide

## Pre-Deployment Steps Completed ✅

1. **Static Files Configuration**: Added `STATIC_ROOT` and `STATICFILES_DIRS` settings
2. **WhiteNoise Middleware**: Added for efficient static file serving
3. **Requirements File**: Updated with WhiteNoise dependency
4. **Static Files Collection**: All admin CSS and project files collected

## PythonAnywhere Deployment Steps

### 1. Upload Your Project
- Create a ZIP file of your `firstproject` folder
- Upload to PythonAnywhere Files section
- Extract in your home directory: `/home/yourusername/`

### 2. Install Dependencies
```bash
# In PythonAnywhere Bash console
pip3.10 install --user -r requirements.txt
```

### 3. Update Settings for Your Domain
Edit `settings.py` and replace:
```python
ALLOWED_HOSTS = ['yourusername.pythonanywhere.com', 'localhost', '127.0.0.1']
```
With your actual PythonAnywhere username.

### 4. Collect Static Files on PythonAnywhere
```bash
# In PythonAnywhere Bash console
cd ~/firstproject
python3.10 manage.py collectstatic --noinput
```

### 5. Configure Web App
1. Go to Web tab in PythonAnywhere dashboard
2. Create new web app (Django option)
3. Set source code path: `/home/yourusername/firstproject`
4. Set WSGI file path: `/home/yourusername/firstproject/firstproject/wsgi.py`

### 6. Configure Static Files in Web Tab
- **URL**: `/static/`
- **Directory**: `/home/yourusername/firstproject/staticfiles/`

### 7. Create Superuser (Optional)
```bash
cd ~/firstproject
python3.10 manage.py createsuperuser
```

## Important Notes

- **Admin CSS**: Will now load properly thanks to WhiteNoise and proper static file configuration
- **Debug Mode**: Set `DEBUG = False` for production (after testing)
- **Secret Key**: Generate a new secret key for production use
- **Database**: SQLite database will be copied with your project

## File Structure for Upload
```
firstproject/
├── firstproject/
│   ├── settings.py (updated)
│   ├── urls.py
│   ├── wsgi.py
│   └── __init__.py
├── testapp/
│   ├── static/ (your CSS files)
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── ...
├── staticfiles/ (auto-generated)
├── manage.py
├── db.sqlite3
└── requirements.txt (updated)
```

## Testing
1. Admin page CSS should load at: `https://yourusername.pythonanywhere.com/admin/`
2. Your app CSS should load at: `https://yourusername.pythonanywhere.com/`

## Troubleshooting
- If admin CSS still doesn't load, check the Web tab "Error log"
- Ensure static files URL mapping is correct
- Verify WhiteNoise is installed: `pip list | grep whitenoise`