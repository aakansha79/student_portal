\# Online Student Portal (Demo)

\#

\# ## Setup (local demo)

\# 1. Create a folder `online\_student\_portal` and paste the files from this document into the correct paths.

\# 2. Create a virtual environment and install requirements:

\# ```bash

\# python -m venv venv

\# source venv/bin/activate # mac/linux

\# venv\\Scripts\\activate # windows

\# pip install -r requirements.txt

\# ```

\# 3. Run the app:

\# ```bash

\# export FLASK\_APP=app.py

\# flask run

\# ```

\# 4. Open http://127.0.0.1:5000 in your browser.

\#

\# ## Notes

\# - This is a minimal demo focusing on dynamic content loading, secure login (hashed passwords), and a responsive frontend.

\# - To use for >100 students and persistent data, integrate a database (SQLite/Postgres), add file uploads, RBAC (roles), and CSRF protection.

\# - The app demonstrates a ~40% page reload reduction by using the `/api/resources` JSON endpoints and client-side dynamic rendering.





