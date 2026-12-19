from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    form_data = {}
    result = None
    error = None

    if request.method == "POST":
        product_name = request.form.get("product_name", "").strip()
        platform = request.form.get("platform", "Amazon").strip()
        category = request.form.get("category", "").strip()
        features = request.form.get("features", "").strip()
        tone = request.form.get("tone", "Professional").strip()

        form_data = {
            "product_name": product_name,
            "platform": platform,
            "category": category,
            "features": features,
            "tone": tone,
        }

        if not product_name or not features:
            error = "Please enter both a product name and key features."
        else:
            # Stage 3 mock response — we will swap this for the AI API in Stage 4
            result = {
                "title": f"{product_name} | {platform}-Ready Listing ({tone})",
                "bullets": [
                    f"Target Platform: {platform}",
                    f"Category: {category or 'General'}",
                    f"Features Provided: {features}",
                ],
                "description": "Form pipeline working! In Stage 4, the AI API will generate the real listing here.",
            }

    return render_template(
        "index.html",
        form_data=form_data,
        result=result,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True)