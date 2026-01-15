# Importe

import json

# Buchklasse

class Book:
    def __init__(self, title, author, year, isbn, genre, trope, rating, summary):
        self.title = title
        self.author = author
        self.year = year
        self.isbn = isbn
        self.genre = genre
        self.trope = trope
        self.rating = rating
        self.summary = summary

    def __str__(self):
        return f"Title: {self.title}\nAuthor: {self.author}\nYear: {self.year}\nISBN: {self.isbn}\nGenre: {self.genre}\nTrope: {self.trope}\nRating: {self.rating}\nSummary: {self.summary}"

# Funktionen

# Funktion zum überprüfen, ob eine Eingabe nur Zahlen, Bindestriche und Kommas enthält
def is_valid_input(input_string):
    allowed_chars = set("0123456789-,")
    return all(char in allowed_chars for char in input_string)

# Funktion zum Überprüfen, ob eine Eingabe nur Zahlen und Bindestriche enthält
def is_valid_isbn(input_string):
    allowed_chars = set("0123456789-")
    return all(char in allowed_chars for char in input_string)

# Funktion zum Überprüfen, ob eine Eingabe nur Zahlen enthält
def is_valid_year(input_string):
    return input_string.isdigit()

# Funktion zum Sammeln von Buchinformationen
def get_book_info():
    title = input("Bitte geben Sie den Buchtitle ein: ").strip()
    author = input("Bitte geben Sie den Autor des Buches ein: ").strip()
    year = input("Bitte geben Sie das Veröffentlichungsjahr ein: ").strip()
    if not is_valid_year(year):
        print("Ungültiges Jahr. Nur Zahlen sind erlaubt.")
        return get_book_info()
    isbn = input("Bitte geben Sie die ISBN-Nummer ein: ").strip()
    if not is_valid_isbn(isbn):
        print("Ungültige ISBN-Nummer. Nur Zahlen und Bindestriche sind erlaubt.")
        return get_book_info()
    genre = input("Bitte geben Sie das Genre des Buches ein: ").strip()
    trope = input("Bitte geben Sie das Trope des Buches ein: ").strip()
    rating = input("Bitte geben Sie die Bewertung des Buches ein (1-5 Sterne): ").strip()
    if not is_valid_input(rating):
        print("Ungültige Bewertung. Nur Zahlen, Bindestriche und Kommas sind erlaubt.")
        return get_book_info()
    summary = input("Bitte geben Sie eine kurze Zusammenfassung des Buches ein: ").strip()

    return Book(title, author, year, isbn, genre, trope, rating, summary)

# Funktion zum Bearbeiten von Buchinformationen
def edit_book():
    title_to_edit = input("Bitte geben Sie den Titel des zu bearbeitenden Buches ein: ").strip()
    for b in books:
        if b.title.lower() == title_to_edit.lower():
            print("Geben Sie die neuen Informationen ein (lassen Sie das Feld leer, um den aktuellen Wert beizubehalten. Jahr, ISBN und Bewertung müssen eingegeben werden):")
            new_title = input(f"Neuer Titel (aktuell: {b.title}): ").strip()
            new_author = input(f"Neuer Autor (aktuell: {b.author}): ").strip()
            new_year = input(f"Neues Jahr (aktuell: {b.year}): ").strip()
            if not is_valid_year(new_year):
                print("Ungültiges Jahr. Nur Zahlen sind erlaubt.")
                return edit_book()
            new_isbn = input(f"Neue ISBN (aktuell: {b.isbn}): ").strip()
            if not is_valid_isbn(new_isbn):
                print("Ungültige ISBN-Nummer. Nur Zahlen und Bindestriche sind erlaubt.")
                return edit_book()
            new_genre = input(f"Neues Genre (aktuell: {b.genre}): ").strip()
            new_trope = input(f"Neues Trope (aktuell: {b.trope}): ").strip()
            new_rating = input(f"Neue Bewertung (aktuell: {b.rating}): ").strip()
            if not is_valid_input(new_rating):
                print("Ungültige Bewertung. Nur Zahlen, Bindestriche und Kommas sind erlaubt.")
                return edit_book()
            new_summary = input(f"Neue Zusammenfassung (aktuell: {b.summary}): ").strip()

            if new_title:
                b.title = new_title
            if new_author:
                b.author = new_author
            if new_year:
                b.year = new_year
            if new_isbn:
                b.isbn = new_isbn
            if new_genre:
                b.genre = new_genre
            if new_trope:
                b.trope = new_trope
            if new_rating:
                b.rating = new_rating
            if new_summary:
                b.summary = new_summary

            print("\nBuchinformationen erfolgreich aktualisiert.")
            break
    else:
        print("Buch nicht gefunden.")

