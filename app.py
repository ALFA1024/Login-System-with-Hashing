from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from models import db, User
from functools import wraps
from datetime import datetime
import os

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

def login_required(f):
    """Decorator to require login for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def home():
    """Home page - redirects to dashboard if logged in"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration route"""
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '')
        confirm_password = data.get('confirm_password', '')
        
        # Validation
        errors = []
        
        if not username or len(username) < 3:
            errors.append('Username must be at least 3 characters long')
        
        if not email or '@' not in email:
            errors.append('Valid email is required')
        
        if not password or len(password) < 6:
            errors.append('Password must be at least 6 characters long')
        
        if password != confirm_password:
            errors.append('Passwords do not match')
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            errors.append('Username already exists')
        
        if User.query.filter_by(email=email).first():
            errors.append('Email already registered')
        
        if errors:
            if request.is_json:
                return jsonify({'success': False, 'errors': errors}), 400
            return render_template('register.html', errors=errors, username=username, email=email)
        
        try:
            # Create new user
            user = User(username=username, email=email)
            user.set_password(password)
            
            db.session.add(user)
            db.session.commit()
            
            if request.is_json:
                return jsonify({'success': True, 'message': 'Registration successful. Please log in.'}), 201
            
            return redirect(url_for('login', message='Registration successful! Please log in.'))
        
        except Exception as e:
            db.session.rollback()
            error_msg = f'Registration failed: {str(e)}'
            if request.is_json:
                return jsonify({'success': False, 'errors': [error_msg]}), 500
            return render_template('register.html', errors=[error_msg], username=username, email=email)
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login route"""
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            error_msg = 'Username and password are required'
            if request.is_json:
                return jsonify({'success': False, 'error': error_msg}), 400
            return render_template('login.html', error=error_msg, username=username)
        
        # Find user by username
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            # Update last login time
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            # Create session
            session['user_id'] = user.id
            session['username'] = user.username
            
            if request.is_json:
                return jsonify({'success': True, 'message': 'Login successful!'}), 200
            
            return redirect(url_for('dashboard'))
        
        error_msg = 'Invalid username or password'
        if request.is_json:
            return jsonify({'success': False, 'error': error_msg}), 401
        
        return render_template('login.html', error=error_msg, username=username)
    
    message = request.args.get('message')
    return render_template('login.html', message=message)

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard - only accessible when logged in"""
    user = User.query.get(session['user_id'])
    return render_template('dashboard.html', user=user)

@app.route('/profile')
@login_required
def profile():
    """User profile page"""
    user = User.query.get(session['user_id'])
    return render_template('profile.html', user=user)

@app.route('/logout')
def logout():
    """Logout route - clears session"""
    session.clear()
    return redirect(url_for('login', message='You have been logged out.'))

@app.route('/api/user/info')
@login_required
def get_user_info():
    """API endpoint to get current user info"""
    user = User.query.get(session['user_id'])
    return jsonify({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'created_at': user.created_at.isoformat(),
        'last_login': user.last_login.isoformat() if user.last_login else None
    })

@app.route('/api/users/check-username/<username>')
def check_username(username):
    """API endpoint to check if username is available"""
    exists = User.query.filter_by(username=username).first() is not None
    return jsonify({'available': not exists})

@app.route('/api/users/check-email/<email>')
def check_email(email):
    """API endpoint to check if email is available"""
    exists = User.query.filter_by(email=email).first() is not None
    return jsonify({'available': not exists})

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    return render_template('500.html'), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='localhost', port=5000)
