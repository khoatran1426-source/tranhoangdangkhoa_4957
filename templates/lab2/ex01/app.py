from flask import Flask, render_template, request
from cipher.caesar.caesar import encrypt, decrypt

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    text = ""
    key = 0
    mode = "encrypt"
    result = ""
    
    if request.method == 'POST':
        text = request.form.get('text', '')
        try:
            key = int(request.form.get('key', 0))
        except ValueError:
            key = 0
        mode = request.form.get('mode', 'encrypt')
        
        if mode == 'encrypt':
            result = encrypt(text, key)
        else:
            result = decrypt(text, key)
            
    return render_template('index.html', text=text, key=key, mode=mode, result=result)

if __name__ == '__main__':
    app.run(debug=True)