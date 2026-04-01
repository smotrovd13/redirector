from httpx import codes
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException

def exception(_, exc: HTTPException) -> JSONResponse:
  errors = {
    403: "Доступ запрещен",
    404: "Запись не найдена",
    400: "Некорректный запрос",
    409: "Запись уже существует",
    500: "Внутренняя ошибка сервера",
    422: "Введены некорректные данные",
    402: "Недостаточно средств на счете",
  }

  headers = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "*",
    "Access-Control-Allow-Headers": "*",
    "Access-Control-Allow-Credentials": "true"
  }

  code = codes(
    exc.status_code
  )

  print(exc.detail)

  if exc.detail != code.phrase:
    detail = exc.detail
  elif exc.detail == code.phrase:
    detail = errors.get(
      exc.status_code, exc.detail
    )

  if exc.status_code == 422:
    detail = errors.get(422)

  return JSONResponse(
    headers=headers,
    content=dict(detail=detail),
    status_code=exc.status_code,
  )