from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    user_question = request.form.get('question').lower() # We make it lowercase to catch "Library" or "library"
    
    # Simple logic to give different answers
    if "library" in user_question:
        answer = "The University Library (Building 15) is right in the center of campus, next to the fountain!"
    elif "pantry" in user_question:
        answer = "The Bronco Pantry is located in the BSC (Building 35), Room 1216."
    elif "parking" in user_question:
        answer = "Parking is available in the structures, but remember you need a permit!"
    else:
        answer = "That's a great question! I'm still learning about CPP, but you can check the official campus map for that."

    return render_template('result.html', question=user_question, response=answer)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)