import configparser
import os
import sys

config = configparser.ConfigParser()

if getattr(sys, "frozen", False):
    base_dir = os.path.dirname(sys.executable)
else:
    base_dir = os.path.dirname(os.path.abspath(__file__))

config_path = os.path.join(base_dir, "config.ini")

if not os.path.exists(config_path):
    raise FileNotFoundError(
        "Файл config.ini не найден. Создайте его по образцу config.ini.example"
    )

config.read(config_path, encoding="utf-8")

DB_CONFIG = {
    "host": config["database"]["host"],
    "database": config["database"]["database"],
    "user": config["database"]["user"],
    "password": config["database"]["password"],
    "port": config["database"].getint("port"),
}
