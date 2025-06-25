import tkinter as tk
import sys
from gui import gui


# Tworzenie głównego okna aplikacji
root = tk.Tk()
app = gui(root)
print(" MICROCAP TOOOL ")


# Tworzymy etykietę nad terminalem, którą będziemy wyświetlać
# Tworzymy etykietę nad terminalem, którą będziemy wyświetlać


# Utwórz widget Frame do przechowywania Text i Scrollbar
frame = tk.Frame(root)
frame.place(x=4, y=805)  # Ustawienie ramki w lewym dolnym rogus

# Utwórz widget Text w GUI, aby wyświetlać tekst i błędy
text_widget = tk.Text(frame, height=13, width=200, wrap=tk.WORD, bg='black', fg='white', insertbackground='white', font=("Courier", 10))
text_widget.pack(side=tk.LEFT, fill=tk.Y)  # Umieszczamy Text na lewej stronie ramki i wypełniamy pionowo

# Utwórz Scrollbar i powiąż z widgetem Text
scrollbar = tk.Scrollbar(frame, command=text_widget.yview, bg='gray')  # Scrollbar działa na pionowe przewijanie
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)  # Ustawiamy Scrollbar po prawej stronie ramki

# Powiąż widget Text z scrollbar
text_widget.config(yscrollcommand=scrollbar.set)

class RedirectText:
    """Klasa przekierowująca tekst do widgetu Text"""
    def __init__(self, text_widget):
        self.text_widget = text_widget

    def write(self, message):
        """Metoda pisania do widgetu Text"""
        self.text_widget.insert(tk.END, message)
        self.text_widget.see(tk.END)  # Przewija na dół

    def flush(self):
        """Wymaga się, aby działało poprawnie, ale nie jest używane"""
        pass


# Przekierowanie sys.stdout (komunikaty print) i sys.stderr (błędy) do widgetu Text
sys.stdout = RedirectText(text_widget)
sys.stderr = RedirectText(text_widget)

# Definiujemy szerokość terminala
terminal_width = 200

# Tworzymy tekst, który ma być wyświetlony
# Tworzymy tekst, który ma być wyświetlony
text = """
*********************************************
*            MICROCAP TOOL                  *
*                                           *
*   Tutaj są :                            *
*   Logi błędów i informacji, które pomogą  *
*   łatwiej zweryfikować błędy i wdrożyć    *
*   odpowiednie poprawki.                   *
*********************************************
*   Miłego korzystania :)                   *
*********************************************
"""


# Obliczamy liczbę spacji, którą trzeba dodać z lewej strony, aby wyśrodkować tekst
lines = text.split("\n")
centered_text = ""

for line in lines:
    spaces_needed = (terminal_width - len(line)) // 2
    centered_text += " " * spaces_needed + line + "\n"

# Wyświetlamy wyśrodkowany tekst
print(centered_text)



# Uruchamiamy główną pętlę Tkinter
root.mainloop()
