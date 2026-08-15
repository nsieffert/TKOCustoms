from flask import render_template
from flask import Flask, request


app = Flask(__name__)
application = app

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/home')
def home():
    return render_template('home.html')


@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/knives')
def knives():
    return render_template('knives.html')

@app.route('/sheaths')
def sheaths():
    return render_template('sheaths.html')

@app.route('/holsters')
def holsters():
    return render_template('holsters.html')


@app.route('/more')
def more():
    return render_template('more.html')




if __name__ == '__main__':
    app.run(debug=True)