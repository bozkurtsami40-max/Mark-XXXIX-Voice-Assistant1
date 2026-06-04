import os

# Klasör kontrolü
path = "memory"
print(f"Klasör var mı: {os.path.exists(path)}")

# İçerik kontrolü
print("Klasörün içindekiler:", os.listdir(path))

# Dosya kontrolü
file_path = os.path.join(path, "__init__.py")
print(f"__init__.py mevcut mu: {os.path.exists(file_path)}")

file_path_manager = os.path.join(path, "memory_manager.py")
print(f"memory_manager.py mevcut mu: {os.path.exists(file_path_manager)}")