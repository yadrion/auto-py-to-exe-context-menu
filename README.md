# Auto-py-to-exe Context Menu Installer

[English](#english) | [Русский](#русский)

---

## English

An automation tool that integrates `auto-py-to-exe` directly into the Windows right-click context menu for `.py` files. 

### Features
* **One-Click Setup:** Automatically installs or updates `auto-py-to-exe` via `pip`.
* **Smart Path Detection:** Dynamically resolves the active Python 3.13 installation path from the Windows Registry (works flawlessly even when compiled into a standalone binary).
* **Unicode Support:** Native Windows Registry integration using Python's `winreg`, preventing broken characters or encoding bugs.
* **Auto UAC Elevation:** Automatically prompts for Administrator privileges to successfully modify system file associations.

### How to Use
1. Navigate to the **Releases** section on the right side of this page and download `setup_menu.exe`.
2. Run the executable.
3. Right-click any `.py` file in Windows Explorer and select **Convert to EXE (auto-py-to-exe)**.

---

## Русский

Утилита автоматизации, которая встраивает инструмент `auto-py-to-exe` прямо в контекстное меню правой кнопки мыши для всех файлов с расширением `.py`.

### Возможности
* **Установка в один клик:** Автоматически проверяет, устанавливает или обновляет `auto-py-to-exe` через `pip`.
* **Умный поиск путей:** Динамически находит реальный путь к установленному Python 3.13 через реестр Windows (корректно работает как в виде скрипта, так и в скомпилированном `.exe` формате).
* **Полная поддержка Юникода:** Запись в реестр идет напрямую через модуль `winreg`, что полностью исключает появление «кракозябр» или сбоев кодировки командной строки.
* **Автоматический запрос прав (UAC):** При запуске утилита сама запросит права администратора, необходимые для внесения изменений в ассоциации файлов.

### Инструкция по использованию
1. Перейдите в раздел **Releases** (Выпуски) в правой части этой страницы и скачайте файл `setup_menu.exe`.
2. Запустите скачанный файл.
3. Теперь при клике правой кнопкой мыши по любому `.py` файлу вам будет доступен пункт **Конвертировать в EXE (auto-py-to-exe)**.
