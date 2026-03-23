import minecraft_launcher_lib
import subprocess
import os
import uuid
import platform
import sys

class AGCore:
    def __init__(self, config=None):
        self.base_dir = os.path.join(os.getcwd(), "AGLauncher_Data")
        os.makedirs(self.base_dir, exist_ok=True)

    def get_path(self, relative_path):
        """Вспомогательная функция для поиска файлов внутри EXE/AppImage"""
        if hasattr(sys, '_MEIPASS'):
            return os.path.join(sys._MEIPASS, relative_path)
        return os.path.join(os.path.abspath("."), relative_path)

    def get_java_path(self, version):
        """Подбор Java в зависимости от ОС и версии игры"""
        system = platform.system()
        
        # Для Linux обычно используется системная команда java
        if system == "Linux":
            return "java"

        # Логика для Windows
        try:
            major = int(version.split(".")[1])
        except:
            major = 21

        if major <= 16:
            path = r"C:\Program Files\Java\jre1.8.0_401\bin\java.exe"
        elif 17 <= major <= 20:
            path = r"C:\Program Files\Java\jdk-17\bin\java.exe"
        else:
            path = "java"

        if path != "java" and not os.path.exists(path):
            return "java"
        return path

    def install_game(self, version, progress_callback):
        progress_callback(f"Установка MC {version}...")
        try:
            minecraft_launcher_lib.install.install_minecraft_version(
                version=version, minecraft_directory=self.base_dir,
                callback={"setStatus": lambda x: progress_callback(f"Статус: {x}")}
            )
        except TypeError:
            minecraft_launcher_lib.install.install_minecraft_version(
                versionid=version, minecraft_directory=self.base_dir,
                callback={"setStatus": lambda x: progress_callback(f"Статус: {x}")}
            )

        try:
            minecraft_launcher_lib.fabric.install_fabric(version, self.base_dir)
        except:
            progress_callback("Fabric недоступен.")

    def launch(self, version, username="Player"):
        installed = minecraft_launcher_lib.utils.get_installed_versions(self.base_dir)
        target_id = version
        for v in installed:
            if "fabric" in v['id'].lower() and version in v['id']:
                target_id = v['id']
                break

        options = {
            "username": username,
            "uuid": str(uuid.uuid4()),
            "token": "0",
            "executablePath": self.get_java_path(version),
            "jvmArguments": ["-Xmx4G", "-Xms2G"]
        }

        command = minecraft_launcher_lib.command.get_minecraft_command(target_id, self.base_dir, options)
        subprocess.Popen(command)