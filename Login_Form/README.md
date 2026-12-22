# Login and Registration System

A Python-based desktop Login and Registration System developed using Tkinter. The application allows users to create accounts, log in using their registered credentials, and recover their passwords through their registered email addresses.

## Features

### Login System
- User login using a registered username and password.
- Input validation for empty username and password fields.
- Display remaining login attempts after an unsuccessful login.
- Disable login controls after three consecutive failed attempts.
- Show or hide password input.
- Display a welcome screen after successful authentication.

### User Registration
- Create a new account with a username, password, and email address.
- Confirm password before registration.
- Validate email address format.
- Require passwords to contain at least six characters.
- Prevent duplicate usernames and email addresses.

### Password Recovery
- Reset an account password using its registered email address.
- Validate email format and password length.
- Generate a new password hash when the password is reset.

### Password Security
- Uses PBKDF2-HMAC with SHA-256 for password hashing.
- Generates a unique random salt for each password.
- Uses secure password comparison with `secrets.compare_digest`.
- Supports migration of older accounts containing plain-text passwords during successful login.

### Data Storage
- Stores registered user information in a local JSON file.
- Automatically loads existing accounts when the application starts.
- Saves new accounts and password changes to the JSON file.

## Technologies Used

- **Python** – Main programming language.
- **Tkinter** – Desktop graphical user interface.
- **JSON** – Local storage for registered user information.
- **Hashlib** – Password hashing using PBKDF2-HMAC.
- **Secrets** – Secure salt generation and password comparison.
- **Regular Expressions (re)** – Email format validation.

## Project Structure

```text
Login_Form/
├── loginform.py      # Main application
└── users.json        # Created when user information is saved
```

## Installation and Setup

### 1. Install Python

Make sure Python is installed on your computer.

### 2. Run the Application

Open a terminal inside the `Login_Form` directory and execute:

```bash
python loginform.py
```

No additional third-party packages are required because the application uses Python's built-in libraries.

## How to Use

1. Open the application.
2. Create an account by selecting **Sign up**.
3. Enter a username, password, password confirmation, and email address.
4. Return to the login window and enter the registered credentials.
5. After successful login, the application displays a welcome screen.
6. If you forget your password, select **Forgot Password?** and enter your registered email address to set a new password.

## Notes

- User accounts are stored locally in `users.json`.
- The application does not require an online database or internet connection.
- Login access is disabled after three consecutive unsuccessful attempts for the current application session.
- Password recovery currently verifies only the registered email address. It does not send an email verification code or reset link.
- The welcome screen is a demonstration screen displayed after successful authentication.