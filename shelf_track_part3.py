'''Improt modules'''
import sqlite3
import sys


def print_records(cursor):
    '''User defined function to print database table.'''
    # Add tab to variables
    i_d = 'ID\t'
    title = 'Title\t'
    author_id = 'AuthorID\t'
    qty = 'Qty'
    print("")
    # Print variables with extended tab lenght
    print(i_d.expandtabs(6), title.expandtabs(50), author_id.expandtabs(10),
          qty)
    # Iterate over the result set returned by the query
    for row in cursor:
        # Add tab to variable
        row0 = f'{row[0]}\t'
        row1 = f'{row[1]}\t'
        row2 = f'{row[2]}\t'
        row3 = f'{row[3]}'
        # Print variables with extended tab length
        print(row0.expandtabs(6), row1.expandtabs(50), row2.expandtabs(10),
              row3)


def open_tables():
    '''Connect or create Book and Author tables if not available with
    data.'''
    # Create the book table if it does not exist
    cursor.execute(
        ''' CREATE TABLE IF NOT EXISTS book (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        authorID INTEGER NOT NULL,
        qty INTEGER NOT NULL,
        FOREIGN KEY(authorID) REFERENCES author(id))
        ''')
    # Commit the changes to save the table creation
    db.commit()
    # Define data for book table
    book_data = [
        (3001, "A Tale of Two Cities", 1290, 30),
        (3002, "Harry Potter and the Philosopher's Stone", 8937, 40),
        (3003, "The Lion, the Witch and the Wardrobe", 2356, 25),
        (3004, "The Lord of the Rings", 6380, 37),
        (3005, "Alice's Adventures in Wonderland", 5620, 12)]
    # Cater for IntegrityError
    try:
        # Insert data into book table
        cursor.executemany(
            ''' INSERT INTO book(id, title, authorID, qty)
            VALUES(?, ?, ?, ?)''', book_data)
        # Commit the changes to save the inserted data
        db.commit()
    # If IntegrityError, accept and pass
    except sqlite3.IntegrityError:
        pass

    # Create the author table if it does not exist
    cursor.execute(
        ''' CREATE TABLE IF NOT EXISTS author (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        country TEXT NOT NULL)
        ''')
    # Commit the changes to save the table creation
    db.commit()
    # Define data for author table
    author_data = [
        (1290, "Charles Dickens", "England"),
        (8937, "J.K. Rowling", "England"),
        (2356, "C.S. Lewis", "Ireland"),
        (6380, "J.R.R. Tolkien", "South Africa"),
        (5620, "Lewis Carroll", "England")]
    # Cater for IntegrityError
    try:
        # Insert data into author table
        cursor.executemany(
            ''' INSERT INTO author (id, name, country)
            VALUES(?, ?, ?)
            ''', author_data)
        # Commit the changes to save the inserted data
        db.commit()
    # If IntegrityError, accept and pass
    except sqlite3.IntegrityError:
        pass


def print_author(cursor):
    '''Print author table'''
    # Iterate through selected data and print records
    for row in cursor:
        print("-" * 52)
        print("")
        print(f"Book ID: {row[0]}")
        print(f"Author's Name: {row[1]}")
        print(f"Author's Country: {row[2]}")


