import os


def CirOpener(text1, text2, file_path, save_directory, keep_original_name=True, case_insensitive=False, suffix=""):
    # Wczytanie pliku
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            file_lines = file.read().splitlines(True)  # Zachowanie znaków nowej linii
            print(file_path)
    except FileNotFoundError:
        print(file_path)
        print("Błąd: Plik nie został znaleziony!")
        return False
    except UnicodeDecodeError:
        print("Błąd: Problem z kodowaniem pliku!")
        return False

    # Szukamy sekcji "[Text Area] Section=0 Page=1"
    section_index = -1
    for i in range(len(file_lines) - 2):
        if (file_lines[i].strip() == "[Text Area]" and
            file_lines[i + 1].strip() == "Section=0" and
            file_lines[i + 2].strip() == "Page=1"):
            section_index = i + 3  # Wstawienie tekstu poniżej tej sekcji
            break

    if section_index == -1:
        print("Nie znaleziono sekcji '[Text Area] Section=0 Page=1'. Nie dokonano zmian.")
        return False

    # Formatowanie nowego tekstu w specjalnym bloku
    def format_text_block(text):
        return (
            "Text=**********************************\n" +
            "Text=***TEXT FROM MICROCAP SCRIPT******\n" +
            "".join(f"Text={line.strip()}\n" for line in text.splitlines()) +
            "Text=**********************************\n" +
            "Text=**********************************\n" +
            "Text=\n" + "Text=\n"
        )

    # Zamiana tekstu, jeżeli text1 jest podany
    if text1:
        print(f"Szukanie i zamiana '{text1}' na '{text2}' w pliku...")

        # Przygotowanie linii do wyszukania text1
        text1_lines = [f"Text={line.strip()}" for line in text1.splitlines()]
        formatted_text2 = format_text_block(text2).splitlines(keepends=True)

        if case_insensitive:
            text1_lines = [line.lower() for line in text1_lines]
            file_lines_lower = [line.lower() for line in file_lines]
        else:
            file_lines_lower = file_lines

        found = False
        for start_index in range(len(file_lines) - len(text1_lines) + 1):
            if all(file_lines_lower[start_index + i].strip() == text1_lines[i] for i in range(len(text1_lines))):
                print(f"Znaleziono dopasowanie w linii {start_index + 1}. Zamiana...")
                file_lines[start_index:start_index + len(text1_lines)] = formatted_text2
                found = True
                break

        if not found:
            print("Nie znaleziono pasującego fragmentu tekstu. Nie dokonano zmian.")

    # Dodanie tekstu, jeżeli text2 jest podany
    elif text2:
        print("Dodawanie tekstu pod sekcją...")
        formatted_text2 = format_text_block(text2)

        # Szukaj w pliku, czy tekst2 już tam jest, aby podmienić go
        if text2 in file_lines:
            print("Tekst docelowy 2 już istnieje, podmieniamy...")
            for start_index in range(len(file_lines) - len(formatted_text2.splitlines()) + 1):
                if all(file_lines[start_index + i].strip() == formatted_text2[i] for i in range(len(formatted_text2.splitlines()))):
                    file_lines[start_index:start_index + len(formatted_text2.splitlines())] = formatted_text2.splitlines(keepends=True)
                    break
        else:
            file_lines[section_index:section_index] = formatted_text2.splitlines(keepends=True)  # Wstawienie pod sekcją

    # Tworzenie nowej nazwy pliku
    base_name = os.path.basename(file_path)
    name, ext = os.path.splitext(base_name)
    new_name = base_name if keep_original_name else f"{name}{suffix}{ext}"
    new_path = os.path.join(save_directory, new_name)

    # Zapisz zmieniony plik
    try:
        os.makedirs(save_directory, exist_ok=True)
        with open(new_path, 'w', encoding='utf-8') as file:
            file.writelines(file_lines)
        print(f"Zapisano zmieniony plik: {new_path}")
        return True
    except IOError:
        print("Błąd: Nie udało się zapisać pliku!")
        return False
