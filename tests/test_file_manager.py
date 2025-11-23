import os
from app.file_manager import write_text_file, read_text_file, list_files

def test_write_and_read(tmp_path):
    p = tmp_path / "demo.txt"
    write_text_file(str(p), "hola")
    assert read_text_file(str(p)) == "hola"

def test_list_files(tmp_path):
    p = tmp_path / "a.txt"
    write_text_file(str(p), "x")
    files = list_files(str(tmp_path))
    assert "a.txt" in files
