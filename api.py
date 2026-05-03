from flask import Flask, request, jsonify
from main import password_check
app = Flask(__name__)

@app.route("/check/<password>",methods=["GET"])
def api(password):
    result = password_check(password)
    return jsonify(result)
if __name__ == '__main__':
    app.run(debug=True)
