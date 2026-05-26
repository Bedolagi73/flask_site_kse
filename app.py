from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
@app.route('/ksenia')
def ksenia():
    return render_template('ksenia.html')

@app.route('/anastasia')
def anastasia():
    return render_template('anastasia.html')

@app.route('/together')
def together():
    return render_template('together.html')

if __name__ == '__main__':
    app.run(debug=True)