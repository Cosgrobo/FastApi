from fastapi import FastAPI, Body, Path, Query, Request, HTTPException, Depends
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.responses import FileResponse
from pathlib import Path as FilePath
from pydantic import BaseModel, Field
from typing import Optional
from user_jwt import createToken, validateToken
from fastapi.security import HTTPBearer
from bd.database import Session, engine, Base
from models.movie import Movie as ModelMovie
from fastapi.encoders import jsonable_encoder

app = FastAPI(
    title='Aprendiendo FastAPi',
    description='Una api en los primeros pasos',
    version='0.0.1'
)

Base.metadata.create_all(bind=engine)

class User(BaseModel):
    email: str
    password: str

class Movie (BaseModel) :
    id: Optional[int] = None
    title: str 
    overview: str 
    year: int
    rating: float
    category: str

class BearerJWT(HTTPBearer):
    async def __call__(self, request: Request):
        auth = await super().__call__(request)
        data = validateToken (auth.credentials)
        if data['email'] != 'hdezroberto107@gmail.com':
            raise HTTPException(status_code=403, detail='Credenciales incorrectas')

movies = [
    {
        'id': 1,
        'title': 'El Padrino',
        'overview': "El padrino es una pelicula de 1972 dirigida por Francis Ford Copela...",
        'year': '1972',
        'rating': 9.2,
        'category': "Crimen"
    }

]

@app.post('/login', tags=['authentication'])
def login(user: User):
    if user.email == "hdezroberto107@gmail.com" and user.password == "123":
        token : str = createToken(user.dict())
        print(token)
        return JSONResponse(content=token)

@app.get("/", tags=['inicio'])
def read_root():
    return FileResponse(FilePath(__file__).parent / 'frontend' / 'index.html')

@app.get('/movies', tags=['Movies:'], dependencies=[Depends(BearerJWT())])
def get_movies():
    db = Session()
    data = db.query(ModelMovie).all()
    return JSONResponse(content=jsonable_encoder(data))

@app.get('/movies/{id}', tags=['Movies'], status_code=200)
def get_movie(id: int = Path(ge=1, le=100)):
    db = Session()
    data = db.query(ModelMovie).filter(ModelMovie.id == id).first()
    if not data:
        return JSONResponse(status_code=404, content={'message': 'Recurso no encontrado'})
    return JSONResponse(status_code=200, content=jsonable_encoder(data))
    # for item in movies:
    #     if item['id'] == id:
    #         return item
    # return []
@app.get('/movies/', tags=['Movies'])
def get_movies_by_category(category: str = Query(min_length=3, max_length=15)):
    return category

@app.post('/movies', tags=['Movies'], status_code=201)
def create_movie( movie: Movie):
    db = Session()
    newMovie = ModelMovie(**movie.dict())
    db.add (newMovie)
    db.commit()
    # movies.append(movie)
    # print(movies)
    return JSONResponse(status_code=201, content={'message': 'Se ha cargado una nueva película exitosamente', 'movie': [movie.dict() for m in movies]})
#     category: str = Body()
# ):
#     movies. append({
#     "id": id,
#     "title": title,
#     "overview": overview,
#     "year": year,
#     "rating": rating,
#     "category": category
# })
#     print(movies)
#     return title

@app.put('/movies/{id}', tags=['Movies'], status_code=200)
def update_movie(id: int, movie: Movie):
    db = Session()
    data = db.query(ModelMovie).filter(ModelMovie.id == id).first()
    if not data:
        return JSONResponse(status_code=404, content={'message': 'Recurso no encontrado'})
    
    data.title = movie.title
    data.overview = movie.overview
    data.year = movie.year
    data.rating = movie.rating
    data.category = movie.category
    
    db.commit()
    return JSONResponse(status_code=200, content={'message': 'Se ha modificado la película'})
@app.delete('/movies/{id}', tags=['Movies'], status_code=200)
def delete_movie(id: int):
    db = Session()
    data = db.query(ModelMovie).filter(ModelMovie.id == id).first()
    if not data:
        return JSONResponse(status_code=404, content={'message': 'Recurso no encontrado'})
    
    db.delete(data)
    db.commit()
    return JSONResponse(status_code=200, content={'message': 'Se ha eliminado la película'})
