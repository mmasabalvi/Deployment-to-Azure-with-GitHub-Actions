
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
	return render_template('home.html')

@app.route('/about')
def about():
	return render_template('about.html')

# New /hello route
@app.route('/hello')
def hello():
	return "Hello from Azure!"

if __name__ == '__main__':
	app.run(debug=True)
