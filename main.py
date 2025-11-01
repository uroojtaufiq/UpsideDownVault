import os
import re
import logging
from datetime import datetime
from functools import wraps
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, redirect, url_for, session, flash
import bcrypt
from cryptography.fernet import Fernet
import json

# -------------------- Flask App --------------------
app = Flask(__name__)
# For testing purposes, use a fixed secret key locally
app.secret_key = os.environ.get('SESSION_SECRET', 'my-super-secret-key')

# -------------------- Config --------------------
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt'}
USER_DATA_FILE = 'user_data.json'
LOG_FILE = 'audit.log'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# -------------------- Encryption --------------------
def generate_encryption_key():
    key_file = 'fernet_key.key'
    if not os.path.exists(key_file):
        key = Fernet.generate_key()
        with open(key_file, 'wb') as f:
            f.write(key)
    with open(key_file, 'rb') as f:
        return f.read()

FERNET_KEY = generate_encryption_key()
cipher = Fernet(FERNET_KEY)

# -------------------- User Handling --------------------
def load_users():
    if os.path.exists(USER_DATA_FILE):
        with open(USER_DATA_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USER_DATA_FILE, 'w') as f:
        json.dump(users, f, indent=2)

def log_action(username, action):
    logging.info(f"User: {username} | Action: {action}")

# -------------------- Validation --------------------
def validate_password_strength(password):
    if len(password) < 8:
        return False, "🔥 The Demogorgon detects weak passwords! Minimum 8 characters required."
    if not re.search(r'[A-Z]', password):
        return False, "🔥 The Demogorgon demands uppercase letters in your password!"
    if not re.search(r'[a-z]', password):
        return False, "🔥 The Demogorgon demands lowercase letters in your password!"
    if not re.search(r'[0-9]', password):
        return False, "🔥 The Demogorgon demands numbers in your password!"
    if not re.search(r'[!@#$%^&*(),.?\":{}|<>]', password):
        return False, "🔥 The Demogorgon demands special characters in your password!"
    return True, "Password strength approved by Eleven."

def validate_input(text, input_type='text'):
    if input_type == 'numeric':
        if not text or not text.replace('.', '', 1).replace('-', '', 1).isdigit():
            return False, "⚡ Eleven's firewall blocked invalid numeric input!"
    elif input_type == 'text':
        if not text or len(text.strip()) == 0:
            return False, "⚡ The Mind Flayer detected empty input!"
        if len(text) > 1000:
            return False, "⚡ Input too long! The Upside Down cannot handle it!"
    return True, "Input validated."

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            flash("🚫 Access denied by Eleven's firewall. Please login first.", "error")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# -------------------- Routes --------------------
@app.route('/')
def home():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        try:
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            valid, message = validate_input(username, 'text')
            if not valid:
                flash(message, "error")
                return render_template('register.html')
            
            if len(username) < 3:
                flash("⚡ Username must be at least 3 characters long!", "error")
                return render_template('register.html')
            
            users = load_users()
            
            if username in users:
                flash("🚫 This identity already exists in the Upside Down!", "error")
                return render_template('register.html')
            
            valid, message = validate_password_strength(password)
            if not valid:
                flash(message, "error")
                return render_template('register.html')
            
            hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            users[username] = {
                'password': hashed.decode('utf-8'),
                'created_at': datetime.now().isoformat()
            }
            save_users(users)
            
            log_action(username, "User registered successfully")
            flash("✨ Portal created! You may now enter the Upside Down...", "success")
            return redirect(url_for('login'))
            
        except Exception as e:
            flash("💀 The Mind Flayer intercepted your registration!", "error")
            log_action("unknown", f"Registration error: {str(e)}")
            return render_template('register.html')
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        try:
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            users = load_users()
            
            if username not in users:
                flash("🚫 Access denied by Eleven's firewall. Unknown entity detected.", "error")
                log_action(username, "Failed login attempt - user not found")
                return render_template('login.html')
            
            stored_hash = users[username]['password'].encode('utf-8')
            
            if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
                session['username'] = username
                log_action(username, "Successful login")
                flash(f"🌀 Welcome back to the Upside Down, {username}!", "success")
                return redirect(url_for('dashboard'))
            else:
                flash("🚫 Access denied by Eleven's firewall. Incorrect password.", "error")
                log_action(username, "Failed login attempt - wrong password")
                return render_template('login.html')
                
        except Exception as e:
            flash("💀 The Mind Flayer disrupted your connection!", "error")
            log_action("unknown", f"Login error: {str(e)}")
            return render_template('login.html')
    
    return render_template('login.html')

@app.route('/dashboard', methods=['GET', 'POST'])
@login_required
def dashboard():
    encrypted_data = None
    decrypted_data = None
    
    if request.method == 'POST':
        try:
            action = request.form.get('action')
            
            if action == 'encrypt':
                data = request.form.get('data', '')
                valid, message = validate_input(data, 'text')
                if not valid:
                    flash(message, "error")
                else:
                    encrypted_bytes = cipher.encrypt(data.encode('utf-8'))
                    encrypted_data = encrypted_bytes.decode('utf-8')
                    flash("🔐 Data encrypted and secured in the Upside Down!", "success")
                    log_action(session['username'], "Encrypted data")
            
            elif action == 'decrypt':
                encrypted_input = request.form.get('encrypted_data', '')
                valid, message = validate_input(encrypted_input, 'text')
                if not valid:
                    flash(message, "error")
                else:
                    try:
                        decrypted_bytes = cipher.decrypt(encrypted_input.encode('utf-8'))
                        decrypted_data = decrypted_bytes.decode('utf-8')
                        flash("🔓 Data retrieved from the Upside Down!", "success")
                        log_action(session['username'], "Decrypted data")
                    except Exception:
                        flash("💀 The Mind Flayer corrupted this data! Invalid encryption.", "error")
            
            elif action == 'upload':
                if 'file' not in request.files:
                    flash("⚡ No file detected in the portal!", "error")
                else:
                    file = request.files['file']
                    if not file.filename or file.filename == '':
                        flash("⚡ No file selected for upload!", "error")
                    elif file and allowed_file(file.filename):
                        filename = secure_filename(file.filename)
                        filepath = os.path.join(UPLOAD_FOLDER, filename)
                        file.save(filepath)
                        flash(f"📄 File '{filename}' uploaded to the Upside Down!", "success")
                        log_action(session['username'], f"Uploaded file: {filename}")
                    else:
                        flash("🚫 Only .txt files can pass through the portal!", "error")
                        
        except Exception as e:
            flash("💀 The Mind Flayer disrupted your operation!", "error")
            log_action(session['username'], f"Dashboard error: {str(e)}")
    
    return render_template('dashboard.html', 
                         username=session['username'],
                         encrypted_data=encrypted_data,
                         decrypted_data=decrypted_data)

@app.route('/logout')
@login_required
def logout():
    username = session.get('username')
    log_action(username, "User logged out")
    session.pop('username', None)
    flash("👋 You have exited the Upside Down. Stay safe...", "success")
    return redirect(url_for('home'))

# -------------------- Error Handlers --------------------
@app.errorhandler(404)
def not_found(e):
    return render_template('home.html'), 404

@app.errorhandler(500)
def internal_error(e):
    log_action("system", f"Internal error: {str(e)}")
    flash("💀 The Mind Flayer has corrupted the system!", "error")
    return redirect(url_for('home'))

# --------------------

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
