# LogScan

CLI-утилита для анализа логов и поиска угроз.

## Возможности
- Извлечение IP и SHA256
- Проверка через VirusTotal
- Генерация отчётов (CSV, JSON)

## Установка
pip install -r requirements.txt

## Запуск

### С API
python main.py --log-file logs/sample.log --api-key YOUR_KEY --output output/report.json --format json

### Без API (mock режим)
python main.py --log-file logs/sample.log --output output/report.json --format json

## Формат отчёта
Каждый объект содержит:
- value
- type
- status
- detections
- date
