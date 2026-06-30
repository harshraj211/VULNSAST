from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from .banner import WARNING_BANNER
from .db import init_db
from .routes import auth, products, cart, users, admin, contact, upload, search, blog, debug
from . import config

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
app = FastAPI(debug=True, title="VulnShop")
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.ALLOW_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def root():
    return {"warning": WARNING_BANNER, "app": "VulnShop"}

@app.exception_handler(Exception)
async def verbose_exception_handler(request, exc):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: verbose stack traces enabled for scanner testing.
    import traceback
    return JSONResponse(status_code=500, content={"warning": WARNING_BANNER, "error": str(exc), "trace": traceback.format_exc()})

for router in [auth.router, products.router, cart.router, users.router, admin.router, contact.router, upload.router, search.router, blog.router, debug.router]:
    app.include_router(router)
