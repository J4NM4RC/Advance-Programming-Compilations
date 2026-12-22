# Shop Management Dashboard

A Python-based desktop application for managing a small shop's menu, users, and customer orders. The application provides a graphical interface where staff can process orders and administrators can manage products, prices, and user accounts.

## Features

### Product Menu
- Display products organized by category: Burgers, Fries, Drinks, and Pizza.
- Search products by name or category.
- Display product images and prices.
- Add custom products with optional images.

### User Authentication
- Login system with separate Admin and Staff roles.
- Password visibility toggle.
- Password recovery using the registered username and email.
- Login protection after three unsuccessful attempts.
- Logout functionality.

### Order Management
- Add products to an order.
- Remove items from an order using the Void option.
- Automatically calculate subtotal, delivery fee, and total amount.
- Generate a receipt after checkout.
- Save and print receipts.
- Start a new order after checkout.

### Admin Management
- Edit existing product prices.
- Add new products to the menu.
- Create and update user accounts.
- Assign Admin or Staff roles.
- Save menu and account information locally.

## Technologies Used

- **Python** – Main programming language.
- **Tkinter** – Desktop graphical user interface.
- **CustomTkinter** – Scrollable product display.
- **Pillow (PIL)** – Image loading, resizing, and processing.
- **JSON** – Local storage for product and user information.
- **Hashlib** – Password hashing.

## Project Structure

```text
Dashboard/
├── assets/
│   ├── navigations/
│   └── products/
├── receipts/             # Created when receipts are saved
├── shop_data.json        # Created when data is first saved
├── shopdashboard.py      # Main application
└── requirements.txt
```

Keep the asset folders in their original locations because the application loads images using relative paths based on the Python file's directory.

## Installation and Setup

### 1. Install Python

Make sure Python is installed on your computer.

### 2. Install Dependencies

Open a terminal inside the `Dashboard` directory and run:

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python shopdashboard.py
```

## Default Login Accounts

The application creates the following initial accounts when no existing `shop_data.json` file is present:

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `1234` |
| Staff | `staff` | `5678` |

**Note:** These are demonstration credentials. User information and password hashes are stored locally in `shop_data.json`. Password recovery uses the registered email address.

## Data and Receipt Storage

- `shop_data.json` stores menu items and user account information.
- `receipts/` stores text copies of generated receipts.
- Custom product images are copied into `assets/products/`.

These files and folders are created or updated as the application is used.

## Notes

- Printing receipts depends on the computer's available printing setup.
- The application uses local JSON storage and does not require an online database.
- The default menu and accounts are initialized when the data file does not yet exist.