#import os

from flask import Flask, send_file, request, jsonify, session, redirect, url_for
from flask_session import Session
#from cachelib import FileSystemCache
#import json
from waitress import serve

app = Flask(__name__)
app.config["SECRET_KEY"] = "68822742e769d2d54591f9313acb075565305194c29831ec858ffed318d116e6" 
#temp random key for development only, change for production. Can also use
#os.environ.get("FLASK_SECRET_KEY", "dev-only-change-me")
#In production, set FLASK_SECRET_KEY permanently in the environment and enable SESSION_COOKIE_SECURE=True; 
# #changing the key invalidates existing sessions.
app.config["SESSION_TYPE"] = "filesystem"
app.config["SESSION_FILE_DIR"] = r"C:\Apps\DH\flask_sessions"

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SECURE"] = False #True #for production, set to True if using HTTPS
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

Session(app)

@app.route("/")
def home():
    return "<h1>Hello from Windows 10</h1><p>Running lightweight on Waitress.</p>"

@app.route("/dh")
def designHelperMainPage():
    # Always render the form; JavaScript restores and locks submitted values.
    return send_file('static/design_helper.html')
 
@app.route("/chathistory")
def getChatHistory():
    #refer to the old session data if needed
    init_req = session.get("client_initial_request")
    test_responses = session.get("test_responses", [])
    return jsonify(client_initial_request=init_req, test_responses=test_responses)

@app.route("/clear-session", methods=["POST"])
def clear_session():
    session.clear()
    return redirect(url_for("designHelperMainPage"))
#send_from_directory(app.static_folder, "homepage.html")

@app.route("/submit", methods=["POST"])
def submit():
    form_data = request.form.to_dict(flat=False)
 
    if not form_data:
        return jsonify(error="Please fill out all fields."), 400

    session["client_initial_request"] = form_data

    test_response = {"response": "Your idea is ugly", "imagelink": r"C:\Apps\DH\tst.png"}
    session["test_responses"] = [test_response]
    return redirect(url_for("designHelperMainPage"))
@app.route("/followup", methods=["POST"])
def followup():
    form_data = request.form.to_dict(flat=False)
    folloUpForm = form_data.get("followup")
    if not folloUpForm or not folloUpForm[0].strip():
        return redirect(url_for("designHelperMainPage"))#TODO better way?
    # Process the follow-up data as needed
    #additional_requirements = session.get("additional_requirements", [])
    additional_requirement = form_data.get("followup", "")
   # session["additional_requirements"] = additional_requirements
    test_response = {"additional_requirement": additional_requirement, 
                     "response": "Much better version", "imagelink": r"C:\Apps\DH\tst.pdf"}
    session["test_responses"].append(test_response)
    return redirect(url_for("designHelperMainPage"))

@app.route("/approve_sketch", methods=["POST"])
def approve_sketch():
    # Process the approval data as needed
    test_response = {"response": "Presenting a sewing pattern as pdf", "filelink": r"C:\Apps\DH\tst.pdf"}
    session["test_responses"].append(test_response)
    return redirect(url_for("designHelperMainPage"))


if __name__ == "__main__":
    # For deployment, use: 
    #serve(app, host="127.0.0.1", port=8000)#, no debug=True)
    app.run(host="127.0.0.1", port=8000, debug=True)