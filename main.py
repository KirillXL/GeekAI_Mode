# main.py
from app_factory import create_app

# Создаём приложение через фабрику
app = create_app()

if __name__ == "__main__":
    # Запуск сервера
    app.run(debug=True)
