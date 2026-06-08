from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from templating.jinja_template import templates
import datetime

app = FastAPI(title="Library API")


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    features = [
        "Поиск книг по названию и автору",
        "Добавление книг в избранное",
        "Оценка и отзывы на книги",
        "Рекомендации по чтению"
    ]

    context = {
        "request": request,
        "year": datetime.datetime.now().year,
        "features": features,
        "surname": "Иванов"  # замените на свою фамилию
    }

    return templates.TemplateResponse("home.html", context)


@app.get("/old-root", include_in_schema=False)
async def old_root():
    return {"message": "Этот путь скрыт из документации"}


# Дополнительно: проверка работоспособности OpenAPI
@app.get("/health")
async def health():
    return {"status": "ok"}