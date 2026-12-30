# Django Portal: News Dashboard & Resume Builder

## Features
- Responsive public landing page
- Registration, login and logout using Django authentication
- Registration validation: required fields, unique username/email, password confirmation and Django password validators
- Login validation and protected dashboard
- Dashboard with live RSS news and Google Trends India feed (network availability permitting)
- Public Cricket page with current match scores and full scorecards from Sportscore, plus cricket headlines
- Resume builder with two layouts, live preview, and browser Print / Save as PDF

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```
Open http://127.0.0.1:8000/

## Notes
- No external news API key is required. RSS feeds are fetched server-side; a friendly fallback appears if feeds are unavailable.
- PDF generation uses the browser's Print > Save as PDF function, avoiding a server-side PDF dependency.
- Set `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=False` in production. Configure `ALLOWED_HOSTS`, HTTPS, a production database, email verification, rate limiting and secure cookies before deployment.
