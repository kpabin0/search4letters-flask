# VSearch : A simple letter search tool

## search4letters-flask

A Flask web app that takes a phrase and a set of letters and returns which of those letters appear in the phrase. Each request is logged to MySQL, and a protected page displays the log.

Built while working through Head First Python (2nd ed.) and then extended with [list what you add, e.g. environment-based configuration, tests, password hashing].

### Features
- Search form and results page (Jinja2 templates)
- Request logging to MySQL on a background thread, with parameterized queries
- Session-based access control on /viewlog via a decorator
- Error handling for database connection, credential, and SQL failures

### Setup
1. pip install -r requirements.txt
2. Create the database: run schema.sql in MySQL and create a MySQL user for the app.
3. Set environment variables: FLASK_SECRET_KEY, DB_USER, DB_PASSWORD (optional: DB_HOST, DB_NAME).
4. python app.py, then open http://127.0.0.1:5000
### Known limitations
- /login sets a session flag without checking credentials (a tutorial simplification).
- /viewlog loads the whole table with no pagination.
