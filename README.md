# Election Result — FastAPI + PostgreSQL

A web application built for to display election result.
Displays and manages 2011 election results from Delta State polling units.

---

## Tech Stack

- **Backend:** Python, FastAPI
- **Database:** PostgreSQL
- **Frontend:** Static HTML + Fetch API
- **Server:** Uvicorn

---

## Project Structure

```
bincom_election/
├── venv/                  # Virtual environment (not pushed to GitHub)
├── static/
│   ├── index.html         # Homepage
│   ├── polling_unit.html  # Question 1 — Individual polling unit results
│   ├── lga_results.html   # Question 2 — Summed LGA results
│   └── store_results.html # Question 3 — Store new results
├── routers/
│   ├── __init__.py
│   ├── polling_units.py   # Polling unit endpoints
│   ├── lga.py             # LGA endpoints
│   └── results.py         # Store results endpoint
├── main.py                # FastAPI app entry point
├── database.py            # PostgreSQL connection
├── convert.py             # MySQL to PostgreSQL conversion script
├── bincom_test.sql        # Original MySQL dump (not pushed to GitHub)
├── bincom_test_pg.sql     # Converted PostgreSQL dump (not pushed to GitHub)
├── .env                   # Environment variables (not pushed to GitHub)
├── .gitignore
└── README.md
```

---

## Prerequisites

- Python 3.x
- PostgreSQL
- pip

---

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/bincom-election.git
cd bincom-election
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn psycopg2-binary python-dotenv
```

### 4. Set up the database

```bash
# Create the database
psql -U postgres -c "CREATE DATABASE bincom_test;"

# Import the converted SQL file
psql -U postgres -d bincom_test -f bincom_test_pg.sql
```

### 5. Create your `.env` file

```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/bincom_test
```

### 6. Run the server

```bash
uvicorn main:app --reload
```

### 7. Open in browser

```
http://localhost:8000
```

---

## API Endpoints

| Method | Endpoint                          | Description                             |
| ------ | --------------------------------- | --------------------------------------- |
| GET    | `/api/polling-units/`             | Get all polling units                   |
| GET    | `/api/polling-units/{id}/results` | Get results for a specific polling unit |
| GET    | `/api/lga/`                       | Get all LGAs                            |
| GET    | `/api/lga/{id}/results`           | Get summed results for an LGA           |
| POST   | `/api/results/store`              | Store new results for a polling unit    |

Full interactive API docs available at:

```
http://localhost:8000/docs
```

---

## Pages

| Page                 | URL                   | Description                                                   |
| -------------------- | --------------------- | ------------------------------------------------------------- |
| Homepage             | `/`                   | Links to all three pages                                      |
| Polling Unit Results | `/polling_unit.html`  | Select a polling unit and view party scores                   |
| LGA Summed Results   | `/lga_results.html`   | Select an LGA and view summed scores across all polling units |
| Store New Results    | `/store_results.html` | Submit new party results for a polling unit                   |

---

## Database Notes

- The provided `bincom_test.sql` file was in MySQL format
- A conversion script (`convert.py`) was written to convert it to PostgreSQL-compatible syntax
- Conversions handled:
  - Backticks replaced with double quotes
  - `AUTO_INCREMENT` replaced with `SERIAL`
  - `datetime` replaced with `TIMESTAMP`
  - `int(n)` replaced with `INTEGER`
  - Zero dates (`0000-00-00 00:00:00`) replaced with `NULL`
  - MySQL `SET` statements removed
  - `ENGINE`, `CHARSET`, `COLLATE` declarations removed
- Data only contains LGAs in **Delta State (state_id: 25)**
- Question 2 sums results manually from `announced_pu_results` — the `announced_lga_results` table is NOT used

---

## .gitignore

```
venv/
.env
__pycache__/
*.pyc
bincom_test.sql
bincom_test_pg.sql
```

---

## Deployment

Deployed on [Render](https://render.com) / [Railway](https://railway.app)

Live link: `https://your-deployed-app-url.com`

---

## Author

**Chisom Worlu**
Frontend Developer
Lagos, Nigeria

```

---

Also create your `.gitignore` file now so you don't accidentally push sensitive files:

### `.gitignore`
```

venv/
.env
**pycache**/
\*.pyc
bincom_test.sql
bincom_test_pg.sql
