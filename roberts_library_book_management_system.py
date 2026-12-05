# Lewis University
# Program: MS in Computer Science - AI
# Course: CPSC 50100 Programming Fundamentals
# Assignment: Week 6 - Library Book Management System
# Tier: Base Level + Intermediate Level
# Student Name: Faron Roberts
# Student ID: L30184415
# Date: December 5, 2026

"""
Description:
    Models a library with classes. Book is the Base Level class (title, author,
    ISBN, year, genre, availability, borrower) with __init__, __str__,
    check_out, return_book and get_status. The Intermediate Level adds three
    subclasses that inherit from Book:
        EBook          - never unavailable; counts active downloads
        AudioBook      - checked out like a print book; adds narrator and duration
        ReferenceBook  - can never be checked out (in-library use only)
    The main program shows the Base Level steps (full list, check outs, return,
    sorted view, available view) and then a polymorphism demonstration that
    calls the same three methods on a mixed list of all four book types.

TEST RESULTS (actual output of this program)
------------------------------------------------------------

=== Full Collection ===
978-0743273565  The Great Gatsby              F. Scott Fitzgerald   1925  Classic Fiction   Available
978-0399590504  Educated                      Tara Westover         2018  Memoir            Available
978-0441013593  Dune                          Frank Herbert         1965  Science Fiction   Available
978-0451524935  1984                          George Orwell         1949  Dystopian         Available
978-0062316110  Sapiens                       Yuval Noah Harari     2011  History           Available
978-0547928227  The Hobbit                    J.R.R. Tolkien        1937  Fantasy           Available

'The Great Gatsby' checked out to Jordan.
'Educated' checked out to Priya.
'The Great Gatsby' is already checked out.

'Educated' has been returned and is now available.

=== Collection Sorted by Title ===
978-0451524935  1984                          George Orwell         1949  Dystopian         Available
978-0441013593  Dune                          Frank Herbert         1965  Science Fiction   Available
978-0399590504  Educated                      Tara Westover         2018  Memoir            Available
978-0062316110  Sapiens                       Yuval Noah Harari     2011  History           Available
978-0743273565  The Great Gatsby              F. Scott Fitzgerald   1925  Classic Fiction   Checked out to Jordan
978-0547928227  The Hobbit                    J.R.R. Tolkien        1937  Fantasy           Available

=== Available Books ===
978-0399590504  Educated                      Tara Westover         2018  Memoir            Available
978-0441013593  Dune                          Frank Herbert         1965  Science Fiction   Available
978-0451524935  1984                          George Orwell         1949  Dystopian         Available
978-0062316110  Sapiens                       Yuval Noah Harari     2011  History           Available
978-0547928227  The Hobbit                    J.R.R. Tolkien        1937  Fantasy           Available

--- Polymorphism Demonstration ---

978-0061120084  To Kill a Mockingbird         Harper Lee            1960  Classic Fiction   Available
  check_out result: True
  status: Checked out to Test Patron

978-0062315007  The Alchemist                 Paulo Coelho          1988  Fiction           Available
  check_out result: True
  status: Checked out to Test Patron

978-0132350884  Clean Code                    Robert C. Martin      2008  Software          Digital — available for download
 [Format: EPUB | 1.2 MB]
  check_out result: True
  status: Digital — 1 active download(s)

978-1593279929  Automate the Boring Stuff     Al Sweigart           2015  Programming       Digital — available for download
 [Format: PDF | 3.4 MB]
  check_out result: True
  status: Digital — 1 active download(s)

978-0735211292  Atomic Habits                 James Clear           2018  Self-Help         Available
 [Narrator: James Clear | Duration: 5.6 hrs]
  check_out result: True
  status: Checked out to Test Patron

978-1524763138  Becoming                      Michelle Obama        2018  Memoir            Available
 [Narrator: Michelle Obama | Duration: 19.0 hrs]
  check_out result: True
  status: Checked out to Test Patron

978-0226287058  The Chicago Manual of Style   University of Chicago 2017  Reference         In-Library Use Only (Edition 17)
 [Reference — Edition 17 — In-Library Use Only]
Reference books are for in-library use only and cannot be checked out.
  check_out result: False
  status: In-Library Use Only (Edition 17)

978-0877798095  Collegiate Dictionary         Merriam-Webster       2003  Reference         In-Library Use Only (Edition 11)
 [Reference — Edition 11 — In-Library Use Only]
Reference books are for in-library use only and cannot be checked out.
  check_out result: False
  status: In-Library Use Only (Edition 11)

--- Subclass-Specific Methods ---
Clean Code: Format: EPUB | Size: 1.2 MB | Downloads: 2
Atomic Habits: Narrated by James Clear. Listening time: 5.6 hours.
Becoming: Narrated by Michelle Obama. Listening time: 19.0 hours. (Long listen — plan accordingly!)
The Chicago Manual of Style: Reference books do not need to be returned.

------------------------------------------------------------
Direct checks of the required test cases
------------------------------------------------------------

Print a newly created Book -> 978-0441013593  Dune                          Frank Herbert         1965  Science Fiction   Available
check_out('Jordan') on available book -> True; available=False; borrower=Jordan
check_out('Priya') on checked-out book -> False; available=False; borrower=Jordan (unchanged)
return_book() -> "'Dune' has been returned and is now available."; available=True; borrower=None
sorted() titles -> ['A', 'B', 'C']; original order after sorting -> ['B', 'A', 'C']
available filter after one checkout -> ['A', 'C']
EBook checked out twice -> active_downloads=2; available=True; status='Digital — 2 active download(s)'
ReferenceBook.check_out -> False; attributes unchanged: True
ReferenceBook.return_book -> 'Reference books do not need to be returned.'; attributes unchanged: True
get_listening_info (12.5 hrs) -> 'Narrated by N. Listening time: 12.5 hours. (Long listen — plan accordingly!)'
get_listening_info (4.0 hrs) -> 'Narrated by N. Listening time: 4.0 hours.'
EBook inherited attributes -> title='E', author='x', isbn='4', year=2010, genre='g', available=True, borrower=None
AudioBook inherited attributes -> title='A', author='x', isbn='6', year=2000, genre='g', available=True, borrower=None
ReferenceBook inherited attributes -> title='R', author='x', isbn='5', year=2000, genre='Reference', available=False, borrower=None
"""

