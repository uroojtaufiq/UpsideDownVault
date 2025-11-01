# UpsideDown FinTech Vault

## Overview
A secure Flask web application with a Stranger Things theme that demonstrates comprehensive security features for FinTech applications. Built on November 1, 2025.

## Purpose
Educational demonstration of security best practices including:
- User authentication with bcrypt password hashing
- Data encryption using Fernet symmetric encryption
- Session management with secure logout
- Input validation and sanitization
- Audit logging of all user actions
- Secure file upload handling

## Project Structure
```
.
├── main.py                 # Flask backend with all security features
├── templates/              # Jinja2 HTML templates
│   ├── base.html          # Base template with Stranger Things theme
│   ├── home.html          # Landing page
│   ├── login.html         # Login form
│   ├── register.html      # Registration form with password requirements
│   └── dashboard.html     # User dashboard for encryption/decryption
├── static/
│   └── style.css          # Dark theme styling (#0a0a0a, #ff1e1e)
├── uploads/               # Directory for user file uploads
├── requirements.txt       # Python dependencies
└── audit.log             # Audit log of user actions (auto-generated)
```

## Recent Changes
- **2025-11-01**: Initial project creation
  - Implemented Flask backend with bcrypt authentication
  - Created Fernet encryption/decryption system
  - Built Stranger Things themed UI with Orbitron font
  - Added comprehensive input validation
  - Implemented audit logging system
  - Added secure file upload (txt only)

## Security Features
1. **Authentication**: bcrypt password hashing with strength validation
2. **Encryption**: Fernet symmetric encryption for data confidentiality
3. **Sessions**: Flask session management with secure secret key
4. **Input Validation**: Regex-based validation for text and numeric inputs
5. **File Upload**: Restricted to .txt files with secure filename handling
6. **Audit Logging**: All user actions logged to audit.log
7. **Error Handling**: Custom error messages with Stranger Things theme

## User Preferences
- Theme: Stranger Things dark aesthetic
- Security: Maximum emphasis on demonstrating security best practices
- UI: Dark background (#0a0a0a) with red neon text (#ff1e1e)
- Font: Orbitron for retro-futuristic look

## How to Run
```bash
python main.py
```
Application runs on http://0.0.0.0:5000

## Password Requirements
The Demogorgon enforces these password rules:
- Minimum 8 characters
- At least 1 uppercase letter
- At least 1 lowercase letter
- At least 1 number
- At least 1 special character (!@#$%^&*)

## Environment Variables
- `SESSION_SECRET`: Flask session secret key (auto-generated if not set)

## Dependencies
- Flask 3.0.0 - Web framework
- bcrypt 4.1.2 - Password hashing
- cryptography 41.0.7 - Fernet encryption
- Werkzeug 3.0.1 - Secure utilities

## Architecture Notes
- Single-file Flask application for simplicity
- In-memory user storage (JSON file) for demonstration
- File-based encryption key storage
- Session-based authentication
- All security features are production-ready patterns
