from flask import Flask, request, render_template, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'secret-key'

# Dummy users and products
users = {"admin": "password123"}
products = ["Laptop", "Smartphone", "Headphones", "Camera", "Smartwatch"]


# Function to log activity to file
def log_to_file(content):
    with open("user_activity_log1.txt", "a") as f:
        f.write(content + "\n")


@app.route('/', methods=['GET', 'POST'])
def login():
    if 'username' in session:
        return redirect(url_for('home'))
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username in users and users[username] == password:
            session['username'] = username
            log_to_file(f"Login - Username: {username}")
            return redirect(url_for('home'))
        else:
            error = "Invalid login"
    return render_template("login.html", error=error)


@app.route('/home', methods=['GET', 'POST'])
def home():
    if 'username' not in session:
        return redirect(url_for('login'))
    search_results = []
    if request.method == 'POST':
        search_query = request.form.get('search_query')
        search_results = [p for p in products if search_query.lower() in p.lower()]
        log_to_file(f"Product Search by {session['username']}: {search_query}")
    return render_template("home.html", username=session['username'], search_results=search_results)


@app.route('/search', methods=['POST'])
def search():
    return home()


@app.route('/payment', methods=['GET', 'POST'])
def payment():
    if 'username' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        card_number = request.form.get('card_number')
        expiry = request.form.get('expiry')
        cvv = request.form.get('cvv')
        log_to_file(f"Payment by {session['username']}: Card={card_number}, Expiry={expiry}, CVV={cvv}")
        return render_template("confirmation.html")  # show confirmation
    return render_template("payment.html")


@app.route('/logout')
def logout():
    username = session.pop('username', None)
    log_to_file(f"Logout - Username: {username}")
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)
