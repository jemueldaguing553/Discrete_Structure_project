from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
import main

app = Flask(__name__)
app.secret_key = 'cc212-midterm-project-secret-key'

def current_user():
    username=session.get('username')
    if username in main.users: return username,main.users[username]
    return None,None

def login_required(view):
    @wraps(view)
    def wrapped(*args,**kwargs):
        if not current_user()[0]: flash('Please log in first.','error'); return redirect(url_for('index'))
        return view(*args,**kwargs)
    return wrapped

def role_required(*roles):
    def decorator(view):
        @wraps(view)
        def wrapped(*args,**kwargs):
            username,user=current_user()
            if not username: flash('Please log in first.','error'); return redirect(url_for('index'))
            if user['role'] not in roles: flash('You do not have permission to open that page.','error'); return redirect(url_for('dashboard'))
            return view(*args,**kwargs)
        return wrapped
    return decorator

@app.route('/',methods=['GET','POST'])
def index():
    if request.method=='POST':
        username=request.form.get('username','').strip(); password=request.form.get('password','')
        if main.login_logic(username,password): session['username']=username; flash('Login successful.','success'); return redirect(url_for('dashboard'))
        flash('Invalid username or password.','error')
    return render_template('index.html')

@app.route('/register',methods=['POST'])
def register():
    ok,msg=main.add_user(request.form.get('username','').strip(),request.form.get('name','').strip(),request.form.get('password',''),request.form.get('user_id','').strip(),request.form.get('role',''))
    flash(msg,'success' if ok else 'error'); return redirect(url_for('index'))

@app.route('/logout')
def logout(): session.clear(); flash('You have been logged out.','success'); return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    username,user=current_user(); return render_template('dashboard.html',username=username,user=user,facilities=list(main.FACILITY_INDEX))

@app.route('/profile')
@login_required
def profile():
    username,user=current_user(); return render_template('profile.html',username=username,user=user)

@app.route('/access',methods=['POST'])
@login_required
def access():
    username,user=current_user(); facility=request.form.get('facility','')
    if facility not in main.FACILITY_INDEX: flash('Invalid facility.','error'); return redirect(url_for('dashboard'))
    return render_template('access_result.html',username=username,user=user,result=main.check_access(username,facility))

@app.route('/users')
@role_required('Admin','Staff')
def users_page():
    username,user=current_user(); q=request.args.get('q','').strip()
    results=main.search_users(q) if q else [{'username':u,**d} for u,d in main.users.items()]
    return render_template('users.html',username=username,user=user,users=results,keyword=q)

@app.route('/admin/add-user',methods=['POST'])
@role_required('Admin')
def admin_add_user():
    ok,msg=main.add_user(request.form.get('username','').strip(),request.form.get('name','').strip(),request.form.get('password',''),request.form.get('user_id','').strip(),request.form.get('role',''))
    flash(msg,'success' if ok else 'error'); return redirect(url_for('users_page'))

@app.route('/admin/delete-user/<username>',methods=['POST'])
@role_required('Admin')
def admin_delete_user(username):
    ok,msg=main.delete_user(username); flash(msg,'success' if ok else 'error'); return redirect(url_for('users_page'))

@app.route('/matrix')
@login_required
def matrix():
    username,user=current_user(); return render_template('matrix.html',username=username,user=user,matrix=main.ACCESS_MATRIX,roles=main.ROLE_LIST,facilities=list(main.FACILITY_INDEX))

@app.route('/concepts')
@login_required
def concepts():
    username,user=current_user(); return render_template('concepts.html',username=username,user=user,data=main.get_concepts())

if __name__=='__main__': app.run(debug=True)