# ---------------------------------------------------------------------------
# Book: a traditional print book (the Base Level class and the parent class)
# ---------------------------------------------------------------------------
class Book:
    """A library book that knows its own data and can be checked out and returned."""

    def __init__(self, title, author, isbn, year, genre):
        """Store the five book details and start the book as available."""
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.genre = genre
        self.available = True
        self.borrower = None

    def __str__(self):
        """Return one aligned line with the ISBN, title, author, year, genre and status."""
        return (f"{self.isbn:<16}{self.title[:29]:<30}{self.author[:21]:<22}"
                f"{self.year:<6}{self.genre[:17]:<18}{self.get_status()}")

    def check_out(self, patron_name):
        """Check the book out to a patron; return True if it worked, False if not."""
        if self.available:
            self.available = False
            self.borrower = patron_name
            return True
        return False

    def return_book(self):
        """Mark the book as returned and return a confirmation message."""
        self.available = True
        self.borrower = None
        return f"'{self.title}' has been returned and is now available."

    def get_status(self):
        """Return 'Available' or who the book is checked out to."""
        if self.available:
            return "Available"
        return f"Checked out to {self.borrower}"


# ---------------------------------------------------------------------------
# EBook: a digital copy that many patrons can use at the same time
# ---------------------------------------------------------------------------
class EBook(Book):
    """A digital book; it is never unavailable, so it counts downloads instead."""

    def __init__(self, title, author, isbn, year, genre, file_format, file_size_mb):
        """Set the inherited book details, then the file format, size and download count."""
        super().__init__(title, author, isbn, year, genre)
        self.file_format = file_format
        self.file_size_mb = file_size_mb
        self.active_downloads = 0

    def check_out(self, patron_name):
        """Count one more active download; an eBook can always be checked out."""
        self.active_downloads += 1
        return True

    def get_status(self):
        """Return the number of active downloads, or that it is free to download."""
        if self.active_downloads == 0:
            return "Digital — available for download"
        return f"Digital — {self.active_downloads} active download(s)"

    def __str__(self):
        """Return the Book line plus a second line with the file format and size."""
        return super().__str__() + "\n" + f" [Format: {self.file_format} | {self.file_size_mb} MB]"

    def get_download_info(self):
        """Return a summary of the digital file details."""
        return f"Format: {self.file_format} | Size: {self.file_size_mb} MB | Downloads: {self.active_downloads}"


# ---------------------------------------------------------------------------
# AudioBook: a narrated book that is checked out like a print book
# ---------------------------------------------------------------------------
class AudioBook(Book):
    """A narrated book with a narrator and a running time."""

    def __init__(self, title, author, isbn, year, genre, narrator, duration_hours):
        """Set the inherited book details, then the narrator and duration."""
        super().__init__(title, author, isbn, year, genre)
        self.narrator = narrator
        self.duration_hours = duration_hours

    def __str__(self):
        """Return the Book line plus a second line with the narrator and duration."""
        return super().__str__() + "\n" + f" [Narrator: {self.narrator} | Duration: {self.duration_hours} hrs]"

    def get_listening_info(self):
        """Return the narrator and listening time, with a note for long listens."""
        info = f"Narrated by {self.narrator}. Listening time: {self.duration_hours} hours."
        if self.duration_hours > 10:
            info += " (Long listen — plan accordingly!)"
        return info


