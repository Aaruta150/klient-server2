import requests # Імпортую бібліотеку 

# АРІ JSONPlaceholder (користувачі)
BASE_URL = "https://jsonplaceholder.typicode.com/users"

# Створення конфігурації та виконання запиту
headers = {
    "Accept": "application/json" # Кажемо серверу, що хочемо дані у форматі JSON
}

# Виконуємо виклик запиту 
print(f"Надсилаю запит до: {BASE_URL}")
response = requests.get(BASE_URL, headers=headers, timeout=5)

# Перевірка успішності запиту 
# Якщо статус від 200 до 299 — запит успішний
if response.ok: 
    print("Запит успішний!")
    
    # Отримання тіла відповіді 
    # Перетворюємо JSON-текст у зручний список об'єктів
    users_data = response.json()
    
    # Виведення компонентів відповіді 
    print(f"Статус код: {response.status_code}")
    print(f"Тип контенту: {response.headers.get('Content-Type')}")
    
    # Обробка та виведення конкретних даних
    # Виведимо імена користувачів
    print("\nСписок імен користувачів (фільтрація):")
    
    names_list = [user['name'] for user in users_data]
    
    for name in names_list:
        print(f"• {name}")

else:
    print(f"Помилка запиту! Статус: {response.status_code}")

    # Створюємо словник з даними нового користувача
new_user = {
    "name": "Оксана Програміст",
    "username": "oksana_python",
    "email": "oksana@example.com",
    "phone": "380-123-456",
    "website": "my-portfolio.com"
}

print("\n>>> Відправка POST-запиту для створення користувача...")

# Виконуємо запит
# json=new_user автоматично перетворює словник у формат JSON 
# та додає заголовок 'Content-Type: application/json'
post_response = requests.post(
    "https://jsonplaceholder.typicode.com/users", 
    json=new_user,
    headers={"Accept": "application/json"}
)

# ПЕРЕВІРКА РЕЗУЛЬТАТУ
if post_response.status_code == 201:
    print("Статус: 201 (Created) — Успішно створено!")
    
    # Сервер повертає нам той самий об'єкт, але вже з присвоєним ID
    created_data = post_response.json()
    print(f"Сервер присвоїв новому користувачу ID: {created_data['id']}")
    print("Повна відповідь сервера:", created_data)
else:
    print(f"Помилка! Код статусу: {post_response.status_code}")

# Формуємо URL для конкретного ресурсу
# Ми хочемо видалити користувача з ID = 1
user_id = 1
delete_url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

print(f"\n>>> Відправка DELETE-запиту для видалення користувача з ID: {user_id}...")

# 2. Виконання запиту
delete_response = requests.delete(delete_url)

# 3. Аналіз відповіді сервера
if delete_response.status_code == 200 or delete_response.status_code == 204:
    print(f"Статус: {delete_response.status_code} (OK/No Content)")
    print("Ресурс успішно видалено!")
else:
    print(f"Помилка видалення. Код статусу: {delete_response.status_code}")

# Формування даних для CSV файлу
# Створюємо рядок-заголовок
csv_content = "ID;Name;Email;City\n"

# Цикл для додавання кожного користувача в таблицю
for user in users_data:
    row = f"{user['id']};{user['name']};{user['email']};{user['address']['city']}\n"
    csv_content += row

# Запис у файл з кодуванням для Excel
with open("api_report.csv", "w", encoding="utf-8-sig") as file:
    file.write(csv_content)

print("Файл 'api_report.csv' успішно створено!")