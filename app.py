from flask import Flask, request, render_template_string

app = Flask(__name__)

# Updated with official CPP Green (#014221) and Gold (#FFB81D)
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Billy's AI Guide</title>
    <style>
        body { font-family: sans-serif; text-align: center; padding-top: 50px; background-color: #014221; color: white; }
        .container { background: white; color: black; padding: 20px; border-radius: 10px; display: inline-block; box-shadow: 0px 4px 15px rgba(0,0,0,0.3); }
        input { padding: 10px; width: 300px; border: 1px solid #ccc; border-radius: 5px; }
        button { padding: 10px 20px; background: #FFB81D; border: none; border-radius: 5px; cursor: pointer; font-weight: bold; color: #014221; }
        button:hover { background: #e6a619; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🐴 Billy's AI Guide</h1>
        <p>Ask a question about CPP (e.g., "Where is the Bronco Pantry?")</p>
        <form method="POST">
            <input type="text" name="question" placeholder="Type here..." required>
            <button type="submit">Ask AI</button>
        </form>
        {% if response %}
            <div style="margin-top:20px; border-top: 2px solid #FFB81D; padding-top:10px;">
                <strong>Answer:</strong> {{ response }}
            </div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    response = None
    if request.method == 'POST':
        question = request.form.get('question')
        # Placeholder logic
        response = f"I found information regarding '{question}': The Bronco Pantry is located in the BSC, Room 1216!"
    
    return render_template_string(HTML_TEMPLATE, response=response)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
