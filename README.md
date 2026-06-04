# UniFi Captive Portal

This is a small captive portal for UniFi WiFi. The idea is simple. Someone connects
to the guest network, UniFi pushes them to this page, they type in their email, and
once we save it we tell the UniFi controller to let them online.

It is a Flask app with a MySQL database behind it. The pages are normal server rendered
templates styled with Tailwind, and there is a tiny bit of Alpine.js so the button shows
a connecting state while the form submits.

# The flow


Guest joins the WiFi
   then UniFi redirects them here, their MAC is in the URL
   then they enter their email
   then we save it to MySQL
   then we call the UniFi API to authorize that MAC
   then they land on the success page and the internet works


When UniFi does the redirect it tacks the device MAC onto the URL, like
the id and ap values in the query string. We read those, drop them into a hidden field
on the form, and send them back when the user submits.

# What is in the box

Flask, set up with an app factory and one blueprint.
MySQL through SQLAlchemy, with migrations handled by Flask Migrate and Alembic.
Tailwind and Alpine, both straight off the CDN.
Docker Compose to run the app and the database together.

# Getting it running

All you need is Docker.

```bash
cp .env.example .env
docker-compose up --build
```

That brings up the portal on http://localhost:8080.

One thing to remember on a fresh start. The database is empty, so the guests table
does not exist yet. Run the migration once to create it.

```bash
docker-compose exec web flask db upgrade
```

After that you are good. Open the page, put in an email, and you should hit the success
screen.


# Mock mode

By default MOCK_UNIFI is true. In this mode the app does not reach out to a real
controller. It just logs that it authorized the MAC and carries on, which means you
can walk through the whole thing without a UniFi controller sitting in front of you.

When you want to talk to a real one, set MOCK_UNIFI to false and fill in the UNIFI
values.

A heads up on the UniFi call. It uses the classic controller login, first the login
endpoint and then the stamgr command. 

# Environment variables

Everything lives in .env. See .env.example. Quick rundown:

SECRET_KEY: Flask secret, change it before using this for real.
DATABASE_URL: MySQL connection string.
UNIFI_URL: controller address, for example https://192.168.1.1:8443.
UNIFI_USERNAME and UNIFI_PASSWORD: controller login.
UNIFI_SITE: usually default.
MOCK_UNIFI: true to skip the real API, false to actually call it.
FLASK_DEBUG: true while developing.

# Routes

GET / : the login page.
POST /authenticate : takes the email and MAC, saves the guest, authorizes them.
GET /success : shown once they are through.
GET /admin : a plain table of every email collected so far.

# Database

There is one table, guests, with these columns:

id, email, mac_address, ap_mac, ip_address, user_agent, session_minutes, authorized_at.