def enter_book():
    '''Add book to datase.'''
    # Initialise variables
    dup_title = ""
    dup_authorid = 0
    new_book_data = []
    print("\nEnter book option selected.")
    # Connect to or create a SQLite database file
    database = sqlite3.connect('ebookstore.db')
    with database as db:
        # Get a cursor object to interact with the database
        cursor = db.cursor()
        # While loop for error input
        while True:
            # Cater for ValueError and IntegrityError
            try:
                # Ask user for book title
                book_title = input(
                    "\nPlease enter new book title (max 45 chars): ")
                # Check if title is less than 46 chars
                if book_title != "" and len(book_title) <= 45:
                    # Select title data
                    cursor.execute('''SELECT title FROM book WHERE LOWER(title)
                         = ?''', (book_title.lower(),))
                    # Iterate through data
                    for row in cursor:
                        dup_title = str(row[0])
                    # Check if duplicate
                    if book_title.lower() != dup_title.lower():
                        # Ask user for author id
                        book_author_id = int(input(
                            "Please enter new book author id (only 4 numbers):"
                            " "))
                        # Check if author id is 4 length
                        if len(str(book_author_id)) == 4:
                            # Select authorID data
                            cursor.execute(
                                '''SELECT authorID FROM book WHERE authorID = ?
                                ''', (book_author_id,))
                            # Iterate through data
                            for row in cursor:
                                dup_authorid = int(row[0])
                            # Check if duplicate
                            if book_author_id == dup_authorid:
                                # Ask user for book quantity
                                book_qty = int(input(
                                    "Please enter new book quantity (max 3"
                                    " numbers): "))
                                # Check if book quantity between 1 and 999
                                if 1 <= book_qty <= 999:
                                    # Set new book data in list
                                    new_book_data = [
                                        (book_title, book_author_id,
                                         book_qty)]
                                    # Insert new data into the tables
                                    cursor.executemany(
                                        '''INSERT INTO book(title,
                                        authorID, qty) VALUES(?, ?, ?)''',
                                        new_book_data)
                                    # Commit the changes to save the inserted
                                    # data
                                    db.commit()
                                    print("\nNew book added.")
                                    # Get out of while loop
                                    break
                            else:
                                print("\nSorry id does not exist in author"
                                      " table...")
                    else:
                        print("\nSorry title already exists...")
                print("\nPlease enter correct input value...")
            # If ValueError, accept and print error
            except ValueError:
                print("\nPlease enter correct value...")
            # If IntegrityError, accept and print error
            except sqlite3.IntegrityError:
                print("\nAnother book exists...")
    # Close database
    db.close()


