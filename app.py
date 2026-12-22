
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    message = "Welcome to Flask Application!"
    return render_template('welcome.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)

