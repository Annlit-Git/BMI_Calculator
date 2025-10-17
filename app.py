from flask import Flask, render_template, request, flash

app = Flask(__name__)
app.secret_key = "a-secure-random-key"  # required for flash messages


def calculate_bmi(height_cm: float, weight_kg: float) -> tuple[float, str, str]:
    """Return (bmi_value, category, color_hex)."""
    bmi = round(weight_kg / ((height_cm / 100) ** 2), 2)
    if bmi < 18.5:
        return bmi, "Underweight", "#3B82F6"
    elif 18.5 <= bmi < 24.9:
        return bmi, "Normal", "#16A34A"
    elif 25 <= bmi < 29.9:
        return bmi, "Overweight", "#F59E0B"
    else:
        return bmi, "Obese", "#DC2626"


@app.route("/", methods=["GET", "POST"])
def index():
    bmi, category, color = None, None, None

    if request.method == "POST":
        try:
            height = float(request.form.get("height", 0))
            weight = float(request.form.get("weight", 0))

            if height <= 0 or weight <= 0:
                flash("Height and weight must be positive values.", "error")
            else:
                bmi, category, color = calculate_bmi(height, weight)
                flash(f"Your BMI is {bmi} ({category})", "success")

        except ValueError:
            flash("Please enter valid numeric values.", "error")

    return render_template("index.html", bmi=bmi, category=category, color=color)


if __name__ == "__main__":
    app.run(debug=True)
