import os
import sys


def get_bundle_path():
    """Возвращает каталог с упакованными ресурсами или исходниками."""
    if getattr(sys, "frozen", False):
        return sys._MEIPASS

    return os.path.dirname(os.path.abspath(__file__))


def get_user_data_path():
    """Возвращает каталог для пользовательских файлов."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))

    return os.path.dirname(os.path.abspath(__file__))


def get_resource_path(relative_path):
    """Ищет пользовательский ресурс, затем встроенный в сборку."""
    user_path = os.path.join(get_user_data_path(), relative_path)

    if os.path.exists(user_path):
        return user_path

    return os.path.join(get_bundle_path(), relative_path)


def get_resources_save_path(filename):
    """Возвращает путь для сохранения новой фотографии."""
    resources_dir = os.path.join(get_user_data_path(), "resources")

    if not os.path.exists(resources_dir):
        os.makedirs(resources_dir)

    return os.path.join(resources_dir, filename)
