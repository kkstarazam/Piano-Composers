from flask import Flask, render_template_string, request
import asyncio
from backend import generate_for_composer

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Piano Pieces Itinerary Generator</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f4f4f4;
        }
        h1 {
            color: #333;
            text-align: center;
        }
        form {
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
        }
        select {
            width: 100%;
            padding: 8px;
            margin-bottom: 15px;
            border: 1px solid #ccc;
            border-radius: 4px;
        }
        input[type="submit"] {
            background-color: #4CAF50;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            width: 100%;
        }
        input[type="submit"]:hover {
            background-color: #45a049;
        }
        .result {
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        h2 {
            color: #333;
        }
        ul {
            list-style-type: none;
            padding: 0;
        }
        li {
            background: #f9f9f9;
            margin: 5px 0;
            padding: 10px;
            border-left: 4px solid #4CAF50;
        }
        .error {
            color: red;
            background: #ffe6e6;
            padding: 10px;
            border-radius: 4px;
            border: 1px solid #ffcccc;
        }
    </style>
</head>
<body>
    <h1>Piano Pieces Itinerary Generator</h1>
    <form method="post">
        <label for="composer">Select a composer:</label>
        <select name="composer" id="composer">
            <option value="Beethoven">Beethoven</option>
            <option value="Mozart">Mozart</option>
            <option value="Bach">Bach</option>
        </select>
        <label for="tone">Tone:</label>
        <select name="tone" id="tone">
            <option value="academic">Academic</option>
            <option value="enthusiast">Enthusiast</option>
        </select>
        <input type="submit" value="Generate List">
    </form>
    {% if result %}
    <div class="result">
        <h2>{{ result.composer_name }}</h2>
        <p>{{ result.historical_context }}</p>
        <ul>
        {% for piece in result.piano_pieces %}
            <li>{{ piece.title }} ({{ piece.year }})</li>
        {% endfor %}
        </ul>
    </div>
    {% endif %}
    {% if error %}
    <div class="error">{{ error }}</div>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    if request.method == 'POST':
        composer = request.form.get('composer')
        tone = request.form.get('tone')
        try:
            result = asyncio.run(generate_for_composer(composer, tone))
        except Exception as e:
            error = str(e)
    return render_template_string(HTML_TEMPLATE, result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)