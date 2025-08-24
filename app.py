from flask import Flask

# create the Flask app
app = Flask(__name__)

# route for home page
@app.route('/')
def home():
    return "Hello Home"

# route for about page
@app.route('/about')
def about():
    return "Hello About"

# run the app
if __name__ == "__main__":
    app.run(debug=True)
