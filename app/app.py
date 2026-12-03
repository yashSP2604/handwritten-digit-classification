import os
import joblib
import numpy as np
from PIL import Image
from flask import Flask, render_template, request

app = Flask(__name__)

model_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "random_forest_model.pkl"
)

model = joblib.load(model_path)

@app.route("/", methods=["GET", "POST"])

def home():
    if request.method == "POST":
        uploaded_file = request.files["image"]
        if uploaded_file.filename == "":
            return "No file selected!"

        allowed_extensions = {"png", "jpg", "jpeg"}

        file_extension = uploaded_file.filename.rsplit(".", 1)[-1].lower()

        if file_extension not in allowed_extensions:
            return "Invalid file type! Please upload PNG or JPG."

        image = Image.open(uploaded_file)
        image = image.convert("L")
        image = image.resize((28, 28))

        image_array = np.array(image)
        image_array = image_array / 255.0
        image_array = 1.0 - image_array
        image_array = image_array.reshape(1, 784)

        prediction = model.predict(image_array)

        return f"Predicted digit: {prediction[0]}"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)