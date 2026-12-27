from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<h1>Welcome to My Cloud App</h1>

<form method="POST">
    <input type="text" name="name"
           placeholder="Enter your name" required>
    <button type="submit">Submit</button>
</form>

{% if greeting %}
<h2>{{ greeting }}</h2>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    greeting = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            greeting = f"Hello, {name}!"

    return render_template_string(HTML, greeting=greeting)

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT", 10000)))
