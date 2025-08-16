#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для автоматического обновления сайта каждые 10 минут
"""

import requests
import time
import logging
from datetime import datetime
import sys
import os

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('updater.log', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)

# URL для обновления
TARGET_URL = "https://sushiback.onrender.com/orders"
# Интервал обновления в секундах (10 минут = 600 секунд)
UPDATE_INTERVAL = 600

def update_site():
    """Функция для обновления сайта"""
    try:
        # Отправляем GET запрос для обновления страницы
        response = requests.get(TARGET_URL, timeout=30)
        
        if response.status_code == 200:
            logging.info(f"✅ Сайт успешно обновлен. Статус: {response.status_code}")
            logging.info(f"📊 Размер ответа: {len(response.content)} байт")
            return True
        else:
            logging.warning(f"⚠️ Сайт вернул статус: {response.status_code}")
            return False
            
    except requests.exceptions.RequestException as e:
        logging.error(f"❌ Ошибка при обновлении сайта: {e}")
        return False
    except Exception as e:
        logging.error(f"❌ Неожиданная ошибка: {e}")
        return False

def main():
    """Основная функция"""
    logging.info("🚀 Запуск скрипта обновления сайта")
    logging.info(f"🎯 Целевой URL: {TARGET_URL}")
    logging.info(f"⏰ Интервал обновления: {UPDATE_INTERVAL} секунд ({UPDATE_INTERVAL//60} минут)")
    
    update_count = 0
    error_count = 0
    
    try:
        while True:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            logging.info(f"🔄 Попытка обновления #{update_count + 1} в {current_time}")
            
            if update_site():
                update_count += 1
                error_count = 0  # Сбрасываем счетчик ошибок при успехе
            else:
                error_count += 1
                logging.warning(f"⚠️ Счетчик ошибок: {error_count}")
                
                # Если много ошибок подряд, увеличиваем интервал
                if error_count >= 5:
                    logging.error("🚨 Слишком много ошибок подряд. Увеличиваем интервал до 30 минут")
                    time.sleep(1800)  # 30 минут
                    error_count = 0
                    continue
            
            logging.info(f"📈 Успешных обновлений: {update_count}")
            logging.info(f"⏳ Ожидание {UPDATE_INTERVAL} секунд до следующего обновления...")
            time.sleep(UPDATE_INTERVAL)
            
    except KeyboardInterrupt:
        logging.info("🛑 Скрипт остановлен пользователем")
    except Exception as e:
        logging.error(f"💥 Критическая ошибка: {e}")
    finally:
        logging.info(f"📊 Итоговая статистика: {update_count} успешных обновлений")

if __name__ == "__main__":
    main()
