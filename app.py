import flask as f
import sqlite3

app = f.Flask(__name__, static_folder='static')
app.secret_key = "6359243919b1200a7cb2ff83c55ba417" #  ça passe 
global query
query = ""

def gen_mem_db():
    conn = sqlite3.connect(':memory:', check_same_thread=False)
    cursor = conn.cursor()

    cursor.execute("CREATE TABLE adminDBtable (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO adminDBtable (username, password) VALUES (?, ?) ", ("admin", "S_P3rSicreteP3asseworde%%"))
    cursor.execute("CREATE TABLE agents (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, description TEXT)")
    cursor.execute('INSERT INTO agents (name, description) VALUES (?, ?)', ("Dimitri Ieba", "Network walker - Main Hacker and dev of the XSS"))
    cursor.execute('INSERT INTO agents (name, description) VALUES (?, ?)', ("Viktor", "The Secret Shadow - master of trickery and hidden communication"))
    conn.commit()
    
    return conn


db = gen_mem_db()


@app.route('/add_agent', methods=["GET", "POST"])
def add_agent():
    if not f.session.get('authenticated'): # That's what the secret_key is for
        return f.redirect(f.url_for("login"))
    elif f.request.method == "GET":
        return f.render_template("add_agent.html")
    else:
        try:
            name = f.request.form["name"]
            desc = f.request.form["description"]
            cursor = db.cursor()
            cursor.execute('INSERT INTO agents (name, description) VALUES (?, ?) ', (name, desc))
            db.commit()
            return f.render_template('add_agent.html')
        except:
            return f.render_template('add_agent.html',msg="unexpected error might need to contact an admin")

@app.route('/', methods=["GET"])
def index():
    global query
    id = f.request.args.get('id', '0')
    query = f"SELECT name, description FROM agents WHERE id={id}"
    
    try:
        cursor = db.cursor()
        cursor.execute(query)
        res = cursor.fetchall()
        rows = ""
        if len(res)>0:
            for agent in res:
                rows += f"<tr><td>{agent[0]}</td><td>{agent[1]}</td></tr>"
    except Exception as e:
        print(e)
        rows = f"<h3>Erreur SQL</h3><p>{{{{ msg }}}}</p>"
    full_template = f"""
        <!DOCTYPE html>
            <html lang="fr">
                <head>
                    <meta charset="UTF-8">
                        <title>Connexion - CTF</title>
                    <link rel="stylesheet" href="{{{{ url_for('static', filename='styles.css') }}}}">
                </head>
        <body>
            <nav><a href="/login">login</a> | <a href="/dashboard">dashboard</a></nav>
                <h3>Agent database</h3>
                <form method="get" action="/">
                    <input type=number name="id">
                </form>
                <a href="/view-result"> click here to view the search results </a>
        </body>
        </html>
    """
    return f.render_template_string(full_template)


@app.route('/view-result', methods=["GET"])
def view_result():
    try:
        cursor = db.cursor()
        cursor.execute(query)
        res = cursor.fetchall()
        rows = ""
        if len(res)>0:
            for agent in res:
                rows += f"<tr><td>{agent[0]}</td><td>{agent[1]}</td></tr>"
    except Exception as e:
        print(e)
        rows = f"<h3>Erreur SQL</h3><p>{{{{ msg }}}}</p>"
    full_template = f"""
        <!DOCTYPE html>
            <html lang="fr">
                <head>
                    <meta charset="UTF-8">
                        <title>Connexion - CTF</title>
                    <link rel="stylesheet" href="{{{{ url_for('static', filename='styles.css') }}}}">
                </head>
        <body>
            <nav><a href="/login">login</a> | <a href="/dashboard">dashboard</a></nav>
                <h3>Agent database</h3>
                <table>
                    <tr><th>agent</th><th>description</th></tr>
                        {rows}  </table>
        </body>
        </html>
    """

    return f.render_template_string(full_template)





@app.route('/login', methods=["GET", "POST"])
def login():
    if f.request.method == "GET":
        return f.render_template("login.html")
    else:

        username = f.request.form.get("username")
        password = f.request.form.get("password")
        if username == "admin" and password == "S_P3rSicreteP3asseworde%%": # teehee en vrai faudrait refaire une query mais vu que c'est pas injectable c'est ok 
            f.session['authenticated'] = True
            return f.redirect(f.url_for('dashboard'))
        else:
            return f.render_template('login.html', msg="wrong password")

@app.route('/forgot_password', methods=["GET"])
def forgor():
    return f.render_template('forgot_password.html')

@app.route('/dashboard', methods=["GET"])
def dashboard():
    if not f.session.get('authenticated'):
        return f.redirect(f.url_for('login'))
    else:
        return f.render_template('dashboard.html')


def main():
        app.run("0.0.0.0", 5000)

if __name__ == '__main__':
    main()