def update_book():
    '''Update book data.'''
    print("\nUpdate book has been selected.")
    # Initialise variable
    dup_name = ""
    dup_authorid2 = 0
    # Connect to database
    database = sqlite3.connect('ebookstore.db')
    with database as db:
        # Get a cursor object to interact with the database
        cursor = db.cursor()
        # Select all records and print
        records = cursor.execute(
            '''SELECT id, title, authorID, qty FROM book''')
        # Function to print records
        print_records(records)
        # While loop for error input
        while True:
            # Cater for ValueError
            try:
                # Ask user for book id
                update_id = int(input(
                    "\nPlease enter book ID to update quantity or '-1' to"
                    " quit (only 4 numbers): "))
                # If -1 get out of loop
                if update_id == -1:
                    break
                if len(str(update_id)) == 4:
                    # Ask user for new quantity
                    update_qty = int(input(
                        "Please enter new quantity (only 3 numbers): "))
                    if 1 <= update_qty <= 999:
                        # Update quantity in book table
                        cursor.execute(
                            '''UPDATE book SET qty = ? WHERE id = ?''',
                            (update_qty, update_id))
                        # Save changes
                        db.commit()
                        # Ask user if they want to update title or autor id
                        correction = str(input(
                            "\nDo you want to update title, author id, author"
                            " name or author country? ('y' or 'n'): "))
                        # If n get out of while loop
                        if correction.lower() == 'n':
                            break
                        if correction.lower() == 'y':
                            # Ask user option to update
                            update_info = int(input(
                                "Please enter '1'-title, '2'-authorID,"
                                " '3'-author name or '4'-author country (only"
                                " number): "))
                            if update_info == 1:
                                # Ask user for new title
                                upd_title = str(input(
                                    "Please enter new title (max 45 chars): "))
                                if upd_title != "" and len(upd_title) <= 45:
                                    # Update table
                                    cursor.execute(
                                        '''UPDATE book SET title = ? WHERE id
                                        = ?''', (upd_title, update_id))
                                    # Save changes
                                    db.commit()
                                    print("\nDatabase updated.")
                                    # get out of while loop
                                    break
                            if update_info == 2:
                                # Ask user for author id
                                update_author_id = int(input(
                                    "Please enter new authorID"
                                    " (only 4 numbers): "))
                                # Check if length 4
                                if len(str(update_author_id)) == 4:
                                    # Select authorID data
                                    cursor.execute(
                                        '''SELECT authorID FROM book WHERE
                                        authorID = ?''', (update_author_id,))
                                    # Iterate through data
                                    for row in cursor:
                                        dup_authorid2 = int(row[0])
                                    # Check for duplicate
                                    if update_author_id == dup_authorid2:
                                        # Update table
                                        cursor.execute(
                                            '''UPDATE book SET authorID = ?
                                            WHERE id = ?''', (update_author_id,
                                                              update_id))
                                        # Save changes
                                        db.commit()
                                        print("\nDatabase updated.")
                                        # get out of while loop
                                        break
                            if update_info == 3:
                                # Select data
                                record5 = cursor.execute(
                                    '''SELECT B.id, A.name, A.country FROM
                                    book AS B INNER JOIN author AS A ON
                                    B.authorID = A.id WHERE B.id = ?''',
                                    (update_id,))
                                # Function to print record
                                print_author(record5)
                                # Ask user for new author name
                                upd_aut_n = str(input(
                                    "\nPlease enter new author name and"
                                    " surname (max 20 chars): "))
                                # Check if author name less than 21 chars
                                if upd_aut_n != "" and len(upd_aut_n) <= 20:
                                    # Select title data
                                    cursor.execute(
                                        '''SELECT name FROM author WHERE
                                        LOWER(name) = ?''',
                                        (upd_aut_n.lower(),))
                                    # Iterate throught data
                                    for row in cursor:
                                        dup_name = str(row[0])
                                    # Check for duplicate
                                    if upd_aut_n.lower() != dup_name.lower():
                                        # Select data
                                        cursor.execute(
                                            '''SELECT A.id FROM book AS B
                                            INNER JOIN author AS A ON
                                            B.authorID = A.id WHERE B.id = ?
                                            ''', (update_id,))
                                        # Iterate through data
                                        for row in cursor:
                                            get_author_id = int(row[0])
                                        # Update author name
                                        cursor.execute(
                                            '''UPDATE author SET name = ?
                                            WHERE id = ?''',
                                            (upd_aut_n, get_author_id))
                                        # Save changes
                                        db.commit()
                                        print("\nDatabase updated.")
                                        # get out of while loop
                                        break
                            if update_info == 4:
                                # Select data
                                record6 = cursor.execute(
                                    '''SELECT B.id, A.name, A.country FROM
                                    book AS B INNER JOIN author AS A ON
                                    B.authorID = A.id WHERE B.id = ?''',
                                    (update_id,))
                                # Function to print record
                                print_author(record6)
                                # Ask user for new author country
                                upd_aut_co = str(input(
                                    "\nPlease enter new author country (max 20"
                                    " chars): "))
                                # Check if author country less than 21 chars
                                if upd_aut_co != "" and len(upd_aut_co) <= 20:
                                    # Select data
                                    cursor.execute(
                                        '''SELECT A.id FROM book AS B INNER
                                        JOIN author AS A ON B.authorID = A.id
                                        WHERE B.id = ?''', (update_id,))
                                    # Iterate through data
                                    for row in cursor:
                                        get_author_id2 = int(row[0])
                                    # Update author country
                                    cursor.execute(
                                        '''UPDATE author SET country = ? WHERE
                                        id = ?''',
                                        (upd_aut_co, get_author_id2))
                                    # Save changes
                                    db.commit()
                                    print("\nDatabase updated.")
                                    # Get out of while loop
                                    break
                print("\nPlease enter correct value...")
            # If ValueError, accept and print error
            except ValueError:
                print("\nPlease enter correct value...")
    # Close database
    db.close()


def delete_book():
    '''Delete book from selected book ID.'''
    print("\nDelete book has been selected.")
    # Connect to database
    database = sqlite3.connect('ebookstore.db')
    with database as db:
        # Get a cursor object to interact with the database
        cursor = db.cursor()
        # Select all records and print
        record = cursor.execute(
            '''SELECT id, title, authorID, qty FROM book''')
        # Function to print records
        print_records(record)
        # While loop for error input
        while True:
            # Cater for ValueError
            try:
                # Ask user for id to delete
                delete_id = int(input(
                    "\nPlease enter book ID to delete book or '-1' to quit"
                    " (only 4 numbers): "))
                # If -1 quit to main menu
                if delete_id == -1:
                    break
                # Check if id is 4 length
                if len(str(delete_id)) == 4:
                    # Ask user to confirm delete
                    confirm_delete = str(input(
                        "Are you sure you want to delete book 'y' or 'n': "))
                    # If n quit to main menu
                    if confirm_delete.lower() == 'n':
                        break
                    if confirm_delete.lower() == 'y':
                        # Delete from table book
                        cursor.execute(
                            '''DELETE FROM book WHERE id = ?''', (delete_id,))
                        # Save changes
                        db.commit()
                        print("\nBook deleted.")
                        # Get out of while loop
                        break
                print("\nPlease enter correct value...")
            # If ValueError, accept and print error
            except ValueError:
                print("\nPlease enter correct value...")
    # Close database
    db.close()


