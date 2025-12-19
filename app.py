from flask import Flask
#from database import create_table

app = Flask(__name__)

#create_table()

@app.route("/")
def home():
    return "Interview Question Generator Running"

if __name__ == "__main__":
    app.run(debug=True)
