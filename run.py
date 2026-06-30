import json
from fastapi import FastAPI, status, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.encoders import jsonable_encoder
from schemas import UserQuery

app = FastAPI()

@app.post("/api/query")
def recieve_query(query: UserQuery):
    return JSONResponse(
        content=jsonable_encoder(query.model_dump()), 
        status_code=status.HTTP_200_OK
        )

@app.exception_handler(RequestValidationError)
def handle_ValidationError(request: Request, error: RequestValidationError):
    detail = error.errors()[0].get("msg")
    return JSONResponse(
        content={"detail": detail}, 
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT
        )