def search_books():
    '''Search and display book with ID, book title or author ID.'''
    print("\nSearch for book has been selected.")
    # Connect to database
    database = sqlite3.connect('ebookstore.db')
    with database as db:
        # Get a cursor object to interact with the database
        cursor = db.cursor()
        # While loop for error input
        while True:
            # Cater for ValueError
            try:
                # Ask user to search for book id or book title or author id
                search_option = int(input(
                    "\nPlease enter '1'-book id, '2'-book title or"
                    " '3'-authorID for search option (number only): "))
                if search_option == 1:
                    # Ask user for book id
                    search_id = int(input(
                        "Please enter book id (only 4 numbers): "))
                    # Check if book id is 4 length
                    if len(str(search_id)) == 4:
                        # Select data from table
                        record2 = cursor.execute(
                            '''SELECT id, title, authorID, qty FROM book WHERE
                            id = ?''', (search_id,))
                        # Function to print record
                        print_records(record2)
                        # Get out of while loop
                        break
                if search_option == 2:
                    # Ask user for book title
                    search_title = str(input(
                        "Please enter book title (max 45 chars): "))
                    # Check if book title is less than 46 chars
                    if len(search_title) <= 45:
                        # Select data from table
                        record3 = cursor.execute(
                            '''SELECT id, title, authorID, qty FROM book WHERE
                            LOWER(title) LIKE LOWER(?)''', (search_title,))
                        # Function to print record
                        print_records(record3)
                        # Get out of while loop
                        break
                if search_option == 3:
                    # Ask user for author id
                    search_author_id = int(input(
                        "Please enter authorID (only 4 numbers): "))
                    # Check if author id is 4 length
                    if len(str(search_author_id)) == 4:
                        # Select data from table
                        record4 = cursor.execute(
                            '''SELECT id, title, authorID, qty FROM book WHERE
                            authorID = ?''', (search_author_id,))
                        # Function to print record
                        print_records(record4)
                        # Get out of while loop
                        break
                print("\nPlease enter correct value...")
            # If ValueError, accept and print error
            except ValueError:
                print("\nPlease enter correct value...")
    # Close database
    db.close()


def view_details_books():
    '''Print all books with book title, author name and author country.'''
    print("\nView details of all books option selected.")
    # Connect to database
    database = sqlite3.connect('ebookstore.db')
    with database as db:
        # Get a cursor object to interact with the database
        cursor = db.cursor()
        # Select all records and inner join 2 tables
        cursor.execute(
            '''SELECT B.title, A.name, A.country FROM book AS B INNER JOIN
            author AS A ON B.authorID = A.id''')
        print("\nDetails")
        # Iterate through selected data and print
        for row in cursor:
            print("-" * 52)
            print("")
            print(f"Title: {row[0]}")
            print(f"Author's Name: {row[1]}")
            print(f"Author's Country: {row[2]}")
    # Close database
    db.close()


# Main progoram


# Connect to or create a SQLite database file
database = sqlite3.connect('ebookstore.db')
with database as db:
    # Get a cursor object to interact with the database
    cursor = db.cursor()
    # Function to create or connect to tables
    open_tables()
# Close database
db.close()
print("\nWelcome to Book Store program.")
# While loop for main menu and error input
while True:
    # Cater for ValueError
    try:
        # Ask user for menu input
        menu = int(input('''
1. Enter book
2. Update book
3. Delete book
4. Search books
5. View details of all books
0. Exit

Please enter option (number only): '''))
        if menu == 1:
            # Function to add a book
            enter_book()
        if menu == 2:
            # Function to edit author and author id
            update_book()
        if menu == 3:
            # Function to delete record
            delete_book()
        if menu == 4:
            # Function to search for record
            search_books()
        if menu == 5:
            # Function to view details of all records
            view_details_books()
        if menu == 0:
            print("\nExiting program...\n")
            # Close database
            db.close()
            # Exit program
            sys.exit()
    # If ValueError, accept and print error
    except ValueError:
        print("\nPlease enter correct value...")
