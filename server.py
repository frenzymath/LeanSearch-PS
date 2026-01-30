from flask import Flask, jsonify, request

from util import RequestUtil
from worker import PremiseSelector

app = Flask(__name__)

premise_selector = PremiseSelector()
premise_selector.init_model()


@app.route("/retrieve_premises", methods=["POST"])
def to_formal_statement():
    data = request.get_json()
    if not data or "query" not in data:
        return jsonify(RequestUtil.gen_fail_data("Missing param 'query'")), 400
    num = data.get("num_results", 10)
    related_theorems = premise_selector.retrieve(data["query"], num=num)
    return jsonify(related_theorems[0]), 200


@app.route("/retrieve_premises_batch", methods=["POST"])
def retrieve_premises_batch():
    data = request.get_json()
    if not data or "queries" not in data:
        return jsonify(RequestUtil.gen_fail_data("Missing param 'queries'")), 400
    num = data.get("num_results", 10)
    batch_related_theorems = premise_selector.retrieve(data["queries"], num=num)
    return jsonify(batch_related_theorems), 200


# Start http server
if __name__ == "__main__":
    print("start server on 8080")
    app.run(host="0.0.0.0", port=8080, debug=False, use_reloader=False)
