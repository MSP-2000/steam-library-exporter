import requests
import json
import os
import sys
from datetime import datetime
import platform
import subprocess

def get_steam_games(steam_id, api_key):
    """
    Получает список игр из библиотеки Steam
    """
    url = f"http://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/"
    params = {
        'key': api_key,
        'steamid': steam_id,
        'format': 'json',
        'include_appinfo': True,
        'include_played_free_games': True
    }
    
    try:
        print("Подключаюсь к Steam API...")
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        if 'response' in data and 'games' in data['response']:
            return data['response']['games']
        else:
            print("Ошибка: не удалось получить список игр. Проверьте настройки приватности профиля Steam.")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при подключении к Steam API: {e}")
        return None

def format_playtime(minutes):
    """
    Конвертирует минуты в читаемый формат
    """
    if minutes == 0:
        return "0 часов"
    
    hours = minutes / 60
    
    if hours < 1:
        return f"{minutes} минут"
    elif hours < 100:
        return f"{hours:.1f} часов"
    else:
        return f"{hours:.0f} часов"

def save_games_to_file(games, output_folder):
    """
    Сохраняет список игр в текстовый файл
    """
    # Создаем папку если её нет
    os.makedirs(output_folder, exist_ok=True)
    
    # Генерируем имя файла с датой и временем
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"Steam_Library_{timestamp}.txt"
    filepath = os.path.join(output_folder, filename)
    
    # Сортируем игры по времени игры (по убыванию)
    sorted_games = sorted(games, key=lambda x: x.get('playtime_forever', 0), reverse=True)
    
    # Подсчитываем статистику
    total_games = len(games)
    total_playtime = sum(game.get('playtime_forever', 0) for game in games)
    played_games = sum(1 for game in games if game.get('playtime_forever', 0) > 0)
    
    # Записываем в файл
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("БИБЛИОТЕКА STEAM\n")
        f.write(f"Дата создания: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}\n")
        f.write("=" * 70 + "\n\n")
        
        f.write(f"Всего игр: {total_games}\n")
        f.write(f"Игр с наигранным временем: {played_games}\n")
        f.write(f"Общее время в играх: {format_playtime(total_playtime)}\n")
        f.write("\n" + "=" * 70 + "\n\n")
        
        for i, game in enumerate(sorted_games, 1):
            game_name = game.get('name', 'Неизвестная игра')
            playtime = game.get('playtime_forever', 0)
            
            f.write(f"{i}. {game_name}\n")
            f.write(f"   Время игры: {format_playtime(playtime)}\n")
            f.write(f"   App ID: {game.get('appid', 'N/A')}\n")
            f.write("\n")
    
    print(f"\n✓ Данные сохранены в файл: {filename}")
    print(f"✓ Всего игр: {total_games}")
    print(f"✓ Общее время: {format_playtime(total_playtime)}")
    
    return filepath

def open_folder(folder_path):
    """
    Открывает папку в проводнике
    """
    try:
        system = platform.system()
        
        if system == "Windows":
            os.startfile(folder_path)
        elif system == "Darwin":  # macOS
            subprocess.run(["open", folder_path])
        else:  # Linux
            subprocess.run(["xdg-open", folder_path])
            
        print(f"\n✓ Папка открыта: {folder_path}")
    except Exception as e:
        print(f"\nНе удалось открыть папку автоматически: {e}")
        print(f"Папка находится здесь: {folder_path}")

def main():
    print("=" * 70)
    print("ИЗВЛЕЧЕНИЕ БИБЛИОТЕКИ STEAM")
    print("=" * 70)
    print()
    
    # Запрашиваем данные у пользователя
    print("Для работы программы нужны:")
    print("1. Steam ID (17 цифр, например: 76561198012345678)")
    print("   Можно найти на https://steamid.io/")
    print("2. Steam API ключ")
    print("   Получить бесплатно: https://steamcommunity.com/dev/apikey")
    print()
    
    steam_id = input("Введите ваш Steam ID: ").strip()
    api_key = input("Введите ваш API ключ: ").strip()
    
    if not steam_id or not api_key:
        print("\n❌ Ошибка: необходимо ввести и Steam ID, и API ключ")
        return
    
    # Получаем игры
    games = get_steam_games(steam_id, api_key)
    
    if games is None:
        print("\n❌ Не удалось получить данные")
        return
    
    if len(games) == 0:
        print("\n⚠ Библиотека пуста или профиль приватный")
        return
    
    print(f"\n✓ Найдено игр: {len(games)}")
    
    # Определяем папку для сохранения
    output_folder = os.path.join(os.path.expanduser("~"), "Desktop", "Steam_Library_Data")
    
    # Сохраняем в файл
    filepath = save_games_to_file(games, output_folder)
    
    # Открываем папку
    open_folder(output_folder)
    
    print("\n" + "=" * 70)
    print("Готово!")
    print("=" * 70)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем")
    except Exception as e:
        print(f"\n❌ Произошла ошибка: {e}")
        import traceback
        traceback.print_exc()
    
    input("\nНажмите Enter для выхода...")