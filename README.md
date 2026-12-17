# Excel to SQLite Flask

Student specimen by Bain Amigo.

Real world conversion:

Excel -> SQLite database -> Flask web display

People are familiar with Excel. The unfamiliar part is the script.
Students should experience conversions in real world.

## Proof photos

Termux road:

![Termux](docs/termux-push.jpg)

Browser display:

![Browser Employees](docs/browser-employees.jpg)

Convert code:

![convert.py](docs/convert-py.jpg)

Flask app code:

![app.py](docs/app-py.jpg)

## 1. Setup environment in Termux

Open Termux. Install Python, Git, SQLite, unzip:

```bash
pkg update
pkg install python git sqlite unzip net-tools
pip install flask openpyxl
```

Check versions:

```bash
python3 --version
git --version
sqlite3 --version
```

## 2. Copy the files in the directory

Clone the project:

```bash
cd ~
git clone https://github.com/genesacenas/excel-to-sqlite.git
cd excel-to-sqlite
ls
```

You should see:

```text
app.py
convert.py
employees.xlsx
employees.csv
templates
README.md
README.txt
LICENSE
```

If you received the zip instead:

```bash
ls -lt ~/storage/downloads/ | head
cd ~
unzip ~/storage/downloads/excel-to-sqlite-flask-v5.zip
cd excel-to-sqlite
ls
```

Verify the zip landed in Downloads before unzip. If unzip says file not found, download again.

## 3. Convert Excel to SQLite

Sample Excel file is included. No Office software needed.

```bash
python3 convert.py employees.xlsx employees.db
```

Expected proof: 3 rows converted.

Check database:

```bash
sqlite3 employees.db "SELECT * FROM employees;"
```

## 4. Activate the server

Choose your own password. Do not copy the placeholder literally.
Do not send your password to anyone.

```bash
EMPLOYEE_APP_PASSWORD=<choose-your-own-password> python3 app.py
```

Server runs on port 5003.
Keep this Termux session open while using the app.
Stop server with Ctrl+C.

## 5. Run the browser with IP address

Same phone browser:

```text
http://127.0.0.1:5003
```

Other phone/computer on same Wi-Fi:

1. Find server phone IP address:

```bash
ifconfig
```

Look for wlan0 inet address, example 192.168.1.50.

2. Open browser on other device:

```text
http://192.168.1.50:5003
```

Replace example IP with your server phone IP.
Login with password you chose.
Proof screen: Employees (3) table.

## 6. Your own Excel file

1. Copy your .xlsx file into this directory.
2. Convert:

```bash
python3 convert.py yourfile.xlsx employees.db
```

3. Restart Flask server.
4. Refresh browser.

Warning: convert.py drops and recreates employees table.
Backup employees.db before converting real data.
Do not commit employees.db or passwords to GitHub.

## Lesson

Excel familiar face.
SQLite database house.
Flask display face.
Same data, another house.
Conversion is real industry work.

Developed by Bain Amigo
