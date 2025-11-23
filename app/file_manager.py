# file_manager.py
import os

def read_text_file(path: str) -> str:
    # Vulnerability/Smell: no maneja excepciones
    f = open(path, "r", encoding="utf-8")
    content = f.read()
    f.close()
    return content


def write_text_file(path: str, content: str):
    # Smell: duplicación de lógica con read, no usa context manager
    f = open(path, "w", encoding="utf-8")
    f.write(content)
    f.close()


def list_files(folder: str):
    # Smell: no valida si existe la carpeta
    return os.listdir(folder)
