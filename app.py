from flask import Flask, render_template, redirect, url_for, session, request
import sqlite3, os, secrets
app=Flask(__name__); app.secret_key=os.environ.get('EMPLOYEE_APP_SECRET') or secrets.token_hex(16)
PASSWORD=os.environ.get('EMPLOYEE_APP_PASSWORD','')
def rows():
    con=sqlite3.connect('employees.db'); con.row_factory=sqlite3.Row
    r=con.execute('SELECT * FROM employees').fetchall(); con.close(); return r
@app.route('/login',methods=['GET','POST'])
def login():
    err=''
    if request.method=='POST':
        if PASSWORD and request.form.get('password')==PASSWORD:
            session['ok']=True; return redirect(url_for('index'))
        err='Wrong password' if PASSWORD else 'Password not set on server'
    return render_template('login.html',error=err)
@app.route('/logout')
def logout(): session.clear(); return redirect(url_for('login'))
@app.route('/')
def index():
    if not session.get('ok'): return redirect(url_for('login'))
    return render_template('index.html',employees=rows())
if __name__=='__main__': app.run(host='0.0.0.0',port=5003)
