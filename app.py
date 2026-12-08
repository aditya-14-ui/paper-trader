from flask import Flask, render_template, request
from quotes import get_quote, list_symbols

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/quote", methods=["GET", "POST"])
def quote():
    result, error = None, None
    if request.method == "POST":
        symbol = request.form.get("symbol", "")
        result = get_quote(symbol)
        if result is None:
            error = f"No data for '{symbol}'."
    return render_template("quote.html", result=result, error=error,
                           symbols=list_symbols())

if __name__ == "__main__":
    app.run(debug=True)