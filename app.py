from flask import Flask, render_template, request, send_file, flash, redirect, url_for
import base64
import os
import threading
import webbrowser
import time
import pickle
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
import sys
app = Flask(__name__)
app.secret_key = "supersecretkey"  # required for flashing messages
if getattr(sys, 'frozen', False):
    # Running as a bundled executable
    BASE_DIR = os.path.dirname(sys.executable)
else:
    # Running as a .py script
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#BASE_DIR = os.path.dirname(os.path.abspath(__file__))
def get_key_frmpw(pw):
    salt=b"<C\xc3\xa5\xd8\xd8.\x13\xf7\xb8`_\xd7\xfa?\xba"
    kdf = PBKDF2HMAC(
    algorithm=hashes.SHA256(),  # Strong hash, unlike MD5
    length=32,
    salt=salt,
    iterations=100_000,
    backend=default_backend()
    )
    key = base64.urlsafe_b64encode(kdf.derive(pw))
    return key

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encrypt', methods=['GET', 'POST'])
def encrypt():
    if request.method == 'POST':
        file = request.files['image']
        pw=(request.form["password"]).encode()
        img_name=request.form["imgname"]
        if file and pw:
            try:
                data = base64.b64encode(file.read())
                output_path = os.path.join(BASE_DIR, f'{img_name}.imgenc')
                key=get_key_frmpw(pw)
                fernet=Fernet(key)
                datan=pickle.dumps(data)
                encrypted = fernet.encrypt(datan)
                with open(output_path, 'wb') as f:
                    f.write(encrypted)
                flash(f'✅ File saved successfully as {img_name}.imgenc')
            except Exception as e:
                flash(f'❌ Error saving file: {e}')
            return redirect(url_for('encrypt'))
    return render_template('encrypt.html')

@app.route('/decrypt', methods=['GET', 'POST'])
def decrypt():
    if request.method == 'POST':
        format_ = request.form['format']
        txt_file = request.files['txtfile']
        opfname = request.form['opname']
        oppw = request.form["password"].encode()
        if txt_file:
            try:
                key=get_key_frmpw(oppw)
                fernet=Fernet(key)
                enc_data = txt_file.read()
                dec=fernet.decrypt(enc_data)
                b64_data = pickle.loads(dec)
                image_data = base64.b64decode(b64_data)
                output_filename = f'{opfname}.{format_}'
                output_path = os.path.join(BASE_DIR, output_filename)
                with open(output_path, 'wb') as f:
                    f.write(image_data)
                flash(f'✅ Image decoded and saved as {output_filename}')
                return render_template('decrypt.html')
            except Exception as e:
                if len(str(e))>0:
                    flash(f'❌ Error decoding file: {e}') 
                else:
                    flash('❌ Error decoding file: wrong password')   
            return redirect(url_for('decrypt'))
    return render_template('decrypt.html')


"""
@app.route('/decryptne', methods=['GET', 'POST'])
def decryptne():
    if request.method == 'POST':
        format_ = request.form['format']
        txt_file = request.files['txtfile']
        if txt_file:
            try:
                b64_data = txt_file.read().decode('utf-8')
                image_data = base64.b64decode(b64_data)
                output_filename = f'decrypted_image.{format_}'
                output_path = os.path.join(BASE_DIR, output_filename)
                with open(output_path, 'wb') as f:
                    f.write(image_data)
                flash(f'✅ Image decoded and saved as {output_filename}')
                return render_template('decrypt.html')
            except Exception as e:
                flash(f'❌ Error decoding file: {e}')
            return redirect(url_for('decryptne'))
    return render_template('decrypt.html')
"""
@app.route("/shutdown", methods=['post'])
def shutdown():
    def stop():
        time.sleep(1)
        os._exit(0)  # Force kill the whole Python process after delay

    threading.Thread(target=stop).start()
    return render_template("index.html", message="✅ Server is shutting down...")


def open_browser():
    time.sleep(1)
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == '__main__':
    threading.Thread(target=open_browser).start()
    app.run(debug=False)
