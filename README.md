# UpsideDown Vault

A secure **FinTech mini-application** inspired by *Stranger Things*.  
This app demonstrates secure user registration, login, encrypted data storage, file uploads, and session management, all with a dark, Stranger Things-style UI.

---

## 🔐 Features

### User Authentication
- Register & login with hashed passwords (`bcrypt`)
- Password strength validation (uppercase, lowercase, number, special character, min 8 characters)
- Session management & logout

### Data Security
- Encryption/decryption of user data using `Fernet`
- Input validation for text and numeric fields
- Safe error handling with custom Stranger Things-style messages
- Audit logs of user actions

### File Upload
- Supports `.txt` files only
- Validates uploaded files

### UI Theme
- Dark black background (#0a0a0a) with red neon text (#ff1e1e)
- Fonts: 'Orbitron' or 'Press Start 2P'
- Stranger Things-style flash messages like:
  - "Enter the portal to the Upside Down..."
  - "The Demogorgon detects weak passwords!"
  - "Access denied by Eleven's firewall."

---

## ⚙️ Manual Test Cases

The project has been tested with **20 manual cybersecurity test cases**, covering:
- Registration & login
- Password validation
- Encryption & decryption
- File uploads
- Session management
- Error handling  

*(See `ManualTestCases.docx` for screenshots and detailed results)*

---

## 🖥️ Installation & Setup

1. **Clone the repository**
```bash
git clone https://github.com/uroojtaufiq/UpsideDownVault.git
cd UpsideDownVault
