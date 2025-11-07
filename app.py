from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')
def index():
    df = pd.read_csv("neo_data.csv")
    avg_score = round(
        (1e6 / df["miss_distance"] + df["velocity"] / 10000 - df["magnitude"]).mean(), 2
    )
    return render_template("index.html", score=avg_score)

if __name__ == "__main__":
    app.run(debug=True)
