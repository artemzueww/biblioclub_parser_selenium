# Book Downloader

Скрипт для скачивания книг с biblioclub.ru и создания PDF с распознанным текстом.

## Использование

```bash
python main.py --work-dir /path/to/work --url "https://biblioclub.ru/..." --output book.pdf
```

### Аргументы

- `--work-dir` (обязательный): абсолютный путь к рабочей директории, где будет создана папка `pages` для изображений и итоговый PDF
- `--url` (обязательный): URL biblioclub.ru
- `--output` (опционально, по умолчанию `result.pdf`): имя итогового PDF файла

### Флаги для пропуска этапов

- `--skip-download`: пропустить скачивание страниц
- `--skip-cleanup`: пропустить очистку и нумерацию
- `--skip-bg`: пропустить добавление белого фона
- `--skip-pdf`: пропустить создание PDF
- `--skip-ocr`: пропустить OCR

## Пайплайн

1. **Download** - скачивание страниц через Selenium
2. **Cleanup** - очистка от .php файлов и последовательная нумерация страниц
3. **Add BG** - добавление белого фона к PNG изображениям
4. **Create PDF** - сборка PDF из изображений
5. **OCR** - распознавание текста и создание поискового PDF

После завершения пайплайна папка `pages` удаляется, остается только итоговый PDF файл.


### FAQ
- Потребуется ручная авторизация в окне Selenium. 
- Зайдите в читалку своей книги и скопируйте ссылку в окно Selenium 
- Во время скачивания необходимо прокручивать страницы книги вручную ввиду динамической подгрузки страниц в читалке

## Зависимости

```bash
pip install -r requirements.txt
```

### Необходимые сторонние компоненты

- Chrome/Chromium для Selenium
- Tesseract OCR (для ocrmypdf)

### Установка Tesseract

**Linux:**
```bash
sudo apt install tesseract-ocr tesseract-ocr-rus
```

## Пример использования

```bash
python3 main.py \
  --work-dir /home/user/books \
  --url "https://biblioclub.ru/index.php?page=book_view_red&book_id=12345" \
  --output my_book.pdf
```