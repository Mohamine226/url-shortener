## 📄README.md 

```markdown
# URL Shortener 🔗

A simple **URL Shortener** built with **Flask** and **SQLite**.

## 🚀 Features
- Shorten long URLs into unique short codes.
- Automatic redirection to the original URL.
- User-friendly HTML interface with form and result page.
- SQLite database to store and manage links.

## 🛠️ Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Mohamine226/url-shortener.git
   cd url-shortener
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\Activate.ps1  # Windows PowerShell
   ```

3. Install dependencies:
   ```bash
   pip install flask
   ```

4. Run the server:
   ```bash
   python app.py
   ```

## 📂 Project Structure
```
url-shortener/
│── app.py
│── database.db
│── templates/
│    ├── index.html
│    └── result.html
```

## 🎯 Usage
- Open `http://127.0.0.1:5000` in your browser.
- Enter a long URL in the form.
- Get a shortened link like: `http://127.0.0.1:5000/r/abc123`.
- Click the link → instant redirection to the original URL.

## 📌 Author
Developed by **Mohamine GNAMBRE**
```
