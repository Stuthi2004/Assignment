from flask import Flask, render_template, request
from diseases import get_disease_info

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    disease_name = request.form['disease']

    data = get_disease_info(disease_name)

    if data:
        return render_template('result.html', data=data)
    else:
        return render_template('result.html', data={"error": "Disease not found"})

if __name__ == '__main__':
    app.run(debug=True)