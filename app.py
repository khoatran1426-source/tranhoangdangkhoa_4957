from flask import Flask, render_template, request
from caesar import caesar_cipher

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = ""
    original_text = ""
    shift = 3
    mode = "encrypt"
    
    if request.method == 'POST':
        original_text = request.form.get('text', '')
        shift = int(request.form.get('shift', 3))
        mode = request.form.get('mode', 'encrypt')
        
        result = caesar_cipher(original_text, shift, mode)
        
    return render_template('index.html', 
                           result=result, 
                           original_text=original_text, 
                           shift=shift, 
                           mode=mode)

if __name__ == '__main__':
    app.run(debug=True)