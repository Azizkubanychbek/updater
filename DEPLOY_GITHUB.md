# 🚀 Развертывание через GitHub на Render

## 📋 Что нужно сделать:

### 1. Создать GitHub репозиторий

1. Перейдите на [github.com](https://github.com)
2. Нажмите "New repository" (зеленая кнопка)
3. Введите название: `site-updater` (или любое другое)
4. Выберите "Public" (публичный)
5. НЕ ставьте галочки на README, .gitignore, license
6. Нажмите "Create repository"

### 2. Загрузить файлы в GitHub

#### Способ 1: Через GitHub Desktop (рекомендую)
1. Скачайте [GitHub Desktop](https://desktop.github.com/)
2. Установите и войдите в аккаунт
3. Нажмите "Clone a repository from the Internet"
4. Выберите ваш репозиторий
5. Скопируйте все файлы из папки `updater` в папку репозитория
6. В GitHub Desktop напишите commit message: "Initial commit"
7. Нажмите "Commit to main"
8. Нажмите "Push origin"

#### Способ 2: Через командную строку
```bash
# Клонируйте репозиторий
git clone https://github.com/YOUR_USERNAME/site-updater.git
cd site-updater

# Скопируйте все файлы из папки updater
# (копируйте вручную все файлы)

# Добавьте файлы в Git
git add .

# Сделайте коммит
git commit -m "Initial commit"

# Отправьте на GitHub
git push origin main
```

#### Способ 3: Через веб-интерфейс GitHub
1. В репозитории нажмите "Add file" → "Upload files"
2. Перетащите все файлы из папки `updater`
3. Напишите commit message: "Initial commit"
4. Нажмите "Commit changes"

### 3. Подключить к Render

1. Перейдите на [render.com](https://render.com)
2. Войдите в аккаунт
3. Нажмите "New" → "Web Service"
4. Подключите ваш GitHub репозиторий:
   - Нажмите "Connect account" если GitHub не подключен
   - Выберите репозиторий `site-updater`
5. Настройте сервис:
   - **Name**: `site-updater` (или любое другое)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python updater.py`
6. Нажмите "Create Web Service"

### 4. Проверить работу

1. Render автоматически начнет сборку
2. В логах вы увидите процесс установки зависимостей
3. После успешной сборки сервис запустится
4. Скрипт будет работать 24/7 и обновлять сайт каждые 10 минут

## 🔧 Важные моменты:

### Файлы, которые должны быть в репозитории:
- ✅ `updater.py` - основной скрипт
- ✅ `requirements.txt` - зависимости
- ✅ `render.yaml` - конфигурация Render
- ✅ `.gitignore` - исключения для Git
- ✅ `README.md` - документация

### Файлы, которые НЕ нужны в репозитории:
- ❌ `start_updater.bat` - только для Windows
- ❌ `start_updater.ps1` - только для Windows
- ❌ `setup_autostart.bat` - только для Windows
- ❌ `test_connection.py` - только для тестирования
- ❌ `Dockerfile` - не нужен для Render
- ❌ `Procfile` - только для Heroku

## 🚨 Возможные проблемы:

### 1. Ошибка "Build failed"
- Проверьте, что `requirements.txt` содержит правильные зависимости
- Убедитесь, что `updater.py` не содержит синтаксических ошибок

### 2. Сервис не запускается
- Проверьте логи в Render
- Убедитесь, что `startCommand` указан правильно

### 3. Скрипт останавливается
- Render может перезапускать сервис при ошибках
- Проверьте логи на наличие ошибок

## 💡 Альтернативы Render:

### Railway (тоже бесплатно):
1. Зайдите на [railway.app](https://railway.app)
2. Подключите GitHub репозиторий
3. Автоматически определит Python проект
4. Запустит без дополнительной настройки

### Heroku (платно):
1. Установите [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
2. Создайте приложение: `heroku create your-app-name`
3. Отправьте код: `git push heroku main`

## 🎯 Результат:

После настройки ваш скрипт будет:
- ✅ Работать 24/7 на Render
- ✅ Автоматически обновляться при изменении кода на GitHub
- ✅ Обновлять сайт каждые 10 минут
- ✅ Вести логи в Render
- ✅ Перезапускаться при ошибках

## 📞 Поддержка:

Если что-то не работает:
1. Проверьте логи в Render
2. Убедитесь, что все файлы загружены в GitHub
3. Проверьте, что `render.yaml` настроен правильно
4. Обратитесь в поддержку Render