# ---------------------------------------------------------------------------
# ReferenceBook: always stays in the library and can never be checked out
# ---------------------------------------------------------------------------
class ReferenceBook(Book):
    """A reference book (encyclopedia, atlas, ...) for use inside the library only."""

    def __init__(self, title, author, isbn, year, genre, edition):
        """Set the inherited book details, the edition, and mark it as not circulating."""
        super().__init__(title, author, isbn, year, genre)
        self.available = False
        self.edition = edition

    def check_out(self, patron_name):
        """Refuse every checkout request; reference books are for in-library use only."""
        print("Reference books are for in-library use only and cannot be checked out.")
        return False

    def return_book(self):
        """Do nothing; a reference book is never checked out, so it is never returned."""
        return "Reference books do not need to be returned."

    def get_status(self):
        """Return the in-library-use-only status with the edition."""
        return f"In-Library Use Only (Edition {self.edition})"

    def __str__(self):
        """Return the Book line plus a second line marking it as reference only."""
        return super().__str__() + "\n" + f" [Reference — Edition {self.edition} — In-Library Use Only]"


# ---------------------------------------------------------------------------
# Main program
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # ===================== BASE LEVEL =====================
    collection = [
        Book("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565", 1925, "Classic Fiction"),
        Book("Educated", "Tara Westover", "978-0399590504", 2018, "Memoir"),
        Book("Dune", "Frank Herbert", "978-0441013593", 1965, "Science Fiction"),
        Book("1984", "George Orwell", "978-0451524935", 1949, "Dystopian"),
        Book("Sapiens", "Yuval Noah Harari", "978-0062316110", 2011, "History"),
        Book("The Hobbit", "J.R.R. Tolkien", "978-0547928227", 1937, "Fantasy"),
    ]

    # 1. Show the whole collection (print() uses each book's __str__)
    print("=== Full Collection ===")
    for book in collection:
        print(book)

    # 2. Check out the first two books to two different patrons
    print()
    first_book = collection[0]
    second_book = collection[1]
    for book, patron in ((first_book, "Jordan"), (second_book, "Priya")):
        if book.check_out(patron):
            print(f"'{book.title}' checked out to {patron}.")
        else:
            print(f"'{book.title}' is already checked out.")

    # 3. Try to check out the first book again; it is no longer available
    if first_book.check_out("Taylor"):
        print(f"'{first_book.title}' checked out to Taylor.")
    else:
        print(f"'{first_book.title}' is already checked out.")

    # 4. Return the second book
    print()
    print(second_book.return_book())

    # 5. Sorted view: sorted() returns a new list, so the original order stays the same
    print("\n=== Collection Sorted by Title ===")
    for book in sorted(collection, key=lambda b: b.title):
        print(book)

    # 6. Filtered view: only the available books (list comprehension)
    print("\n=== Available Books ===")
    available_books = [book for book in collection if book.available]
    for book in available_books:
        print(book)

    # ===================== INTERMEDIATE LEVEL =====================
    mixed_collection = [
        Book("To Kill a Mockingbird", "Harper Lee", "978-0061120084", 1960, "Classic Fiction"),
        Book("The Alchemist", "Paulo Coelho", "978-0062315007", 1988, "Fiction"),
        EBook("Clean Code", "Robert C. Martin", "978-0132350884", 2008, "Software", "EPUB", 1.2),
        EBook("Automate the Boring Stuff", "Al Sweigart", "978-1593279929", 2015, "Programming", "PDF", 3.4),
        AudioBook("Atomic Habits", "James Clear", "978-0735211292", 2018, "Self-Help", "James Clear", 5.6),
        AudioBook("Becoming", "Michelle Obama", "978-1524763138", 2018, "Memoir", "Michelle Obama", 19.0),
        ReferenceBook("The Chicago Manual of Style", "University of Chicago Press", "978-0226287058", 2017, "Reference", 17),
        ReferenceBook("Collegiate Dictionary", "Merriam-Webster", "978-0877798095", 2003, "Reference", 11),
    ]

    # Polymorphism: the same three calls on every object, each type answers in its own way
    print("\n--- Polymorphism Demonstration ---")
    for item in mixed_collection:
        print()
        print(item)
        result = item.check_out("Test Patron")
        print(f"  check_out result: {result}")
        print(f"  status: {item.get_status()}")

    # Methods that exist only in one subclass, plus a second eBook checkout
    print("\n--- Subclass-Specific Methods ---")
    clean_code = mixed_collection[2]
    clean_code.check_out("Second Patron")
    print(f"{clean_code.title}: {clean_code.get_download_info()}")
    for audio_book in (mixed_collection[4], mixed_collection[5]):
        print(f"{audio_book.title}: {audio_book.get_listening_info()}")
    print(f"{mixed_collection[6].title}: {mixed_collection[6].return_book()}")
