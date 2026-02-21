import os
import requests
import json

# === НАСТРОЙКИ ===
API_KEY = os.getenv("VT_API_KEY", "your_api_key_here")
FILE_HASH = "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"


# === ФУНКЦИЯ ЗАПРОСА ===
def get_file_report(api_key, file_hash):
    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
    """
    Отправляет GET-запрос к VirusTotal API для получения отчёта по файлу.
    Возвращает JSON-ответ или None в случае ошибки.
    """
    headers = {
        "x-apikey": api_key
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Проверка на HTTP ошибки
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении запроса: {e}")
        return None


if __name__ == "__main__":
    print(f"🔍 Запрашиваем информацию о файле с хэшем: {FILE_HASH}")

    if API_KEY == "your_api_key_here" or not API_KEY:
        print("❌ Ошибка: не задан API-ключ.")
        print("👉 Укажите ключ в переменной окружения VT_API_KEY или замените значение в коде.")
        exit(1)

    result = get_file_report(API_KEY, FILE_HASH)

    if result:
        # Сохраняем JSON в файл
        with open("example_response.json", "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print("✅ Ответ сохранён в файл example_response.json")

        # Выводим в консоль первые 500 символов для ознакомления
        print("\n📋 Содержимое ответа (первые 500 символов):")
        print(json.dumps(result, indent=2, ensure_ascii=False)[:500])
    else:
        print("❌ Не удалось получить данные от API.")
