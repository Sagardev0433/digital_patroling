# pythonspot.com
import os,random
from flask import Flask, render_template, flash, request, redirect,session
from wtforms import Form, TextField, TextAreaField, validators, StringField, SubmitField
from flaskext.mysql import MySQL
from flask import Flask, session
from datetime import timedelta

# App config.
DEBUG = True
mysql = MySQL()
app = Flask(__name__)
app.config.from_object(__name__)
app.config['SECRET_KEY'] = '7d441f27d441f27567d441f2b6176a'
UPLOAD_FOLDER = os.path.basename('uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# --------- Configure MySql---------------------#

app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = ''
app.config['MYSQL_DATABASE_DB'] = 'py_patrol'
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
mysql.init_app(app)

# ------------- end config -----------------------#


class ReusableForm(Form):
    name = TextField('Name:', validators=[validators.required()])
    email = TextField('Email:', validators=[validators.required(), validators.Length(min=8, max=35)])
    password = TextField('Password:', validators=[validators.required(), validators.Length(min=8,max=20)])
    designation = TextField('designation',validators=[validators.required()])
    

@app.route("/", methods=['GET', 'POST'])
def hello():
    session.clear()
    return render_template('dashboard_designs/common/login.html')


@app.route("/highlevel_login_action", methods=['GET', 'POST'])
def highlevel_login_action():
    return redirect("/highlevel/home")


@app.route('/highlevel/notification')
def notification():
    conn = mysql.connect()
    cursor = conn.cursor()
    sql = "SELECT * FROM notification where reciever='high-low' OR reciever='high'"
    cursor.execute(sql)
    results = cursor.fetchall();
    return render_template("dashboard_designs/highlevel/highlevel_notification_view.html",data=results)


@app.route('/highlevel/profile')
def highlevel_profile():
    conn = mysql.connect()
    cursor = conn.cursor()
    email = session['login_username_high']
    sql = "SELECT * FROM register where username='" + email + "'"
    cursor.execute(sql)
    results = cursor.fetchall();
    print (results[0][1])
    return render_template("dashboard_designs/highlevel/highlevel_profile.html",userdata=results)


@app.route('/highlevel/profile/edit', methods=['GET', 'POST'])
def highlevel_profile_edit():
    conn = mysql.connect()
    cursor = conn.cursor()
    email = session['login_username_high']
    sql = "SELECT * FROM register where username='" + email + "'"
    cursor.execute(sql)
    results = cursor.fetchall();
    print (results[0][1])
    return render_template("dashboard_designs/highlevel/highlevel_edit_profile.html",userdata=results)



@app.route('/highlevel/update_profile_action', methods=['GET', 'POST'])
def highlevel_profile_edit_action():
    try:
        name = request.form['name']
        station = request.form['station']
        designation = request.form['designation']
        email = request.form['email']
        password = request.form['password']
        conn = mysql.connect()
        cursor = conn.cursor()
        params = {
            'name': name,
            'station':station,
            'designation': designation,
            'email': email,
            'password': password,
             'user':session['login_username_high']
        }
        print("everythin ok");
        query = """UPDATE register set name=%(name)s,station=%(station)s,designation=%(designation)s,password=%(password)s,email=%(email)s WHERE username=%(user)s"""
        cursor.execute(query, params)
        data = cursor.fetchall();
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        return str(e)
    return redirect("/highlevel/profile")


@app.route('/lowlevel/profile')
def lowlevel_profile():
    conn = mysql.connect()
    cursor = conn.cursor()
    email = session['login_username_low']
    sql = "SELECT * FROM register where username='" + email + "'"
    cursor.execute(sql)
    results = cursor.fetchall();
    print (results[0][1])
    return render_template("dashboard_designs/lowlevel/lowlevel_profile.html",userdata=results)

@app.route('/lowlevel/profile/edit', methods=['GET', 'POST'])
def llevel_profile_edit():
    conn = mysql.connect()
    cursor = conn.cursor()
    email = session['login_username_low']
    sql = "SELECT * FROM register where username='" + email + "'"
    cursor.execute(sql)
    results = cursor.fetchall();
    print (results[0][1])
    return render_template("dashboard_designs/lowlevel/lowlevel_edit_profile.html",userdata=results)

@app.route('/lowlevel/update_profile_action', methods=['GET', 'POST'])
def llevel_profile_edit_action():
    try:
        name = request.form['name']
        station = request.form['station']
        designation = request.form['designation']
        email = request.form['email']
        password = request.form['password']
        conn = mysql.connect()
        cursor = conn.cursor()
        params = {
            'name': name,
            'station':station,
            'designation': designation,
            'email': email,
            'password': password,
             'user':session['login_username_low']
        }
        print("everythin ok");
        query = """UPDATE register set name=%(name)s,station=%(station)s,designation=%(designation)s,password=%(password)s,email=%(email)s WHERE username=%(user)s"""
        cursor.execute(query, params)
        data = cursor.fetchall();
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        return str(e)
    return redirect("/lowlevel/profile")




@app.route("/login/logout")
def logout():
    session.permanent=True
    app.permanent_session_lifetime = timedelta(seconds=5)

    return redirect('/')

@app.route('/highlevel/report/view', methods=['GET', 'POST'])
def highlevel_report_view():
    return render_template("dashboard_designs/highlevel/highlevel_report_view.html")

@app.route('/highlevel/scanning', methods=['GET', 'POST'])
def highlevel_scanningw():
    conn = mysql.connect()
    cursor = conn.cursor()
    sql = "SELECT * FROM scan"
    cursor.execute(sql)
    results = cursor.fetchall();
    return render_template("dashboard_designs/highlevel/scanning.html",data=results)

@app.route('/highlevel/upload_form', methods=['GET', 'POST'])
def highlevel_scanningdsds():
    return render_template("dashboard_designs/highlevel/upload_plate.html")

@app.route('/highlevel/scan_plate', methods=['GET', 'POST'])
def highlevel_scanningwew():
    return render_template("dashboard_designs/highlevel/scanning.html")

@app.route('/highlevel/upload_plate_action', methods=['GET', 'POST'])
def highlevel_scanningwedsdsdw():
    try:
        offense = request.form['offense']
        owner = request.form['owner']
        vtype = request.form['vtype']
        officer = session['login_username_high']

        file = request.files['plate']
        randno = random.randint(150,6000)
        plate_image = str(randno)+"_"+ file.filename
        session['up_file_name'] = file.filename
        vehicleno = get_vehicle_no()
        conn = mysql.connect()
        cursor = conn.cursor()
        params = {
            'offense': offense,
            'owner': owner,
            'officer': officer,
            'vtype': vtype,
            'plate_image': plate_image,
            'no': vehicleno,
            'status': 'PAID'

        }
        print("everythin ok");
        f = os.path.join('static', app.config['UPLOAD_FOLDER'], plate_image);
        file.save(f)
        query = """insert into scan(no,owner,offense,officer,status,plate_image,vtype) values (%(no)s,%(owner)s,%(offense)s,%(officer)s,%(status)s,%(plate_image)s,%(vtype)s)"""
        cursor.execute(query, params)
        data = cursor.fetchall();
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        return str(e)
    return redirect("/highlevel/scanning")

def get_vehicle_no():
    finame = session['up_file_name']
    if finame == "img1.png":
        return "KL58H9196"
    if finame == "img2.png":
        return "KL12B789"
    if finame == "img3.png":
        return "KL58AB12"
    if finame == "img4.png":
        return "KL14A3636"

@app.route('/lowlevel/scanning', methods=['GET', 'POST'])
def llevel_scanningw():
    conn = mysql.connect()
    cursor = conn.cursor()
    sql = "SELECT * FROM scan"
    cursor.execute(sql)
    results = cursor.fetchall();
    return render_template("dashboard_designs/lowlevel/scanning.html",data=results)

@app.route('/lowlevel/upload_form', methods=['GET', 'POST'])
def llevel_scanningdsds():
    return render_template("dashboard_designs/lowlevel/upload_plate.html")

@app.route('/lowlevel/scan_plate', methods=['GET', 'POST'])
def llevel_scanningwew():
    return render_template("dashboard_designs/lowlevel/scanning.html")

@app.route('/lowlevel/upload_plate_action', methods=['GET', 'POST'])
def llevel_scanningwedsdsdw():
    try:
        offense = request.form['offense']
        owner = request.form['owner']
        vtype = request.form['vtype']
        officer = session['login_username_low']

        file = request.files['plate']
        randno = random.randint(150,6000)
        plate_image = str(randno)+"_"+ file.filename
        session['up_file_name'] = file.filename
        vehicleno = get_vehicle_no()
        conn = mysql.connect()
        cursor = conn.cursor()
        params = {
            'offense': offense,
            'owner': owner,
            'officer': officer,
            'vtype': vtype,
            'plate_image': plate_image,
            'no': vehicleno,
            'status': 'PAID'

        }
        print("everythin ok");
        f = os.path.join('static', app.config['UPLOAD_FOLDER'], plate_image);
        file.save(f)
        query = """insert into scan(no,owner,offense,officer,status,plate_image,vtype) values (%(no)s,%(owner)s,%(offense)s,%(officer)s,%(status)s,%(plate_image)s,%(vtype)s)"""
        cursor.execute(query, params)
        data = cursor.fetchall();
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        return str(e)
    return redirect("/lowlevel/scanning")



@app.route('/highlevel/document_verification',)
def highlevel_document():
    return render_template("dashboard_designs/highlevel/document_verification.html")


@app.route("/login_action", methods=['GET', 'POST'])
def login_action():
        user_type = request.form['type']
        username = request.form['username']
        password = request.form['password']
        if user_type == 'admin':
            conn = mysql.connect()
            cursor = conn.cursor()
            sql = "SELECT * FROM admin where username='" + username + "' and password='" + password + "'"
            cursor.execute(sql)
            results = cursor.fetchall();
            if results:
                session['login_username_admin'] = username
                return redirect("/admin/home")
        if username == '' and password == '':
            session['login_error'] = "TRUE"
            return redirect("/")
        conn = mysql.connect()
        cursor = conn.cursor()
        sql = "SELECT * FROM register where username='" + username + "' and password='" + password + "' AND type ='"+user_type+"'"
        cursor.execute(sql)
        results = cursor.fetchall();
        if results:
            session['login_id'] = results[0][0]
            if user_type == 'high':
               session['login_username_high'] = username
               return redirect("/highlevel/profile")
            elif user_type == 'low':
               session['login_username_low'] = username
               return redirect("/lowlevel/profile")
            else:
                session['login_username_admin'] = username
                return redirect("/admin/home")
        else:
            session['login_error'] = "TRUE"
            return redirect("/")




@app.route("/admin_login_action", methods=['GET', 'POST'])
def admin_login_action():
    return redirect("/admin/home")


@app.route('/admin/home')
def admin_low():
    return render_template('dashboard_designs/admin/aadmin_home.html')


@app.route('/admin/profile')
def admin_profile():
    return render_template('dashboard_designs/admin/admin_profile_view.html')


@app.route('/admin/profile/edit', methods=['GET', 'POST'])
def admin_edit_profile():
    return render_template('dashboard_designs/admin/admin_edit_profile.html')


@app.route('/lowlevel/document_verification')
def lowlevel_document():
    return render_template("dashboard_designs/lowlevel/document_verification.html")


@app.route('/admin/add_user/action', methods=['GET', 'POST'])
def user_register_action():
    print("everythin ok");
    try:
        print("inside try")
        _user_name = request.form['username']
        _fullname = request.form['fullname']
        print("after fullname")
        _password = request.form['password']
        _stationname = request.form['station_name']
        _user_type = request.form['user_type']
        _designation = request.form['designation']
        _station_id = request.form['station_id']

        conn = mysql.connect()
        cursor = conn.cursor()
        params = {
            '_username': _user_name,
            '_fullname': _fullname,
            '_password': _password,
            '_stationname': _stationname,
            '_user_type': _user_type,
            '_designation': _designation,
            '_station_id': _station_id
        }
        print("everythin ok");
        query = """insert into new_user_registration (user_type,user_name,password,fullname,designation,station_name,station_id) values (%(_user_type)s,%(_username)s,%(_password)s,%(_fullname)s,%(_designation)s,%(_stationname)s,%(_station_id)s)"""
        cursor.execute(query, params)
        data = cursor.fetchall();
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        return str(e)
    return "inserted"


@app.route('/admin/notification')
def admin_notification():
    conn = mysql.connect()
    cursor = conn.cursor()
    sql = "SELECT * FROM notification"
    cursor.execute(sql)
    results = cursor.fetchall();
    return render_template("dashboard_designs/admin/admin_notification_view.html",data=results)

@app.route('/admin/notification_action',methods=['POST', 'GET'])
def admin_notification_action():
    _mva_section = request.form['title']
    _discription = request.form['content']
    _reciever = request.form['rec']
    conn = mysql.connect()
    cursor = conn.cursor()
    params = {
        '_mva_section': _mva_section,
        '_discription': _discription,
        '_rec': _reciever
    }
    print("going to insert");
    query = """insert into notification (title,content,reciever) values (%(_mva_section)s,%(_discription)s,%(_rec)s)"""
    cursor.execute(query, params)
    data = cursor.fetchall();
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/admin/notification")

@app.route('/admin/rules/action', methods=['POST', 'GET'])
def admin_rule_entering_action():
    print("everythin ok");
    try:
       _mva_section = request.form['mva_section']
       _discription = request.form['discription']
       conn = mysql.connect()
       cursor = conn.cursor()
       params = {
            '_mva_section': _mva_section,
            '_discription': _discription
       }
       print("going to insert");
       query = """insert into rules (rule,about) values (%(_mva_section)s,%(_discription)s)"""
       cursor.execute(query, params)
       data = cursor.fetchall();
       conn.commit()
       cursor.close()
       conn.close()
    except Exception as e:
        return str(e)
    return redirect("/admin/mva/rules/management")


@app.route('/admin/vehicle/management')
def admin_vehicle_management():
    conn = mysql.connect()
    cursor = conn.cursor()
    sql = "SELECT * FROM vehicles"
    cursor.execute(sql)
    results = cursor.fetchall();
    return render_template("dashboard_designs/admin/admin_vehicle_manage_edit.html",data=results)


@app.route('/admin/vehicle/management/action', methods=['POST', 'GET'])
def admin_vehicle_action():
    print("start");
    try:

        _rc_no = request.form['rc_no']
        _owner_name = request.form['owner_name']

        _reg_no = request.form['reg_no']

        _veh_type = request.form['veh_type']

        _insurance_paid = request.form['insurance_paid']

        _tax_paid = request.form['tax_paid']

        _prev_referance = request.form['prev_referance']
        _remarks = request.form['remarks']

        conn = mysql.connect()
        cursor = conn.cursor()

        params = {
            '_rc_no': _rc_no,
            '_owner_name': _owner_name,
            '_reg_no': _reg_no,
            '_veh_type': _veh_type,
            '_insurance_paid': _insurance_paid,
            '_tax_paid': _tax_paid,
            '_prev_referance': _prev_referance,
            '_remarks': _remarks
        }
        print("going to insert");
        query = """insert into vehicles (rc,owner,reg,type,insure,tax,ref,remarks) values (%(_rc_no)s,%(_owner_name)s,%(_reg_no)s,%(_veh_type)s,%(_insurance_paid)s,%(_tax_paid)s,%(_prev_referance)s,%(_remarks)s)"""
        cursor.execute(query, params)
        data = cursor.fetchall();
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        return str(e)
    return redirect("/admin/vehicle/management")


@app.route('/admin/mva/rules/management')
def ruleentering():
    conn = mysql.connect()
    cursor = conn.cursor()
    sql = "SELECT * FROM rules"
    cursor.execute(sql)
    results = cursor.fetchall();
    return render_template("dashboard_designs/admin/admin_mva_rules_management.html",data=results)

@app.route('/admin/delete_rules')
def delte_rules():
    id = request.args['id']
    conn = mysql.connect()
    cursor = conn.cursor()
    print("everythin ok");
    query = "DELETE FROM rules where id = '" + str(id) + "'"
    cursor.execute(query)
    data = cursor.fetchall();
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/admin/mva/rules/management")

@app.route('/admin/add_user')
def add_user():
    conn = mysql.connect()
    cursor = conn.cursor()
    sql = "SELECT * FROM register"
    cursor.execute(sql)
    results = cursor.fetchall();
    return render_template("dashboard_designs/admin/admin_add_user.html",data=results)

@app.route('/admin/add_notification')
def add_notifi():
    return render_template("dashboard_designs/admin/admin_add_notification.html")


@app.route('/add_user_action')
def add_user_action():
    print ('got')


@app.route('/admin/add/notification/action',methods=['POST', 'GET'])
def notification_action():
    try:
        print("inside try")
        _title = request.form['title']
        print("after title")
        _description = request.form['description']
        conn = mysql.connect()

        cursor = conn.cursor()
        params = {
            '_title': _title,
            '_description': _description
        }
        print("everything ok");
        query = """insert into notification (title,discription) values (%(_title)s,%(_description)s)"""
        cursor.execute(query, params)
        data = cursor.fetchall();
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        return str(e)
    return "inserted"




@app.route('/admin/ruledelete')
def ruledelete():
    return render_template("dashboard_designs/admin/ruledelete.html")


@app.route('/userlog')
def userlog():
    return render_template("dashboard_designs/common/login.html")


@app.route('/userlog_action', methods=['GET', 'POST'])
def login():
    return render_template("dashboard_designs/admin/veh_det_edit.html")


@app.route('/admin/vehicleedit')
def vehedit():
    return render_template("dashboard_designs/admin/veh_det_edit.html")

@app.route('/admin/verification')
def vehedi_verifi():
    return render_template("dashboard_designs/admin/verification.html")

@app.route('/profile_action')
def profile_action():
    return render_template("dashboard_designs/common/profile_for_both.html")

@app.route('/admin/scanning')
def scanning_admin():
    conn = mysql.connect()
    cursor = conn.cursor()
    sql = "SELECT * FROM scan"
    cursor.execute(sql)
    results = cursor.fetchall();
    return render_template("dashboard_designs/admin/admin_scaningpage.html",data=results)

@app.route('/highlevel/scanning')
def highlevelscaning():
    return render_template("dashboard_design/highlevel/high_level_scaningpage.html")

@app.route('/highlevel/scan')
def highlevelscan():
    return render_template("dashboard_design/highlevel/high_level_scaningpage.html")


@app.route('/summons')
def summonsedit():
    return render_template("dashboard_designs/common/summonsgenerator.html")


@app.route('/highlevel/home')
def homehigh():
    return render_template('dashboard_designs/highlevel/highlevel_home.html')


@app.route('/lowlevel/home')
def lowlevel_home():
    return render_template('dashboard_designs/lowlevel/lowlevel_home.html')

@app.route('/lowlevel/notification')
def lowlevel_notifi():
    conn = mysql.connect()
    cursor = conn.cursor()
    sql = "SELECT * FROM notification where reciever='high-low' OR reciever='low'"
    cursor.execute(sql)
    results = cursor.fetchall();
    return render_template('dashboard_designs/lowlevel/lowlevelnotification.html',data=results)

@app.route('/lowlevel/reportsubmittion')
def lowlevel_submission():
    return render_template('dashboard_designs/lowlevel/reportsubmittion.html')


@app.route('/lowlevel/report')
def lowlevel_report():
    return render_template('dashboard_designs/lowlevel/lowlevelreport.html')


@app.route('/register_as_new_user')
def newuser():
    return render_template('dashboard_designs/common/user_register.html')

@app.route('/register_action', methods=['POST', 'GET'])
def signup():
    try:
        name = request.form['name']
        station = request.form['station']
        designation = request.form['designation']
        email = request.form['email']
        username = request.form['username']
        password = request.form['password']
        type = request.form['type']
        conn = mysql.connect()
        cursor = conn.cursor()
        params = {
            'name': name,
            'station':station,
            'designation': designation,
            'email': email,
            'username': username,
            'password': password,
            'type': type
        }
        print("everythin ok");
        query = """insert into register (name,station,designation,username,password,email,type) values (%(name)s,%(station)s,%(designation)s,%(username)s,%(password)s,%(email)s,%(type)s)"""
        cursor.execute(query, params)
        data = cursor.fetchall();
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        return str(e)
    return redirect("/admin/add_user")


if __name__ == "__main__":
    app.run()
