from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from fastapi import FastAPI
from app.db.base import Base
from app.db.session import engine
from app.api.routes import auth, user

Base.metadata.create_all(bind=engine)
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


app.include_router(auth.router, prefix=settings.API_PREFIX)
app.include_router(user.router, prefix=settings.API_PREFIX)

if __name__ == '__main__':
    # uvicorn web-server
    import uvicorn
    uvicorn.run(
        app='app.main:app',
        host='localhost',
        port=8000,
        reload=True,
    )
