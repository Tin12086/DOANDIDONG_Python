from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from users import router as users_router
from iphones import router as iphones_router
import os

app = FastAPI(title="Mobile Shop API")

# Router
app.include_router(users_router)
app.include_router(iphones_router)

# Static images
BASE_DIR = os.path.dirname(__file__)
app.mount(
    "/assets",
    StaticFiles(directory=os.path.join(BASE_DIR, "assets")),
    name="assets"
)
