FROM python:3.10-slim

# Встановлюємо робочу директорію
WORKDIR /app

# Копіюємо файл вимог і встановлюємо бібліотеки
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо весь проект
COPY . .

# Команда запуску (буде перевизначена в docker-compose, але це стандарт)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]