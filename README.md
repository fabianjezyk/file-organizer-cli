# File Organizer CLI 📁

Prosty i bezpieczny skrypt konsolowy (CLI) napisany w Pythonie, służący do automatycznego porządkowania plików w wybranym katalogu na podstawie ich rozszerzeń.

## ✨ Funkcje
- **Automatyczne sortowanie:** Dzieli pliki na kategorie [można tworzyć nowe w prosty sposób] (Obrazy, Dokumenty, Archiwa, Wideo, itp.).
- **Tryb Bezpieczny (`--dry-run`):** Pozwala sprawdzić, jakie pliki zostaną przeniesione, bez modyfikacji na dysku.
- **Elastyczność:** Domyślnie obsługuje dedykowany folder `./segregator`, ale pozwala na wskazanie dowolnej ścieżki za pomocą flagi `--path`.
- **Obsługa błędów:** Skrypt weryfikuje istnienie ścieżek i bezpiecznie pomija foldery oraz nieznane rozszerzenia.

## 🚀 Jak uruchomić?

1. Sklonuj to repozytorium.
2. Uruchom skrypt w terminalu:

```bash
# Symulacja działania (bezpieczny test)
python sortowanie_plikow.py --dry-run

# Wykonanie sortowania w domyślnym folderze
python sortowanie_plikow.py

# Sortowanie w innym, wskazanym folderze
python sortowanie_plikow.py --path "C:/Users/NazwaUzytkownika/Downloads"