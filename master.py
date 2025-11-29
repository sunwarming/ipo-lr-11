# Николай Козик
# Лабораторная работа 11: Парсинг цитат и генерация HTML

import requests
from bs4 import BeautifulSoup
import json
import os

def create_data_folder():
    """Создает папку data если она не существует"""
    if not os.path.exists('data'):
        os.makedirs('data')

def scrape_quotes():
    """Парсит цитаты с сайта quotes.toscrape.com"""
    print("Начинаем парсинг цитат с quotes.toscrape.com...")
    
    quotes_data = []
    page = 1
    
    while True:
        url = f"https://quotes.toscrape.com/page/{page}/"
        response = requests.get(url)
        
        if response.status_code != 200:
            break
            
        soup = BeautifulSoup(response.text, 'html.parser')
        quotes = soup.find_all('div', class_='quote')
        
        if not quotes:
            break
            
        for quote in quotes:
            text = quote.find('span', class_='text').get_text()
            author = quote.find('small', class_='author').get_text()
            
            quotes_data.append({
                'quote': text,
                'author': author
            })
            
            # Вывод на экран
            print(f"{len(quotes_data)}. Quote: {text[:80]}...; Author: {author}")
        
        page += 1
    
    print(f"\nУспешно собрано {len(quotes_data)} цитат!")
    return quotes_data

def save_to_json(quotes_data):
    """Сохраняет данные в JSON файл"""
    with open('data/data.json', 'w', encoding='utf-8') as f:
        json.dump(quotes_data, f, ensure_ascii=False, indent=2)
    print("Данные сохранены в data/data.json")

def generate_html(quotes_data):
    """Генерирует HTML страницу с цитатами"""
    html_content = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Цитаты великих людей</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #2c3e50, #34495e);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            margin: 0;
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        }
        
        .header p {
            margin: 10px 0 0 0;
            opacity: 0.9;
        }
        
        .table-container {
            padding: 20px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        
        th {
            background: linear-gradient(135deg, #3498db, #2980b9);
            color: white;
            padding: 15px;
            text-align: left;
            font-size: 1.1em;
            border: none;
        }
        
        td {
            padding: 15px;
            border-bottom: 1px solid #ecf0f1;
            vertical-align: top;
        }
        
        tr:nth-child(even) {
            background-color: #f8f9fa;
        }
        
        tr:hover {
            background-color: #e8f4f8;
            transform: translateY(-2px);
            transition: all 0.3s ease;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        
        .quote-text {
            font-style: italic;
            color: #2c3e50;
            font-size: 1.1em;
            line-height: 1.4;
        }
        
        .author {
            font-weight: bold;
            color: #e74c3c;
        }
        
        .footer {
            text-align: center;
            padding: 20px;
            background: #34495e;
            color: white;
        }
        
        .source-link {
            color: #3498db;
            text-decoration: none;
            font-weight: bold;
        }
        
        .source-link:hover {
            text-decoration: underline;
        }
        
        .stats {
            background: #27ae60;
            color: white;
            padding: 10px;
            text-align: center;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>💬 Мудрые цитаты</h1>
            <p>Коллекция вдохновляющих высказываний великих людей</p>
        </div>
        
        <div class="stats">
            Всего цитат: """ + str(len(quotes_data)) + """
        </div>
        
        <div class="table-container">
            <table>
                <thead>
                    <tr>
                        <th width="5%">#</th>
                        <th width="65%">Цитата</th>
                        <th width="30%">Автор</th>
                    </tr>
                </thead>
                <tbody>
"""
    
    # Добавляем строки с цитатами
    for i, quote_data in enumerate(quotes_data, 1):
        html_content += f"""
                    <tr>
                        <td><strong>{i}</strong></td>
                        <td class="quote-text">"{quote_data['quote']}"</td>
                        <td class="author">{quote_data['author']}</td>
                    </tr>
"""
    
    html_content += """
                </tbody>
            </table>
        </div>
        
        <div class="footer">
            <p>Данные получены с: 
                <a href="https://quotes.toscrape.com" class="source-link" target="_blank">
                    Quotes to Scrape
                </a>
            </p>
            <p>Сгенерировано программой парсинга</p>
        </div>
    </div>
</body>
</html>
"""
    
    with open('data/index.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    print("HTML страница сгенерирована: data/index.html")

def main():
    """Основная функция программы"""
    print("=" * 60)
    print("ЛАБОРАТОРНАЯ РАБОТА 11: ПАРСИНГ ЦИТАТ")
    print("=" * 60)
    
    # Создаем папку для данных
    create_data_folder()
    
    # Парсим цитаты
    quotes_data = scrape_quotes()
    
    if not quotes_data:
        print(" Не удалось собрать цитаты. Проверьте подключение к интернету.")
        return
    
    # Сохраняем в JSON
    save_to_json(quotes_data)
    
    # Генерируем HTML
    generate_html(quotes_data)
    
    print("\n" + "=" * 60)
    print("ВСЕ ЗАДАНИЯ ВЫПОЛНЕНЫ!")
    print("Собрано цитат:", len(quotes_data))
    print("Создан файл: data/data.json")
    print("Создан файл: data/index.html")
    print("=" * 60)

if __name__ == "__main__":
    main()