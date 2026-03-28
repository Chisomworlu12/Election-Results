from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routers import polling_units, lga, results

app = FastAPI(title="Bincom Election API")

app.include_router(polling_units.router)
app.include_router(lga.router)
app.include_router(results.router)

app.mount("/", StaticFiles(directory="static", html=True), name="static")