import os
import sys
import subprocess
import winreg

def get_real_python_path():
    """
    Умный поиск реального интерпретатора Python.
    Если запущен как EXE — ищет в реестре Windows.
    Если запущен как скрипт — берет текущий sys.executable.
    """
    # Проверяем, запущен ли скрипт в скомпилированном виде (PyInstaller)
    if getattr(sys, 'frozen', False):
        print("[Info] Running as compiled EXE. Searching Registry for Python 3.13...")
        # Проверяем ветку текущего пользователя, затем общую систему
        for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
            try:
                reg_path = r"Software\Python\PythonCore\3.13\InstallPath"
                with winreg.OpenKey(hive, reg_path) as key:
                    install_dir = winreg.QueryValueEx(key, "")[0]
                    python_exe = os.path.join(install_dir, "python.exe")
                    if os.path.exists(python_exe):
                        return python_exe
            except FileNotFoundError:
                continue
        
        # Запасной хардкод-путь, если в реестре почему-то пусто
        user_profile = os.environ.get("USERPROFILE", "C:\\Users\\user")
        fallback = os.path.join(user_profile, "AppData", "Local", "Programs", "Python", "Python313", "python.exe")
        return fallback
    else:
        # Если запущен просто как .py скрипт
        return sys.executable

def run():
    print("=" * 55)
    print("   Auto-configuring context menu for .py files...")
    print("=" * 55)
    print()

    # Получаем ЖЕСТКИЙ реальный путь к Python на компьютере
    python_exe = get_real_python_path()
    python_dir = os.path.dirname(python_exe)
    scripts_exe = os.path.join(python_dir, "Scripts", "auto-py-to-exe.exe")

    print(f"[->] Target Python detected: {python_exe}")

    # 1. Установка / Обновление библиотеки
    print("[1/4] Installing / Updating auto-py-to-exe...")
    try:
        subprocess.run([python_exe, "-m", "pip", "install", "--upgrade", "auto-py-to-exe"], check=True)
    except subprocess.CalledProcessError:
        print("[ERROR] Failed to run pip. Is Python 3.13 installed on this PC?")
        input("\nPress Enter to exit...")
        sys.exit(1)

    # 2. Создание папки C:\Scripts
    print("[2/4] Creating folder C:\\Scripts...")
    os.makedirs("C:\\Scripts", exist_ok=True)

    # 3. Генерируем рабочий convert_to_exe.bat
    print("[3/4] Generating working convert_to_exe.bat...")
    bat_path = "C:\\Scripts\\convert_to_exe.bat"
    bat_content = f'@echo off\n"{scripts_exe}" --language ru "%~1"\n'
    with open(bat_path, "w", encoding="cp1251") as f:
        f.write(bat_content)

    # 4. Прописываем в реестр
    print("[4/4] Integrating into Windows Registry...")
    try:
        key_path = r"SystemFileAssociations\.py\shell\ConvertToExe"
        with winreg.CreateKey(winreg.HKEY_CLASSES_ROOT, key_path) as key:
            winreg.SetValueEx(key, "", 0, winreg.REG_SZ, "Конвертировать в EXE (auto-py-to-exe)")
            winreg.SetValueEx(key, "Icon", 0, winreg.REG_SZ, "shell32.dll,-153")

        cmd_path = key_path + r"\command"
        with winreg.CreateKey(winreg.HKEY_CLASSES_ROOT, cmd_path) as key:
            command_string = f'cmd.exe /c ""{bat_path}" "%1""'
            winreg.SetValueEx(key, "", 0, winreg.REG_SZ, command_string)
            
        print("\n" + "=" * 55)
        print("   SUCCESS! Context menu installed perfectly.")
        print("=" * 55)

    except PermissionError:
        print("\n[ERROR] Access Denied! Please run this EXE AS ADMINISTRATOR.")
    
    input("\nPress Enter to close...")

if __name__ == "__main__":
    run()