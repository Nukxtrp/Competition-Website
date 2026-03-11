import flask 
from flask import *
import sqlite3

app = flask.Flask(__name__)
app.secret_key = 'BigBadBarry'

@app.context_processor
def inject_user():
    return {'username': session.get('username')}
 
@app.route('/', methods=['GET', 'POST'])
def home():
       return render_template('home.html')

@app.route('/home2', methods=['GET', 'POST'])
def home2():
    if request.method == 'POST':
        Name_input = request.form['Name']
        College_input = request.form['College']

        conn = sqlite3.connect('AI Site.db')
        c = conn.cursor()
        c.execute("INSERT INTO polls (Name, College) VALUES (?, ?)", (Name_input, College_input))
        conn.commit()
        conn.close()
    
    conn = sqlite3.connect('AI Site.db')
    c = conn.cursor()
    c.execute("SELECT College, COUNT(*) as count FROM polls GROUP BY College ORDER BY count DESC")
    leaderboard = c.fetchall()
    conn.close()
    
    return render_template('home_page2.html', leaderboard=leaderboard)
 
@app.route('/About', methods=['GET', 'POST'])
def About():
       return render_template('AboutUs.html')

@app.route('/Classroom_Companion', methods=['GET', 'POST'])
def Classroom_Companion():
       return render_template('AIAsAClassroomCompanion.html')

@app.route('/A_Debate', methods=['GET', 'POST'])
def A_Debate():
       return render_template('AIAsADebate.html')

@app.route('/Contact', methods=['GET', 'POST'])
def Contact():
       if request.method == 'POST':
        Name_input = request.form['name']
        Email_input = request.form['email']
        College_input = request.form['college']
        Message_input = request.form['message']

        conn = sqlite3.connect('AI Site.db')
        c = conn.cursor()
        c.execute("INSERT INTO [Contact Us] (Name, Email, College, Message) VALUES (?, ?, ?, ?)", (Name_input, Email_input, College_input, Message_input))
        conn.commit()
        conn.close()
       return render_template('ContactUs.html')

@app.route('/Understanding_AI', methods=['GET', 'POST'])
def Understanding_AI():
       return render_template('UnderstandingAI.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
       if request.method == "POST":
        username_input = request.form['Username'] 
        password_input = request.form['Password']
        
        conn = sqlite3.connect('AI Site.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE Username = ? AND Password = ?", (username_input, password_input))
        user = c.fetchone()
        conn.close()

        if user:
            session['username'] = username_input
            flash("Login successful!") 
            return redirect(url_for("home"))
        else:
            flash("Username or Password are incorrect") 
            return render_template("login.html")

       return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
       if request.method == "POST":
              username = request.form['Username']
              password = request.form['password']
              email = request.form['Email']

              print(f"DEBUG: Received Username: {username}, Password Length: {len(password)}, Email: {email}")

              try:
                     conn = sqlite3.connect('AI Site.db')
                     c = conn.cursor()
                     c.execute("INSERT INTO users (Username, Password, Email) VALUES (?, ?, ?)", (username, password, email))
                     conn.commit()
                     conn.close()
                     flash("Registration successful! Please log in.")
                     return redirect(url_for('login'))
              except sqlite3.IntegrityError as e:
                     flash("Username already exists. Please choose a different one.")
                     return redirect(url_for('register'))
              except Exception as e:
                     print(f"DEBUG: An unexpected error occurred: {e}")
                     flash("An unexpected error occurred during registration.")
                     return redirect(url_for('register'))
        
       return render_template('register.html')

@app.route('/as_a_superpower', methods=['GET', 'POST'])
def as_a_superpower():
       return render_template('AIAsASuperpower.html')

@app.route('/logout')
def logout():
    session.pop('username', None) 
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))

if __name__ == '__main__':
         app.run(debug=True)