# 🔐 Flask Image Locker
### Secure Password-Based Image Encryption Web Application

---

## 📌 Overview

The **Flask Image Locker** is a web-based application developed using Flask that allows users to securely encrypt and decrypt images using password-based cryptography. It ensures that sensitive images remain protected and accessible only to authorized users.

It utilizes **Fernet symmetric encryption** along with password-derived keys and salt to provide strong security.

---

## 🎯 Objectives

- Develop a secure image storage system  
- Implement password-based encryption  
- Ensure confidentiality of image data  
- Integrate cryptography with web development  

---

## 🚀 Features

- 🔒 Image encryption using password  
- 🔑 Key generation using password + salt  
- 🔓 Secure image decryption  
- 🖼️ Upload and process images easily  
- 🌐 User-friendly web interface  
- 🛡️ Strong encryption using Fernet  

---

## ⚙️ Technology Stack

| Component | Technology |
|----------|-----------|
| Backend | Python (Flask) |
| Encryption | Cryptography (Fernet) |
| Frontend | HTML, CSS |
| Environment | Localhost |

---

## 🧠 How It Works

1. Upload an image  
2. Enter a password  
3. Key is generated using password + salt  
4. Image is encrypted using Fernet  
5. Use same password to decrypt  

---

## 📂 Project Structure

```
image-locker/
│
├── app.py
├── templates/
├── static/
├── uploads/
├── encrypted/
├── decrypted/
└── screenshots/
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/image-locker.git
cd image-locker
pip install flask cryptography
python app.py
```

---

## ▶️ Usage

- Open: http://127.0.0.1:5000/
- Upload image
- Enter password to encrypt
- Use same password to decrypt

---

## 📸 Screenshots

### 🏠 Home Page
![Home](screenshots/1.png)

### 🔐 Encryption
![Encrypt](screenshots/2.png)

### 🔓 Decryption
![Decrypt](screenshots/3.png)

### 🖼️ Result
![Result](screenshots/4.png)

---

## 🔐 Security

- Fernet symmetric encryption  
- Password-based key derivation  
- No decryption without correct password  

---

## ⚠️ Limitations

- No authentication system  
- Localhost only  
- No password recovery  

---

## 💡 Future Scope

- User login system  
- Cloud storage  
- Multi-file upload  
- Better UI  

---

## ✅ Conclusion

This project demonstrates secure image handling using cryptography in a web application, combining Flask and encryption effectively.

---

## 📜 License

MIT License