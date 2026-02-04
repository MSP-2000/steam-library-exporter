# Steam Library Exporter 🎮

Простая утилита на Python для экспорта списка игр из вашей библиотеки Steam в текстовый файл.

## Возможности

-  Получение полного списка игр из библиотеки Steam
-  Отображение времени, проведённого в каждой игре
-  Статистика по библиотеке (всего игр, общее время)
-  Сохранение в удобный текстовый файл
-  Кросс-платформенность (Windows, macOS, Linux)

## Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/ВАШ_ЮЗЕРНЕЙМ/steam-library-exporter.git
cd steam-library-exporter
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

## Использование

1. Получите Steam API ключ на https://steamcommunity.com/dev/apikey
2. Найдите ваш Steam ID на https://steamid.io/
3. Запустите программу:
```bash
python SteamLib.py
```

4. Введите запрашиваемые данные
5. Файл сохранится на рабочем столе в папке `Steam_Library_Data`

## Требования

- Python 3.6+
- requests

## Примечание

Убедитесь, что настройки приватности вашего Steam профиля позволяют просматривать библиотеку игр.