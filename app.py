from flask import Flask, render_template, redirect, jsonify
from flask import Flask, request, render_template_string
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os


app = Flask(__name__)
application = app

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/knives')
def knives():
    return render_template('knives.html')

@app.route('/leather')
def leather():
    return render_template('leather.html')


if __name__ == '__main__':
    app.run(debug=True)