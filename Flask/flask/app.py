

from flask import Flask

#wsgi application
app=Flask(__name__)


@app.route("/")
def welcome():
    return "welcome to flask page.this one is amezing... commit by aritra  "



@app.route("/index")
def index():
    return "welcome to index page  "



if __name__=="__main__":
    app.run(debug=True)



