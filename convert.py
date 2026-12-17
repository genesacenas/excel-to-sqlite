import csv, sqlite3, sys
src=sys.argv[1] if len(sys.argv)>1 else 'employees.xlsx'
db=sys.argv[2] if len(sys.argv)>2 else 'employees.db'
if src.lower().endswith('.xlsx'):
    from openpyxl import load_workbook
    ws=load_workbook(src,data_only=True).active
    data=list(ws.iter_rows(values_only=True))
    cols=[str(c) for c in data[0]]; rows=data[1:]
else:
    with open(src,newline='',encoding='utf-8-sig') as f:
        r=list(csv.DictReader(f)); cols=list(r[0].keys()); rows=[[x[c] for c in cols] for x in r]
con=sqlite3.connect(db); cur=con.cursor()
cur.execute('DROP TABLE IF EXISTS employees')
cur.execute('CREATE TABLE employees (%s)'%','.join('"%s" TEXT'%c for c in cols))
cur.executemany('INSERT INTO employees VALUES (%s)'%','.join('?'*len(cols)), rows)
con.commit(); print('Converted',len(rows),'rows from',src,'to',db)
for r in cur.execute('SELECT * FROM employees'): print(r)
con.close()
