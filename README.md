# Login System with Hashing

A secure user authentication system built with Flask that demonstrates best practices for password hashing and user session management.

## Features

✨ **Core Features:**
- User registration with input validation
- Secure login with password verification
- Password hashing using PBKDF2-SHA256
- Session-based authentication
- User profile management
- Automatic last login tracking
- Real-time username and email availability checking
- Responsive design with modern UI

🔒 **Security Features:**
- PBKDF2-SHA256 password hashing algorithm
- Werkzeug security utilities
- CSRF protection
- Secure session management
- Input validation on both client and server
- Database-backed user storage

## Technology Stack

- **Backend:** Flask 2.3.2
- **Database:** SQLAlchemy & SQLite
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Security:** Werkzeug, PBKDF2

## Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Setup Steps

1. **Navigate to the project directory:**
   ```bash
   cd login_system
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application:**
   ```bash
   python app.py
   ```

6. **Access the application:**
   Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Project Structure

```
login_system/
├── app.py                 # Main Flask application
├── models.py             # Database models (User)
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
├── README.md             # This file
├── static/
│   ├── css/
│   │   └── style.css     # Styling
│   └── js/
│       ├── main.js       # General JavaScript
│       └── register.js   # Registration page validation
└── templates/
    ├── base.html         # Base template
    ├── login.html        # Login page
    ├── register.html     # Registration page
    ├── dashboard.html    # User dashboard
    ├── profile.html      # User profile page
    ├── 404.html          # 404 error page
    └── 500.html          # 500 error page
```

## Usage

### Registration
1. Click "Register here" on the login page
2. Enter a username (min 3 characters)
3. Enter your email address
4. Enter a password (min 6 characters)
5. The system will check availability in real-time
6. Click "Create Account"

### Login
1. Enter your username
2. Enter your password
3. Click "Login"
4. You'll be redirected to your dashboard

### Dashboard
After login, you'll see:
- Welcome message
- Account information (username, email, member since)
- Security information about password hashing
- Quick links to profile and features

### Profile
View detailed account information including:
- Username and email
- Account creation date
- Last login timestamp
- Security badge showing password protection method

## Password Hashing Explanation

This system uses **PBKDF2 (Password-Based Key Derivation Function 2)** with SHA-256:

### How it works:
1. **User registers** → Password is sent to server
2. **Server hashes** → Password is encrypted using PBKDF2-SHA256
3. **Hash stored** → Only the hash is saved in database
4. **Original deleted** → The actual password is never stored
5. **Login verification** → Entered password is hashed and compared

### Why PBKDF2?
- Industry-standard algorithm
- Slow by design (prevents brute-force attacks)
- Uses cryptographic salt (unique for each password)
- Implemented in Werkzeug (battle-tested)

## Security Configuration

### For Development:
The default configuration is suitable for development and testing.

### For Production:
Make the following changes in `app.py`:

```python
# Change the secret key
app.config['SECRET_KEY'] = 'your-very-secure-random-string-here'

# Use a production database (PostgreSQL recommended)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:password@localhost/dbname'

# Disable debug mode
app.run(debug=False)
```

Also create a `.env` file:
```
FLASK_ENV=production
SECRET_KEY=your-very-secure-random-string-here
```

## API Endpoints

### Authentication
- `GET /` - Home (redirects to login or dashboard)
- `GET /login` - Login page
- `POST /login` - Process login
- `GET /register` - Registration page
- `POST /register` - Process registration
- `GET /logout` - Logout user

### Protected Routes
- `GET /dashboard` - User dashboard
- `GET /profile` - User profile
- `GET /api/user/info` - Get current user info (JSON)

### Utility Endpoints
- `GET /api/users/check-username/<username>` - Check username availability
- `GET /api/users/check-email/<email>` - Check email availability

## Default Test Account

After first run, you can create test accounts through the registration page.

## Troubleshooting

### Database error
If you get a database error, delete `users.db` and restart the app. A new database will be created.

### Port already in use
If port 5000 is in use, modify `app.py`:
```python
app.run(debug=True, host='localhost', port=5001)  # Use 5001 instead
```

### Virtual environment issues
Deactivate and reactivate:
```bash
deactivate
venv\Scripts\activate  # Windows
```

## Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy ORM Tutorial](https://docs.sqlalchemy.org/)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [Werkzeug Security Documentation](https://werkzeug.palletsprojects.com/security/)

## Next Steps

Consider implementing:
- Email verification for registration
- Password reset functionality
- Two-factor authentication
- User profile picture upload
- Login attempt rate limiting
- Admin panel for user management
- API authentication with JWT tokens
- Database migrations with Alembic

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to fork, modify, and improve this project!

---

**Note:** This system is designed for educational purposes. For production use, conduct security audits and implement additional security measures.
