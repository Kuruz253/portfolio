# Import
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# Uruchamianie strony z treścią
@app.route('/')
def index():
    return render_template('index.html')


# Umiejętności dynamiczne
@app.route('/', methods=['POST'])
def process_form():
    if request.method == 'POST':
        email = request.form.get('email')
        text = request.form.get('text')
        button_python = request.form.get('button_python')
    return render_template('index.html', button_python=button_python, email = email, text = text)


if __name__ == "__main__":
    app.run(debug=True)
