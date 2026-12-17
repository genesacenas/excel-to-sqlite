EXCEL TO SQLITE CONVERSION - STUDENT SPECIMEN
Bain Amigo

Real world conversion: Excel sheet -> CSV -> SQLite database -> SELECT proof.

TERMUX
pkg update
pkg install python sqlite unzip
unzip excel-to-sqlite.zip
cd excel-to-sqlite
python3 convert.py employees.csv employees.db
sqlite3 employees.db "SELECT * FROM employees;"
sqlite3 employees.db "SELECT position, COUNT(*) FROM employees GROUP BY position;"

YOUR OWN EXCEL
1. Open Excel file.
2. Save As CSV UTF-8.
3. Put CSV beside convert.py.
4. python3 convert.py yourfile.csv yourfile.db
5. SELECT proof in sqlite3.

LESSON
Excel familiar face. CSV bridge. SQLite database house.
Same data, another house. Conversion is real industry work.

SAMPLE EXCEL INCLUDED
employees.xlsx is included. No Office software needed to convert it.
pip install openpyxl
python3 convert.py employees.xlsx employees.db

FLASK DISPLAY
pip install flask openpyxl
python3 convert.py employees.xlsx employees.db
EMPLOYEE_APP_PASSWORD=your-password python3 app.py
Browser: http://127.0.0.1:5003
Choose your own password. Do not send it to anyone.
