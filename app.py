from flask import Flask,redirect,render_template,request,url_for,session
from flask_mysqldb import MySQL
import MySQLdb.cursors
from flask import session
import re





app= Flask(__name__)


app.config['MYSQL_HOST']='Localhost'
app.config['MYSQL_USER'] ='root'
app.config['MYSQL_PASSWORD'] =''
app.config['MYSQL_DB'] ='integrationdb'


MySQL = MySQL(app)


app.secret_key ='dcon11725050'

# build the Index page form
@app.route('/', methods=['POST','GET'])
def index():
   return render_template('index.html')

#............................................................
# Build the Admin Page
@app.route('/dashboard')
def admin():
   return render_template('AdminDash.html')
#........................................................
# Build the Authencation page
@app.route('/user',methods=['Post','Get'])
def Authentication():
 msg =''
 if request.method == 'POST':
     username = request.form.get('Username')
     password = request.form.get('Pass')
     name     = request.form.get('name')
     email = request.form.get('email')
     phone = request.form.get('phone')
     type = request.form.get('access')
     confirm  = request.form.get('confirm')
     # Validation of form
     if not username or not password or not name or not email or not phone or not type :
         msg='No field must be empty'
     else:
      if len(password)<8:
          msg= 'Password must not be less than 8 character'
      else:
            if password != confirm:
             msg= 'password not correct'
             return redirect(url_for('/user'))
            else:
              if not username or not password or not name or not email or not phone or not type :
               msg= 'No field must be empty'
              else:
                  # NOW CHECK FOR DOUBLE ENTRYING OR REPETATION
               if request.method == 'POST' and 'username' in request.form and 'password' in request.form and 'email' in request.form:
                 username = request.form['username']
                 password = request.form['password']
                 email = request.form['email']
               
               Cur = MySQL.connection.cursor()
               Cur.execute('SELECT * FROM user WHERE Username = %s', (username,))
               user = Cur.fetchone()
               if user:
                msg = 'Account already exists!'
               elif not re.match(r'[^@]+@[^@]+\.[^@]+', email):
                msg = 'Invalid email address!'
               elif not re.match(r'[A-Za-z0-9]+', username):
                msg = 'Username must contain only letters and numbers!'
               elif not username or not password or not email:
                msg = 'Please fill out the form!'
               else: 
                cur =MySQL.connection.cursor()
                cur.execute('INSERT INTO user(Username,Password,Name,Email,Phone,Accesstype)VALUES(%s,%s,%s,%s,%s,%s)',(username,password,name,email,phone,type))
                MySQL.connection.commit()
                cur.close()
                msg='form submitted successfully'
        #return  redirect(url_for('feedback'))  

 return render_template('Userform.html',msg=msg)
#....................................................

# Building/ creating a login form
# @app.route('/login',methods=['POST','Get'])
# def login():

@app.route('/login', methods=['GET','POST'])
def login():
   msg = ''
   if request.method == "GET":
      msg = 'Incorrect username/password!'
      return render_template('login.html', msg=msg)
   else:
      username = request.form['username']
      password = request.form['password']   
      Type   = request.form['Access']
      cursor = MySQL.connection.cursor()
      cursor.execute('SELECT * FROM user WHERE Username=%s AND Password=%s',(username,password))
      user = cursor.fetchall()
      print("User from database ==> ",user)
      cursor.close()
      if user:
         session['loggedin'] = True
         # session['id'] = int(user['id'])
         # session['username'] = user['Username']
         # session['password'] = user['Password']
         # session['Type']     = user['Accesstype']
         # session['name']     = user['Name']
         msg = 'Logged in successfully !'
         redirect(url_for("dashboard"))
         return render_template('AdminDash.html', msg=msg)
      else:
         print("wrong login details")
         return render_template('login.html')
            #  return render_template('AdminDash.html', msg= 'Logged in successfully !')


@app.route('/logout')
def logout():
    session.pop('loggedin', None)
    session.pop('id', None)
    session.pop('username', None)
    return redirect(url_for('login'))
#  return render_template('login.html')

  
# continue
@app.route('/dashboard')
def dashboard():
      return render_template('AdminDash.html',)  
#..............................................................

# build the paymentrequest input form for POST record
@app.route('/payrequest',methods=['POST','GET'])
def paymentRRR():
   if request.method== 'POST':
      idk = request.form.get('Id')
      code = ((idk/0.5)*100)/0.05
      stat = (code + idk)*100
      stacode = request.form.get('statuecode')
      AcctNo = request.form.get('AccountNo')
      Surnname = request.form('surname')
      firstname= request.form('first')
      other = request.form('other')
      AcctName = request.form.get('AccountName')
      # appname = Surnname " + " firstname "+" other
      AppName  = request.form.get('surName'+'firstname'+'other')
      gsm     = request.form.get('phone')
      email    = request.form.get('email')
      address = request.form.get('address')
      metertype = request.form.get('metertype')
      region = request.form.get('region')
      discode  =request.form.get('discode')
      requestref = request.form.get('reqRef')
      paymentRRR = request.form.get('payRRR')

      cur = MySQL.connection.cursor()
      cur.execute('INSERT INTO paymentrequest(id,StatusCode, AppName,AccountNo,AccountName,Phone,Email,Address,Metertype,Region,Disco_code,RequestRef(RRR))VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s),(idk,stacode,AcctNo,custName,gsm,email,address,metertype,region,discode,requestref,paymentRRR)')
      cur.execute('INSERT INTO installationmaster(id,AccountNo,AccountName,ApplicantName,Address,Phone1,Region,Phone2,Area,Feeder,DtName,Dtcode,Metertype,Transformer,PendingSince,Statue,Installedby)(VALUES(%s,)')
      # used the field to update another table
      
      MySQL.connection.commit()
      cur.close()


      
   
   return render_template('Request.html')
#.......................................................

# build the payment notification archive
@app.route('/payment',methods=['POST','GET'])
def payment():
   if request.method =='POST':
      acctNo = request.form.get('accountNum')
      cur= MySQL.connection.cursor()
      query = ('SELECT(id,accountNo,custname,address,phone,email FROM paymentrequest WHERE AccountNO = acctNo)')
      cur.execute(query,cur)
      

   return render_template('payment.html')
#.............................................................

#build the installation details
@app.route('/installation',methods=['Post','Get'])
def installation():
   return render_template('installation.html')

#.........................................................

# build the disco code setting
@app.route('/disco',methods=['POST','GET'])
def code():
   if request.method =='POST':
      dcode = request.form.get('code')
      dcoName= request.form.get('disconame')
      acrony = request.form.get('acromy')
      cur =MySQL.connection.cursor()
      cur.execute('INSERT INTO disco_code(code,DiscoName,Acromy)VALUES(%s,%s,%s),(dcode,dcoName,acrony)')
      MySQL.connection.commit()
      cur.close()
      
   return render_template('discode.html')

#.................................................................

#build the feeder table setting
@app.route('/feeder',methods=['POST','GET'])
def feeder():
   if request.method=='POST':
      feeder = request.form.get('feeder')
      transformer = request.form.get('transformer')
      transformerkva = request.form.get('transformerKVA')
      cur = MySQL.connection.cursor()
      cur.execute('INSERT INTO feeder(feederName,Transformer,transformerKVA)VALUES(%s,%s,%s),(feed,transName,transKVA)')
      MySQL.connection.commit()
      cur.close()
      
   return render_template('feeder.html')




if __name__=="__main__":
   app.run(debug=True,port=5000)
