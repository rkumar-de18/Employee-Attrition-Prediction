# Employee Attrition Predictor — Django Version

This project has been migrated from Flask to Django while maintaining the same functionality and machine learning workflow.

To Run:

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


Open the application in your browser:

http://127.0.0.1:8000

## Flask to Django Migration Changes

* `app.py` → `predictor/views.py`
* `@app.route('/')` → `path()` in `urls.py`
* `render_template()` → `render(request, template)`
* `jsonify({})` → `JsonResponse({})`
* `request.get_json()` → `json.loads(request.body)`
* `request.files` → `request.FILES`
* `python app.py` → `python manage.py runserver`

* Python
* Django
* Machine Learning
* Pandas
* NumPy
* Scikit-learn
* PostgreSQL / SQLite
* HTML
* CSS
* JavaScript
