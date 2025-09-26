from flask import Flask, render_template, request, redirect, url_for
from blockchain import Blockchain

app = Flask(__name__)
supply_chain = Blockchain()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        from_user = request.form["from_user"]
        to_user = request.form["to_user"]
        product = request.form["product"]
        supply_chain.add_block({"from": from_user, "to": to_user, "product": product})
        return redirect(url_for("index"))
    
    chain = supply_chain.chain
    valid = supply_chain.is_chain_valid()
    return render_template("index.html", chain=chain, valid=valid)

if __name__ == "__main__":
    app.run(debug=True)
