from flask import Flask,render_template,request
app = Flask(__name__)

@app.route('/')

def registration():
    return render_template('register.html')

@app.route('/login')
def login():
    return render_template('login.html',methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('name')
        password = request.form.get('password')
        return render_template('registration.html',name=username,password=password)

if __name__ == '__main__':
    app.run(debug=True)