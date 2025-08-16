# 🚀 Скрипт автоматического обновления сайта

Этот скрипт автоматически обновляет сайт https://sushiback.onrender.com/orders каждые 10 минут.

## 📋 Требования

- Python 3.7 или выше
- Доступ к интернету

## 🚀 Быстрый запуск

### Вариант 1: Через BAT файл (Windows)
1. Дважды кликните на `start_updater.bat`
2. Скрипт автоматически установит зависимости и запустится

### Вариант 2: Через PowerShell
1. Правый клик на `start_updater.ps1` → "Запустить с помощью PowerShell"
2. Или откройте PowerShell и выполните: `.\start_updater.ps1`

### Вариант 3: Через командную строку
```bash
# Установка зависимостей
pip install -r requirements.txt

# Запуск скрипта
python updater.py
```

## ⚙️ Настройка

### Изменение интервала обновления
Откройте `updater.py` и измените значение `UPDATE_INTERVAL`:
```python
# Интервал обновления в секундах (10 минут = 600 секунд)
UPDATE_INTERVAL = 600  # Измените на нужное значение
```

### Изменение URL
```python
# URL для обновления
TARGET_URL = "https://sushiback.onrender.com/orders"  # Измените на нужный URL
```

## 📊 Логирование

Скрипт ведет подробные логи:
- В консоли (в реальном времени)
- В файле `updater.log` (сохраняется между запусками)

## 🛑 Остановка скрипта

- Нажмите `Ctrl+C` в консоли
- Или закройте окно консоли

## 🔄 Автозапуск при старте Windows

### Способ 1: Через планировщик задач
1. Нажмите `Win + R`, введите `taskschd.msc`
2. "Создать задачу" → "Триггеры" → "При запуске компьютера"
3. "Действия" → "Запустить программу" → путь к `start_updater.bat`

### Способ 2: Через папку автозагрузки
1. Нажмите `Win + R`, введите `shell:startup`
2. Скопируйте `start_updater.bat` в эту папку

### Способ 3: Через реестр
1. Нажмите `Win + R`, введите `regedit`
2. Перейдите в `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run`
3. Создайте новый строковый параметр с путем к `start_updater.bat`

## 🌐 Развертывание на сервере

### VPS/Хостинг
```bash
# Загрузите файлы на сервер
scp updater.py requirements.txt user@your-server:/path/to/folder

# Подключитесь к серверу
ssh user@your-server

# Установите зависимости
pip install -r requirements.txt

# Запустите в фоне
nohup python updater.py > updater.log 2>&1 &

# Или через screen
screen -S updater
python updater.py
# Ctrl+A, D для отключения от screen
```

### Облачные платформы

#### Heroku
1. Создайте `Procfile`:
```
worker: python updater.py
```

2. Разверните:
```bash
heroku create your-app-name
git push heroku main
```

#### Railway
1. Загрузите файлы в репозиторий
2. Подключите к Railway
3. Установите переменную окружения `PYTHON_VERSION=3.9`

#### Render
1. Создайте `render.yaml`:
```yaml
services:
  - type: worker
    name: site-updater
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python updater.py
```

## 🚨 Устранение неполадок

### Ошибка "Python не найден"
- Установите Python с https://python.org
- Добавьте Python в PATH

### Ошибка "ModuleNotFoundError: No module named 'requests'"
- Выполните: `pip install -r requirements.txt`

### Скрипт останавливается
- Проверьте логи в `updater.log`
- Убедитесь в стабильности интернет-соединения

## 📈 Мониторинг

Скрипт автоматически:
- Считает количество успешных обновлений
- Обрабатывает ошибки
- Увеличивает интервал при множественных ошибках
- Ведет подробные логи

## 🔒 Безопасность

- Скрипт только читает сайт (GET запросы)
- Не передает никаких данных
- Логи не содержат конфиденциальной информации

## 📞 Поддержка

При возникновении проблем:
1. Проверьте логи в `updater.log`
2. Убедитесь в доступности интернета
3. Проверьте, что сайт https://sushiback.onrender.com/orders доступен
