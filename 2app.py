from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database configuration (SQLite file will be created in same folder)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

# User model (table structure)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)

    def __repr__(self):
        return f"<User {self.name}>"

@app.route('/create')
def create_users():
    # Create tables
    db.create_all()

    # Insert 3 users
    user1 = User(name="Hamza Ahmad", email="hamza@example.com")
    user2 = User(name="Ali Khan", email="ali@example.com")
    user3 = User(name="Sara Malik", email="sara@example.com")

    db.session.add_all([user1, user2, user3])
    db.session.commit()

    return "3 users inserted successfully!"

@app.route('/users')
def get_users():
    users = User.query.all()
    result = ""
    for user in users:
        result += f"ID: {user.id}, Name: {user.name}, Email: {user.email}<br>"
    return result

if __name__ == "__main__":
    app.run(debug=True)
