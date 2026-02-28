from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        business = request.form["business"]
        audience = request.form["audience"]
        tone = request.form["tone"]

        result = f"""
        Brand Name: {tone} {business} Co.
        Slogan: Serving the best for {audience}
        Colors: Blue and White
        Logo Idea: Modern minimalist logo design
        """

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)