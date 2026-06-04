# UKI School — Student Registration

Flask + MySQL student registration app, ready to deploy on Railway in one click.

---

## Repo Structure

```
uki-school/
├── app.py                 ← Flask app (API + serves frontend)
├── requirements.txt       ← Python dependencies
├── Procfile               ← Railway start command
├── railway.toml           ← Railway config
├── templates/
│   └── index.html         ← Registration form
├── static/
│   ├── style.css
│   └── main.js
└── .gitignore
```

---

## Deploy to Railway (Step by Step)

### 1. Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR-USERNAME/uki-school.git
git branch -M main
git push -u origin main
```

### 2. Create Railway Project

1. Go to [railway.app](https://railway.app) and log in
2. Click **New Project** → **Deploy from GitHub Repo**
3. Select your `uki-school` repository
4. Railway detects the `Procfile` and deploys automatically

### 3. Add MySQL Database

1. Inside your Railway project click **+ New** → **Database** → **MySQL**
2. Railway auto-injects these environment variables into your app:
   - `MYSQLHOST`
   - `MYSQLUSER`
   - `MYSQLPASSWORD`
   - `MYSQLPORT`

The `app.py` already reads these via `os.environ.get(...)` so **no code changes needed**.

### 4. Visit Your App

Railway gives you a public URL like `https://uki-school.up.railway.app`.  
Open it — the registration form loads and submits directly to `/submit`.

---

## Local Development

```bash
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000` in your browser.

Local MySQL credentials are set as defaults in `app.py`:
```
HOST     = localhost
USER     = root
PASSWORD = root123
PORT     = 3306
```

---

## Database

- **Database:** `uki_school` (auto-created on first run)
- **Table:** `check1`

| Column | Type         | Notes                  |
|--------|--------------|------------------------|
| id     | INT          | Auto increment, PK     |
| name   | VARCHAR(255) | Required               |
| age    | INT          | Required               |
| gmail  | VARCHAR(255) | Required, unique       |

---

## API

| Method | Route     | Description           |
|--------|-----------|-----------------------|
| GET    | `/`       | Serves the HTML form  |
| POST   | `/submit` | Register a student    |

**POST `/submit` — Request body:**
```json
{ "name": "Amal Perera", "age": 14, "gmail": "amal@gmail.com" }
```

**Responses:**
- `201` — Registered successfully
- `400` — Missing fields
- `409` — Gmail already registered
- `500` — Server error