# Funktion zum Suchen von Büchern
def find_books():
    print("Nach welchem Kriterium möchten Sie suchen?")
    print("1 - Titel")
    print("2 - Autor")
    print("3 - Jahr")
    print("4 - ISBN")
    print("5 - Genre")
    print("6 - Trope")
    print("7 - Bewertung")
    search_through = input("Bitte wählen Sie eine Option (1/2/3/4/5/6/7): ").strip()

    # Nach Autor
    if search_through == '1':
        title_to_search = input("Bitte geben Sie den Titel des zu suchenden Buches ein: ").strip()
        found_books = [b for b in books if b.title.lower() == title_to_search.lower()]
    
    # Nach Titel
    elif search_through == '2':
        author_to_search = input("Bitte geben Sie den Autor des zu suchenden Buches ein: ").strip()
        found_books = [b for b in books if b.author.lower() == author_to_search.lower()]

    # Nach Jahr
    elif search_through == '3':
        year_to_search = input("Bitte geben Sie das Veröffentlichungsjahr des zu suchenden Buches ein: ").strip()
        if not is_valid_year(year_to_search):
            print("Ungültiges Jahr. Nur Zahlen sind erlaubt.")
            return
        found_books = [b for b in books if b.year == year_to_search]

    # Nach ISBN
    elif search_through == '4':
        isbn_to_search = input("Bitte geben Sie die ISBN-Nummer des zu suchenden Buches ein: ").strip()
        if not is_valid_isbn(isbn_to_search):
            print("Ungültige ISBN-Nummer. Nur Zahlen und Bindestriche sind erlaubt.")
            return
        found_books = [b for b in books if b.isbn == isbn_to_search]

    # Nach Genre
    elif search_through == '5':
        genre_to_search = input("Bitte geben Sie das Genre des zu suchenden Buches ein: ").strip()
        found_books = [b for b in books if b.genre.lower() == genre_to_search.lower()]

    # Nach Trope
    elif search_through == '6':
        trope_to_search = input("Bitte geben Sie das Trope des zu suchenden Buches ein: ").strip()
        found_books = [b for b in books if b.trope.lower() == trope_to_search.lower()]

    # Nach Bewertung
    elif search_through == '7':
        rating_to_search = input("Bitte geben Sie die Bewertung des zu suchenden Buches ein: ").strip()
        if not is_valid_input(rating_to_search):
            print("Ungültige Bewertung. Nur Zahlen, Bindestriche und Kommas sind erlaubt.")
            return
        found_books = [b for b in books if b.rating == rating_to_search]

    # Ugnültige Option
    else:
        print("Ungültige Option.")
        return
    print("\nGefundene Bücher:")
    for b in found_books:
        print("\n" + str(b))    

# Funktion zum Speichern der Bücher in einer JSON-Datei
def save_books_to_json(books, filename='books.json'):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump([b.__dict__ for b in books], f, ensure_ascii=False, indent=4)

# Funktion zum Laden der Bücher aus einer JSON-Datei
def load_books_from_json(filename='books.json'):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            books_data = json.load(f)
            return [Book(**data) for data in books_data]
    except FileNotFoundError:
        return []


# Hauptprogramm

# Lade Bücherinformationen aus der JSON-Datei, falls vorhanden
books = load_books_from_json()


# Was soll gemacht werden?

print("Willkommen zum Buchinformationssammler.")

while True:
    print("Was möchten Sie tun?")
    print("1 - Neues Buch eingeben")
    print("2 - Alle Bücher anzeigen")
    print("3 - Buch löschen")
    print("4 - Buch suchen")
    print("5 - Buch bearbeiten")
    print("6 - Beenden")

    choice = input("Bitte wählen Sie eine Option (1/2/3/4/5/6): ").strip()

    # Neues Buch eingeben

    if choice == '1':
        new_book = get_book_info()
        books.append(new_book)
        print("\nBuch erfolgreich hinzugefügt.")

    # Alle Bücher anzeigen

    if choice == '2':
        if not books:
            print("Keine Bücher in der Datenbank.")
        else:
            print("\nAlle gespeicherten Bücher:")
            for b in books:
                print("\n" + str(b))

    # Buch löschen

    if choice == '3':
        title_to_delete = input("Bitte geben Sie den Titel des zu löschenden Buches ein: ").strip()
        books = [b for b in books if b.title != title_to_delete]
        print(f"\nBuch mit Titel {title_to_delete} wurde gelöscht, falls es existierte.")

    # Buch suchen
    if choice == '4':
        find_books()

    # Buch bearbeiten
    if choice == '5':
        edit_book()

    # Beenden
    if choice == '6':
        print("Programm wird beendet. Auf Wiedersehen.")
        break

# speicher Bücher in einer json Datei
save_books_to_json(books)

# Der Code wurde mithilfe von einem Copilot erstellt