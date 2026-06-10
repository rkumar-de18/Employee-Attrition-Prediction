Employee Attrition Predictor — Django Version
Flask project exact గా Django కి convert చేశాం

Run చేయడానికి:
  pip install -r requirements.txt
  python manage.py migrate
  python manage.py runserver

Open: http://127.0.0.1:8000

Flask vs Django — Changed:
  app.py           → predictor/views.py
  @app.route('/')  → urls.py లో path()
  render_template  → render(request, template)
  jsonify({})      → JsonResponse({})
  request.get_json → json.loads(request.body)
  request.files    → request.FILES
  python app.py    → python manage.py runserver
