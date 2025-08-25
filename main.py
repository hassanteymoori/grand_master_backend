from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings
from db.database import Base, engine
from api import auth_routes, user_routes

app = FastAPI(
    title='grant spider backend api',
    description='this will be the backend api for the grant spider project',
    version='1.0',
    docs_url='/docs',
    redoc_url='/redoc',
)
app.add_middleware(
    # this will allow our api to be used from diff origin
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=['*'], # 'GET', 'POST', '...'
    allow_headers=['*'],
    #TODO: for production we have to limit this a bit
)

Base.metadata.create_all(bind=engine)
app.include_router(auth_routes.router, prefix=settings.API_PREFIX)
app.include_router(user_routes.router, prefix=settings.API_PREFIX)

if __name__ == '__main__':
    # uvicorn web-server
    import uvicorn
    uvicorn.run(
        app='main:app',
        host='0.0.0.0',
        port=8000,
        reload=True,
    )
