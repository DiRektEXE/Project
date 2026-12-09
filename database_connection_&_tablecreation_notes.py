# Database Connection & Table Creation Notes

import sqlite3

def main():
    # Connect methhod returns a connection object for the database
    # If the database does not exist, it will be created
    conn = sqlite3.coonect('data.db')

    # Cursor object is an intermediary object that allows interaction with the database(s)
    cur = conn.cursor()

    # Insert code to perform operations on the database

    # commit() saves changes to the database
    # We don't need to use this if we just do the query. Then all operations must perform at the cursor level
    conn.commit()

    # conn.close() closes the connection to the database(s)
    conn.close()

    # How to pass SQL statements to the Database Management System (DBMS)
    
        # Construct a string that holds the SQL statement and pass it to the cursor object's execute method
            
            # Example: 

                    # Use ''' to span multiple lines
         
                    # SQLstring = '''CREATE TABLE Inventory (ItemID INTEGER PRIMARY KEY NOT NULL, 
                    # ItemName TEXT, Price REAL)'''
               
                    # cur.execute(SQLstring)              
        
    # Creating a table
        
        # General Format
            # CREATE TABLE TableName (ColumnName1 DataType1, ColumnName2 DataType2, etc..)           
        
        # Example
    cur.execute("CREATE TABLE Inventory (ItemName TEXT, Price REAL)")

    # SQL Names and Keywords are case-insensitive. We use uppercase to eliminate confusion between it and python code
    
    # Designate a column as the primary key
        
        # Primary key can't be NULL, so use the NOT NULL constraint on a column (This specifies that a column can't be empty)

            # Example:
            # CREATE TABLE Inventory (ItemID INTEGER PRIMARY KEY NOT NULL, ItemName TEXT, Price REAL)

        # Any column that is an INTEGER primary key automatically becomes an autoincremented identity column

            # Example:
            # CREATE TABLE Inventory (ItemID INTEGER PRIMARY KEY, ItemName TEXT, Price REAL) 

    
    # Create a table only if it doesn't already exist (Otherwise report error):
        
        # CREATE TABLE IF NOT EXIST Inventory (ItemID INTEGER PRIMARY KEY NOT NULL, ItemName TEXT, Price REAL)

    # Delete a table

        
        # DROP TABLE Inventory <- If table doesn't exist, report error
    
        # DROP TABLE IF EXISTS Inventory

    # Add data to a table using INSERT

        # INSERT INTO TableName (ColmunName1, ColumnName2, etc...) 
        # VALUES (Value1, Value2, etc...)

        # Example: 
            # INSERT INTO Inventory (ItemID, ItemName, Price)
            # Values (1, "Paint Brush", 8.99) <- The value list is a tuple representing a row

    # Insert into all columns
        # INSERT INTO table_name VALUES (value1, value2, value3);
    
    # Insert into specific columns
        # INSERT INTO table_name (column1, column2) VALUES (value1, value2);
    
    # Mulitple row insert
        # INSERT INTO table_name (col1, col2) VALUES (v1, v2), (v3, v4), (v5, v6);

    # Insert using SELECT (SQLite’s INSERT INTO statement is the standard way to add new rows to a table.)
    # Copy data from one table to another
        # INSERT INTO backup_table (id, name)
        # SELECT id, name FROM original_table;
