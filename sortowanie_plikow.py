import shutil
import argparse
from pathlib import Path
import logging


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("organizer.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

# Można dowolnie sortować zależnie od plików np. osobny folder do arkuszy kalkulacyjnych, prezentacji itp.
# PRZYKŁAD:
# "nazwa_folderu": [".rozszerzenie_pliku", ".rozszerzenie_pliku", ".rozszerzenie_pliku"],

DIRECTORIES = {
    "Obrazy": [".jpeg", ".jpg", ".png", ".gif", ".svg"],
    "Dokumenty": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".csv"],
    "Archiwa": [".zip", ".tar", ".gz", ".rar"],
    "Wideo": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Instalki": [".exe", ".msi", ".dmg", ".pkg"]
}

def organize_directory(path_to_organize, dry_run=False):
    """
    Funkcja porządkująca pliki we wskazanym katalogu na podstawie ich rozszerzeń.
    Jeśli dry_run=True, skrypt tylko symuluje działanie bez przenoszenia plików.
    """
    base_dir = Path(path_to_organize)

    if not base_dir.exists() or not base_dir.is_dir():
        logging.info(f"Błąd: Ścieżka '{base_dir}' nie istnieje lub nie jest folderem.")
        return

    logging.info(f"Rozpoczynam porządkowanie w: {base_dir} ...")
    if dry_run:
        logging.info("⚠️ TRYB DRY-RUN: Żadne pliki nie zostaną fizycznie przeniesione.\n")
    else:
        logging.info("\n")

    for file_path in base_dir.iterdir():
        if file_path.is_file():
            file_extension = file_path.suffix.lower()
            moved = False

            for category, extensions in DIRECTORIES.items():
                if file_extension in extensions:
                    target_dir = base_dir / category
                    destination = target_dir / file_path.name
                    
                    if dry_run:
                        logging.info(f"Zamiar przeniesienia: {file_path.name} -> {category}/")
                    else:
                        target_dir.mkdir(exist_ok=True)
                        shutil.move(str(file_path), str(destination))
                        logging.info(f"✅ Przeniesiono: {file_path.name} -> {category}/")
                    
                    moved = True
                    break
            
            if not moved:
                logging.info(f"⏭️ Pominięto (nieznane rozszerzenie): {file_path.name}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Skrypt do organizowania plików w folderze na podstawie rozszerzeń.")
    
    parser.add_argument("--path", default="./segregator", help="Ścieżka do folderu do posortowania (domyślnie: ./segregator)")
    
    parser.add_argument("--dry-run", action="store_true", help="Symuluje działanie skryptu bez przenoszenia plików")
    
    args = parser.parse_args()
    
    organize_directory(args.path, args.dry_run)