from flask import Flask, render_template, request, redirect, url_for
import os
import pandas as pd
import numpy as np
from werkzeug.utils import secure_filename

app = Flask(__name__)
upload_folder='uploaded_csvs'
os.makedirs(upload_folder, exist_ok=True)  # create folder if not exists
app.config["upload_folder"] = upload_folder
allowed_extensions={"csv"}
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return "No file part"

    file = request.files["file"]

    if file.filename == "":
        return "No selected file"

    if file and file.filename.endswith(".csv"):
        filepath = os.path.join(app.config["upload_folder"], file.filename)
        file.save(filepath)
        # read csv
        df=pd.read_csv(filepath)
        rows,cols=df.shape
        datatypes=df.dtypes.to_dict()
        nulls=df.isnull().sum().to_dict()
        #first 10 rows
        preview=df.head(10).to_html(classes="table table-striped",index=False)
        mean_vals = df.mean(numeric_only=True).to_dict()
        median_vals = df.median(numeric_only=True).to_dict()
        mode_vals = df.mode(numeric_only=True).iloc[0].to_dict()  # first mode row
        custom_stats = {
            "Mean": mean_vals,
            "Median": median_vals,
            "Mode": mode_vals
            }
        return render_template(
            "summary.html",
            filename=file.filename,
            rows=rows,
            cols=cols,
            datatypes=datatypes,
            nulls=nulls,
            preview=preview,
            custom_stats=custom_stats
        )



    return "Invalid file format. Please upload a CSV file."

if __name__ == "__main__":
    app.run(debug=True)
