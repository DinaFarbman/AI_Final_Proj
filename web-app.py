from flask import Flask, send_file, request, jsonify
from cachelib import FileSystemCache
#import json
from waitress import serve

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello from Windows 10</h1><p>Running lightweight on Waitress.</p>"

@app.route("/dh")
def designHelper():
    return send_file('static/design_helper.html')
#send_from_directory(app.static_folder, "homepage.html")


@app.route("/submit", methods=["POST"])
def submit():
    form_data = request.form.to_dict(flat=False)
    #print(json.dumps(form_data, indent=2))

    #message = request.form.get("message", "").strip()

    if not form_data:
        return jsonify(error="Please fill out all fields."), 400

    return jsonify(received=form_data)

if __name__ == "__main__":
    # For deployment, use: 
    #serve(app, host="127.0.0.1", port=8000)#, no debug=True)
    app.run(host="127.0.0.1", port=8000, debug=True)