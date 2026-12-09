from flask import Flask

app=Flask(__name__)

@app.route("/",methods=["GET"])
def index():
    return {"message":"Flask app"}

if __name__=="__main__":
    app.run(debug=True)


# Without debug mode, Flask does not automatically reload
# when the source code changes. Manual restart is required.
# python3 -m flask --app app run
# python3 -m flask --app app run --debug