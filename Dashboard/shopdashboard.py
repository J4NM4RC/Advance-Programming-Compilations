import base64, hashlib, io, json, os, shutil, subprocess, sys, time
from pathlib import Path
import tkinter as tk
from tkinter import (
    BooleanVar,
    Button,
    Checkbutton,
    Entry,
    Frame,
    Label,
    PhotoImage,
    Text,
    filedialog,
    messagebox,
    ttk,
)
from PIL import Image
import customtkinter

# Folders and files used by the app
BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
NAVIGATION_DIR = ASSETS_DIR / "navigations"
PRODUCTS_DIR = ASSETS_DIR / "products"
DATA_FILE = BASE_DIR / "shop_data.json"
RECEIPTS_DIR = BASE_DIR / "receipts"
ORANGE = '#DB7921'
DELIVERY_FEE = 50

# Stops CustomTkinter and plain Tk widgets drifting apart on scaled Windows displays.
customtkinter.deactivate_automatic_dpi_awareness()  # keeps widgets aligned on scaled screens


# Function to hide a password before saving it
def hash_password(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


# Function to create the starting menu and accounts
def default_data():
    groups = {
        'burgers': [
            ('Classic Burger', 120, 'classic.png'),
            ('Veggie Burger', 130, 'veggie.png'),
            ('Cheesy Burger', 140, 'cheese.png'),
            ('Cheesy Bacon Burger', 150, 'cheesy bacon.png'),
            ('Ultimate Burger', 160, 'ultimate.png'),
        ],
        'fries': [
            ('Small Fries', 47, 'small.png'),
            ('Medium Fries', 65, 'medium.png'),
            ('Large Fries', 80, 'large.png'),
        ],
        'drinks': [
            ('Coffee', 50, 'coffee.png'),
            ('Hot Choco', 60, 'hot choco.png'),
            ('Iced Tea', 40, 'iced tea.png'),
            ('Juice', 45, 'juice.png'),
            ('Soft Drinks', 35, 'soft drinks.png'),
            ('Milk Shake', 70, 'milk shake.png'),
        ],
        'pizza': [
            ('Ham and Cheese Pizza', 200, '_Ham and Cheese.png'),
            ('Pepperoni Pizza', 220, 'pepperoni.png'),
            ('Hawaiian Pizza', 190, 'hawaiian_pizza.png'),
            ('Cheese Pizza', 190, 'cheese pizza.png'),
            ('Veggie Pizza', 230, 'Veggie pizza.png'),
        ],
    }
    menu = {
        name: {'category': c, 'price': p, 'image': i}
        for c, rows in groups.items()
        for name, p, i in rows
    }
    users = {
        u: {'password': hash_password(pw), 'role': u, 'email': f'{u}@rtu.com'}
        for u, pw in (('admin', '1234'), ('staff', '5678'))
    }
    return {'menu': menu, 'users': users}


data = (
    json.loads(DATA_FILE.read_text(encoding='utf-8'))
    if DATA_FILE.exists()
    else default_data()
)
menu, users = data['menu'], data['users']


# Function to save the menu and users to shop_data.json
def save_data():
    temp = DATA_FILE.with_suffix('.tmp')
    temp.write_text(json.dumps(data, indent=2), encoding='utf-8')
    temp.replace(DATA_FILE)  # swap in the new file only after it is written


# Main Display
dash_board = tk.Tk()
dash_board.title('Shop Dash Board')
dash_board.geometry('1200x600')
dash_board.configure(bg='white')
dash_board.resizable(False, False)


# Function to load and resize images
def load_image(path, size, keep_ratio=False):
    try:
        image = Image.open(path).convert("RGBA")
        if keep_ratio:
            image.thumbnail(size, Image.Resampling.LANCZOS)
        else:
            image = image.resize(size, Image.Resampling.LANCZOS)
        buffer = io.BytesIO()
        image.save(buffer, format='PNG')
        return PhotoImage(data=base64.b64encode(buffer.getvalue()).decode('ascii'))
    except Exception as e:
        print(f'Error loading image {path}: {e}')
        return None


# Set the icon for the window
icon = load_image(ASSETS_DIR / 'icon.png', (64, 64))
if icon:
    dash_board.iconphoto(True, icon)

# Background
background_image_tk = load_image(ASSETS_DIR / 'Background.png', (1200, 600))

if background_image_tk:
    background_label = Label(dash_board, image=background_image_tk)
    background_label.place(relx=0.5, rely=0.5, anchor='center')

# Logo
logo_image_tk = load_image(ASSETS_DIR / 'logo.png', (60, 60))
if logo_image_tk:
    logo_label = Label(dash_board, image=logo_image_tk, bg='white')
    logo_label.place(x=100, y=50)

# Search Icon
search_image_tk = load_image(NAVIGATION_DIR / 'search.png', (40, 40))
if search_image_tk:
    search_image = Label(dash_board, image=search_image_tk, bg='white')
    search_image.place(x=170, y=55)

# Placeholder Text
place_holder_text = 'Search here'


def on_click(event):
    if search.get() == place_holder_text:
        search.delete(0, tk.END)
        search.config(fg='black')


def off_click(event):
    if search.get() == '':
        search.insert(0, place_holder_text)
        search.config(fg='gray')


# Search Entry Widget
search = Entry(
    dash_board, bd=0, width=65, highlightthickness=0, fg='gray', font=('Arial', 12)
)
search.insert(0, place_holder_text)
search.place(x=210, y=67)

# Bind the events for click, focus out and Enter
search.bind('<FocusIn>', on_click)
search.bind('<FocusOut>', off_click)


# Function to show the product buttons, 3 per row
def show_products(names, empty_text='No items found.'):
    if admin_panel:
        admin_panel.place_forget()
    product_frame.place(x=180, y=120)
    for widget in product_frame.winfo_children():
        widget.destroy()
    product_frame._parent_canvas.yview_moveto(0)
    if not names:
        Label(product_frame, text=empty_text, fg='gray', font=('Arial', 12)).grid(
            padx=20, pady=20
        )
    for index, name in enumerate(names):
        product_button(name, index // 3, index % 3)


# Function to create one product button with an image and price
def product_button(name, row, column):
    item = menu[name]
    path = PRODUCTS_DIR / item['image'] if item['image'] else None
    photo = None
    if path and path.exists():
        if item['image'].startswith('custom_'):
            photo = load_image(path, (150, 150), keep_ratio=True)
        else:
            photo = PhotoImage(file=str(path)).subsample(3, 3)
    button = Button(
        product_frame,
        text=f"₱{item['price']:g}: {name}",
        fg='gray',
        font=('Arial', 8),
        compound='top',
        bg='white',
        activebackground='white',
        relief='flat',
        command=lambda: choose_product(name),
    )
    if photo:
        button.config(image=photo)
        button.image = photo
    else:
        button.config(width=22, height=6)
    button.grid(row=row, column=column, padx=10, pady=10)
    product_buttons[name] = button


# Function to display the Home menu or one category
def show_category(category=None):
    highlight(category or 'home')
    show_products([n for n, item in menu.items() if category in (None, item['category'])])


# Function to check if an admin is logged in
def is_admin():
    return current_user is not None and users[current_user]['role'] == 'admin'


# Function to edit (admin) or order (staff) the clicked product
def choose_product(name):
    if is_admin():
        edit_item(name)
    else:
        add_to_order(name)


# Function to search by item name or category
def search_items(event=None):
    query = search.get().strip().lower()
    if query in ('', place_holder_text.lower()):
        if is_admin():
            show_products(list(menu))
        else:
            show_category()
        return
    word = query.rstrip('s')  # "burgers" also matches "burger"
    highlight('edit' if is_admin() else None)
    show_products(
        [n for n, item in menu.items() if word in n.lower() or word in item['category']],
        f"No items found for '{query}'.",
    )


search.bind('<Return>', search_items)
if search_image_tk:
    search_image.config(cursor='hand2')
    search_image.bind('<Button-1>', search_items)

# Variables to track the logged in user and the order
current_user = None
order = {}
product_buttons = {}
right_widgets = []
order_list = totals_label = admin_panel = None
failed_logins = 0  # wrong password attempts
locked_until = 0.0  # time when login unlocks


# Function to put a widget on the right panel and remember it
def place_right(widget, x, y):
    widget.place(x=x, y=y)
    right_widgets.append(widget)
    return widget


# Function to clear the right panel
def clear_right():
    global order_list, totals_label
    for widget in right_widgets:
        widget.destroy()
    right_widgets.clear()
    order_list = totals_label = None


# Function to create the orange buttons
def orange_button(parent, text, command, width=20):
    return Button(
        parent,
        text=text,
        command=command,
        width=width,
        bg=ORANGE,
        fg='white',
        font=('Arial', 12, 'bold'),
        border=0,
        pady=6,
    )


# Function to show the title of the right panel
def heading(text):
    place_right(
        ttk.Label(
            dash_board,
            text=text,
            foreground='white',
            background=ORANGE,
            font=('Helvetica', 18, 'bold'),
        ),
        820,
        80,
    )


# Function to show the ads when no one is taking orders
def show_ads():
    clear_right()
    photo = load_image(ASSETS_DIR / 'ads.png', (270, 390))
    if photo:
        label = Label(dash_board, image=photo, bg='white')
        label.image = photo
        place_right(label, 820, 120)


# Function to calculate the sub total, delivery fee and total
def order_totals():
    subtotal = sum(d['price'] * d['quantity'] for d in order.values())
    fee = DELIVERY_FEE if subtotal else 0
    return subtotal, fee, subtotal + fee


# Function to display the order panel
def show_order():
    global order_list, totals_label
    clear_right()
    heading('Orders:')
    order_list = place_right(
        customtkinter.CTkScrollableFrame(dash_board, width=250, height=200), 820, 120
    )
    totals_label = place_right(
        Label(
            dash_board,
            fg='gray',
            bg='white',
            font=('Arial', 12),
            justify='left',
            width=28,
            anchor='w',
        ),
        830,
        355,
    )
    place_right(orange_button(dash_board, 'Place Order', checkout, 25), 840, 460)
    refresh_order()


# Function to refresh the list of chosen items and the totals
def refresh_order():
    for widget in order_list.winfo_children():
        widget.destroy()
    for row, (name, item) in enumerate(order.items()):
        box = Frame(order_list, bg='white', bd=2, relief='groove')
        box.grid(row=row, column=0, sticky='ew', padx=3, pady=3)
        Label(
            box,
            text=f"{name} x{item['quantity']} - ₱{item['price'] * item['quantity']:.2f}",
            font=('Arial', 8),
            bg='white',
            width=30,
            anchor='w',
            wraplength=180,
        ).grid(row=0, column=0, padx=4, pady=4)
        Button(
            box,
            text='Void',
            font=('Arial', 8),
            fg='red',
            bg='white',
            relief='flat',
            command=lambda n=name: void_item(n),
        ).grid(row=0, column=1)
    subtotal, fee, total = order_totals()
    totals_label.config(
        text=f'Sub Total: ₱{subtotal:.2f}\nDelivery Charges: ₱{fee:.2f}\nTotal: ₱{total:.2f}'
    )


# Function to add items to the order (staff only)
def add_to_order(name):
    if current_user is None:
        messagebox.showwarning(
            'Login Required', 'Please log in as staff before adding items.'
        )
        login_display()
        return
    if users[current_user]['role'] != 'staff':
        messagebox.showinfo('Staff Only', 'Only staff accounts can take orders.')
        return
    if order_list is None:
        messagebox.showinfo('Receipt Open', 'Click "New Order" to start another order.')
        return
    line = order.setdefault(name, {'price': menu[name]['price'], 'quantity': 0})
    line['quantity'] += 1
    refresh_order()


# Function to remove one instance of an item from the order
def void_item(name):
    order[name]['quantity'] -= 1
    if order[name]['quantity'] <= 0:
        del order[name]
    refresh_order()


# Function to place the order and show the receipt
def checkout():
    if not order:
        messagebox.showwarning('Empty Order', 'Add at least one item first.')
        return
    subtotal, fee, total = order_totals()
    line = '=' * 30 + '\n'
    text = f"{line}Time: {time.strftime('%Y-%m-%d %H:%M:%S')}\nCashier: {current_user}\n{line}"
    for name, item in order.items():
        text += f"{name} x{item['quantity']} - ₱{item['price'] * item['quantity']:.2f}\n"
    text += f'{line}Sub Total: ₱{subtotal:.2f}\nDelivery Charges: ₱{fee:.2f}\nTotal: ₱{total:.2f}\n{line}Thank you for your order!\n'
    order.clear()  # empty the order
    clear_right()
    heading('Receipt:')
    widget = place_right(
        Text(
            dash_board,
            width=40,
            height=18,
            bg='light gray',
            fg='black',
            font=('Arial', 10),
            wrap='word',
        ),
        820,
        120,
    )
    widget.insert(tk.END, text)
    widget.config(state='disabled')
    place_right(
        orange_button(dash_board, 'Print Receipt', lambda: print_receipt(text), 12),
        820,
        450,
    )
    place_right(orange_button(dash_board, 'New Order', show_order, 12), 965, 450)


# Function to save and print the receipt
def print_receipt(text):
    try:
        RECEIPTS_DIR.mkdir(exist_ok=True)
        path = RECEIPTS_DIR / f'receipt_{time.time_ns()}.txt'
        path.write_text(text, encoding='utf-8-sig')
        if sys.platform == 'win32':
            os.startfile(path, 'print')
        else:
            subprocess.run(['lp', str(path)], check=True)
        messagebox.showinfo(
            'Print Receipt', f'Sent to printer.\nCopy saved as {path.name}'
        )
    except (OSError, subprocess.CalledProcessError) as e:
        messagebox.showerror(
            'Print Failed', f'Could not print. Check the receipts folder.\n{e}'
        )


# Function to create a label with its input box
def field(parent, label, row, values=None, show=''):
    Label(parent, text=label, bg='white', fg='gray', font=('Arial', 10)).grid(
        row=row, column=0, sticky='w', padx=10, pady=4
    )
    widget = (
        ttk.Combobox(parent, values=values, state='readonly', width=28)
        if values
        else ttk.Entry(parent, width=31, show=show)
    )
    widget.grid(row=row, column=1, sticky='w', pady=4)
    return widget


# Function to replace the text inside an input box
def fill(entry, value):
    entry.delete(0, tk.END)
    entry.insert(0, value)


# Function to check that the price typed is a valid number
def read_price(entry):
    try:
        value = float(entry.get())
        if 0 < value < 100000:
            return value
    except ValueError:
        pass
    messagebox.showerror('Invalid', 'Enter a price greater than 0.')
    return None


# Function to create the card on the right side for the admin
def side_card(title, photo=None, text=''):
    clear_right()
    card = place_right(Frame(dash_board, width=270, height=390, bg='white', bd=1, relief='solid'), 820, 120)
    card.pack_propagate(False)
    Label(card, text=title, bg=ORANGE, fg='white', font=('Arial', 13, 'bold'), pady=6, wraplength=250).pack(fill='x')
    if photo:
        picture = Label(card, image=photo, bg='white')
        picture.image = photo
        picture.pack(pady=8)
    if text:
        Label(card, text=text, bg='white', fg='gray', font=('Arial', 12), wraplength=250).pack(pady=8)
    return card


# Function to prepare the middle and top area of an admin page
def admin_page(key, title, searching=False):
    highlight(key)
    search.place_forget()
    if search_image_tk:
        search_image.place_forget()
    page_title.place_forget()
    if searching:
        search.place(x=210, y=67)
        if search_image_tk:
            search_image.place(x=170, y=55)
    else:
        page_title.config(text=title)
        page_title.place(x=190, y=60)
    show_products([], '')  # same scrollable frame as the menu, emptied


# Function to display the Edit page
def show_edit():
    admin_page('edit', 'Edit Price', searching=True)
    search.delete(0, tk.END)
    search.insert(0, place_holder_text)
    search.config(fg='gray')
    dash_board.focus_set()
    show_products(list(menu))
    side_card('Edit Price', text='Click a product to edit its price.')


# Function to show the chosen product, its large picture and price entry
def edit_item(name):
    image = menu[name]['image']
    photo = None
    if image and (PRODUCTS_DIR / image).exists():
        photo = load_image(PRODUCTS_DIR / image, (170, 170), keep_ratio=True)
    card = side_card(name, photo)
    current = Label(card, text=f"Current price: ₱{menu[name]['price']:g}", bg='white', fg='gray', font=('Arial', 12))
    current.pack(pady=(8, 0))
    Label(card, text='New price (₱)', bg='white', fg='gray').pack(pady=(8, 2))
    entry = ttk.Entry(card, width=18)
    entry.pack()

    # Function to save the new price
    def save_price(event=None):
        value = read_price(entry)
        if value is None:
            return
        menu[name]['price'] = value
        save_data()
        current.config(text=f'Current price: ₱{value:g}')
        if product_buttons[name].winfo_exists():  # it may be filtered out by search
            product_buttons[name].config(text=f'₱{value:g}: {name}')
        fill(entry, '')
        messagebox.showinfo('Saved', 'Price updated.')

    entry.bind('<Return>', save_price)
    orange_button(card, 'Save Price', save_price, 14).pack(pady=10)


# Function to display the Add Menu page
def show_add():
    admin_page('add', 'Add Menu')
    name_entry = field(product_frame, 'Name', 0)
    category_box = field(product_frame, 'Category', 1, ['burgers', 'fries', 'drinks', 'pizza'])
    price_entry = field(product_frame, 'Price (₱)', 2)
    image_entry = field(product_frame, 'Image (optional)', 3)
    side_card('Preview', text='Choose an image to preview it.')

    # Function to pick an image and preview it
    def browse():
        path = filedialog.askopenfilename(filetypes=[('Images', '*.png *.jpg *.jpeg')])
        if path:
            fill(image_entry, path)
            side_card('Preview', load_image(path, (170, 170), keep_ratio=True), name_entry.get())

    # Function to add a new item to the menu
    def add_menu():
        name, source = name_entry.get().strip(), image_entry.get().strip()
        if not name or not category_box.get() or name.lower() in (n.lower() for n in menu):
            messagebox.showerror('Invalid', 'Enter a unique name and pick a category.')
            return
        value = read_price(price_entry)
        if value is None:
            return
        image = ''
        if source:
            try:
                image = f'custom_{time.time_ns()}{Path(source).suffix}'
                PRODUCTS_DIR.mkdir(parents=True, exist_ok=True)
                shutil.copy(source, PRODUCTS_DIR / image)
            except OSError as e:
                messagebox.showerror('Image Error', str(e))
                return
        menu[name] = {'category': category_box.get(), 'price': value, 'image': image}
        save_data()
        messagebox.showinfo('Saved', f'{name} added.')
        show_add()

    ttk.Button(product_frame, text='Browse', command=browse).grid(row=3, column=2, padx=5)
    orange_button(product_frame, 'Add Menu', add_menu).grid(row=4, column=1, pady=10)


# Function to display the User page
def show_user():
    admin_page('user', 'Users')
    user_box = field(product_frame, 'Edit existing', 0, ['(new user)'] + list(users))
    user_box.set('(new user)')
    uname = field(product_frame, 'Username', 1)
    full_name = field(product_frame, 'Full name', 2)
    email = field(product_frame, 'Email', 3)
    role = field(product_frame, 'Role', 4, ['staff', 'admin'])
    role.set('staff')
    password = field(product_frame, 'Password', 5, show='*')
    Label(product_frame, text='Leave password blank to keep the old one.', fg='gray', font=('Arial', 8)).grid(row=6, column=1, sticky='w')
    side_card('User', text='New user')

    # Function to fill in the details of the chosen user
    def load_user(event=None):
        chosen = users.get(user_box.get(), {})
        fill(uname, user_box.get() if chosen else '')
        fill(full_name, chosen.get('name', ''))
        fill(email, chosen.get('email', ''))
        role.set(chosen.get('role', 'staff'))
        fill(password, '')
        side_card('User', text=f"{chosen.get('name') or uname.get() or 'New user'}\n({role.get()})")

    # Function to add a new user or edit an existing one
    def save_user():
        global current_user
        old = user_box.get() if user_box.get() in users else None
        name, mail, secret = uname.get().strip(), email.get().strip(), password.get()
        if not name or '@' not in mail or (name != old and name in users):
            messagebox.showerror('Invalid', 'Enter a unique username and a valid email.')
            return
        if (secret or not old) and len(secret) < 4:
            messagebox.showerror('Invalid', 'Password needs at least 4 characters.')
            return
        if old == current_user and role.get() != 'admin':
            messagebox.showerror('Invalid', 'You cannot remove your own admin role.')
            return
        record = users.pop(old) if old else {}
        record.update(name=full_name.get().strip(), email=mail, role=role.get())
        if secret:
            record['password'] = hash_password(secret)
        users[name] = record
        if old == current_user:
            current_user = name
        save_data()
        messagebox.showinfo('Saved', 'User saved.')
        show_user()

    user_box.bind('<<ComboboxSelected>>', load_user)
    orange_button(product_frame, 'Save User', save_user).grid(row=7, column=1, pady=10)


# Function to switch the screen to the admin view
def admin_view():
    for key in ('home', 'pizza', 'burgers', 'fries', 'drinks'):
        nav_buttons[key].place_forget()
    for key, y in (('edit', 180), ('add', 240), ('user', 300)):
        nav_buttons[key].place(x=100, y=y)
    login_button.config(text='Profile')
    show_edit()


# Function to switch the screen back to the menu view
def menu_view():
    page_title.place_forget()
    search.place(x=210, y=67)
    search.delete(0, tk.END)
    search.insert(0, place_holder_text)
    search.config(fg='gray')
    if search_image_tk:
        search_image.place(x=170, y=55)
    for key in ('edit', 'add', 'user'):
        nav_buttons[key].place_forget()
    for key, y in (('home', 180), ('pizza', 240), ('burgers', 300), ('fries', 360), ('drinks', 420)):
        nav_buttons[key].place(x=100, y=y)

# Function to build the Edit Price tab
def build_price_tab(price_tab):
    item_box = field(price_tab, 'Item', 0, list(menu))
    price_entry = field(price_tab, 'New price (₱)', 1)
    item_box.bind(
        '<<ComboboxSelected>>',
        lambda e: fill(price_entry, f"{menu[item_box.get()]['price']:g}"),
    )

    # Function to save the new price
    def save_price():
        if not item_box.get():
            messagebox.showerror('Invalid', 'Select an item.')
            return
        value = read_price(price_entry)
        if value is not None:
            menu[item_box.get()]['price'] = value
            save_data()
            messagebox.showinfo('Saved', 'Price updated.')

    orange_button(price_tab, 'Save Price', save_price).grid(row=2, column=1, pady=10)


# Function to build the Add Menu tab
def build_add_tab(add_tab):
    name_entry = field(add_tab, 'Name', 0)
    category_box = field(add_tab, 'Category', 1, ['burgers', 'fries', 'drinks', 'pizza'])
    new_price = field(add_tab, 'Price (₱)', 2)
    image_entry = field(add_tab, 'Image (optional)', 3)
    ttk.Button(
        add_tab,
        text='Browse',
        command=lambda: fill(
            image_entry,
            filedialog.askopenfilename(filetypes=[('Images', '*.png *.jpg *.jpeg')]),
        ),
    ).grid(row=3, column=2, padx=5)

    # Function to add a new item to the menu
    def add_menu():
        name, source = name_entry.get().strip(), image_entry.get().strip()
        if (
            not name
            or not category_box.get()
            or name.lower() in (n.lower() for n in menu)
        ):
            messagebox.showerror('Invalid', 'Enter a unique name and pick a category.')
            return
        value = read_price(new_price)
        if value is None:
            return
        image = ''
        if source:
            try:
                image = f'custom_{time.time_ns()}{Path(source).suffix}'
                PRODUCTS_DIR.mkdir(parents=True, exist_ok=True)
                shutil.copy(source, PRODUCTS_DIR / image)
            except OSError as e:
                messagebox.showerror('Image Error', str(e))
                return
        menu[name] = {'category': category_box.get(), 'price': value, 'image': image}
        save_data()
        messagebox.showinfo('Saved', f'{name} added.')
        admin_view()

    orange_button(add_tab, 'Add Menu', add_menu).grid(row=4, column=4, pady=10)


# Function to build the Users tab
def build_user_tab(user_tab):
    user_box = field(user_tab, 'Edit existing', 0, ['(new user)'] + list(users))
    user_box.set('(new user)')
    uname = field(user_tab, 'Username', 1)
    email = field(user_tab, 'Email', 2)
    role = field(user_tab, 'Role', 3, ['staff', 'admin'])
    role.set('staff')
    pw = field(user_tab, 'Password', 4, show='*')
    Label(
        user_tab,
        text='Leave password blank to keep the old one.',
        bg='white',
        fg='gray',
        font=('Arial', 8),
    ).grid(row=5, column=1, sticky='w')

    # Function to fill in the details of the chosen user
    def load_user(event=None):
        chosen = users.get(user_box.get())
        fill(uname, user_box.get() if chosen else '')
        fill(email, chosen['email'] if chosen else '')
        role.set(chosen['role'] if chosen else 'staff')
        fill(pw, '')

    user_box.bind('<<ComboboxSelected>>', load_user)

    # Function to add a new user or edit an existing one
    def save_user():
        global current_user
        old = user_box.get() if user_box.get() in users else None
        name, mail, secret = uname.get().strip(), email.get().strip(), pw.get()
        if not name or '@' not in mail or (name != old and name in users):
            messagebox.showerror('Invalid', 'Enter a unique username and a valid email.')
            return
        if (secret or not old) and len(secret) < 4:
            messagebox.showerror('Invalid', 'Password needs at least 4 characters.')
            return
        if old == current_user and role.get() != 'admin':
            messagebox.showerror('Invalid', 'You cannot remove your own admin role.')
            return
        record = users.pop(old) if old else {}
        record.update(email=mail, role=role.get())
        if secret:
            record['password'] = hash_password(secret)
        users[name] = record
        if old == current_user:
            current_user = name
        save_data()
        messagebox.showinfo('Saved', 'User saved.')
        admin_view()
        admin_panel.select(2)

    orange_button(user_tab, 'Save User', save_user).grid(row=6, column=1, pady=10)


# Function to show or hide the password
def toggle_password_visibility(entry, variable):
    entry.config(show='' if variable.get() else '*')


# Function to display the login form
def login_display():
    clear_right()
    frame = place_right(
        Frame(dash_board, width=270, height=390, bg='light gray', bd=5), 820, 120
    )
    Label(
        frame, text='Log In', fg=ORANGE, bg='light gray', font=('Roboto', 24, 'bold')
    ).place(x=75, y=10)
    Label(frame, text='Username:', font=('Arial', 14), fg='gray', bg='light gray').place(
        x=10, y=100
    )
    username = Entry(frame, bd=0, width=20, fg='gray', font=('Arial', 14))
    username.place(x=10, y=130)
    Label(frame, text='Password:', font=('Arial', 14), fg='gray', bg='light gray').place(
        x=10, y=160
    )
    password = Entry(frame, bd=0, width=20, fg='gray', font=('Arial', 14), show='*')
    password.place(x=10, y=190)
    visible = BooleanVar(master=dash_board)
    check = Checkbutton(
        frame,
        text='Show Password',
        bg='light gray',
        fg=ORANGE,
        font=('Arial', 8),
        variable=visible,
        command=lambda: toggle_password_visibility(password, visible),
    )
    check.var = visible
    check.place(x=10, y=214)
    Button(
        frame,
        command=forgot_password,
        text='Forgot Password?',
        border=0,
        bg='light gray',
        font=('Arial', 8),
        cursor='hand2',
        fg=ORANGE,
    ).place(x=140, y=216)

    # Function to check the username and password
    def sign_in(event=None):
        global current_user, failed_logins, locked_until
        wait = int(locked_until - time.time())
        if wait > 0:
            messagebox.showerror('Too Many Attempts', f'Try again in {wait + 1} seconds.')
            return
        name = username.get().strip()
        if name in users and users[name]['password'] == hash_password(password.get()):
            current_user, failed_logins = name, 0
            logout_button.place(x=100, y=480)
            if users[name]['role'] == 'admin':
                login_button.config(text='Admin', command=admin_view)
                admin_view()
            else:
                login_button.config(state='disabled')
                show_order()
            return
        failed_logins += 1
        if failed_logins >= 3:  # lock the login after 3 wrong tries
            failed_logins, locked_until = 0, time.time() + 30
            messagebox.showerror('Too Many Attempts', 'Login locked for 30 seconds.')
        else:
            messagebox.showerror('Invalid', 'Invalid username or password')

    username.bind('<Return>', sign_in)
    password.bind('<Return>', sign_in)
    orange_button(frame, 'Sign in', sign_in, 22).place(x=10, y=250)
    username.focus_set()


# Function to log out and go back to the home screen

def logout():
    global current_user, admin_panel

    warning = (
        ' The unfinished order will be discarded.'
        if order else ''
    )

    if not messagebox.askyesno(
        'Logout',
        'Log out now?' + warning
    ):
        return

    current_user = None
    order.clear()

    if admin_panel is not None:
        admin_panel.destroy()
        admin_panel = None

    clear_right()

    logout_button.place_forget()

    login_button.config(
        state='normal',
        text='Login',
        command=login_display
    )

    # Restore normal customer/staff navigation.
    menu_view()

    # Restore the default menu.
    show_category()

    # Display advertisements.
    show_ads()


# Function to reset a forgotten password
def forgot_password():
    window = tk.Toplevel(dash_board, bg='white')
    window.title('Password Recovery')
    window.geometry('925x500+300+200')
    window.resizable(False, False)
    window.grab_set()
    frame = Frame(window, width=350, height=360, bg='white', relief=tk.RAISED, bd=5)
    frame.place(x=280, y=70)
    Label(
        frame, text='Password Recovery', fg='white', bg=ORANGE, font=('Arial', 20, 'bold')
    ).place(x=25, y=10)
    entries = []
    for i, label in enumerate(('Username', 'Email', 'New password')):
        Label(frame, text=label, bg='white', fg='gray', font=('Arial', 9)).place(
            x=25, y=60 + i * 62
        )
        entry = Entry(
            frame, width=35, font=('Arial', 11), bd=0, show='*' if i == 2 else ''
        )
        entry.place(x=28, y=82 + i * 62)
        Frame(frame, width=295, height=2, bg='black').place(x=25, y=104 + i * 62)
        entries.append(entry)
    attempts = []

    # Function to check the details and set the new password
    def submit():
        name, mail, secret = (
            e.get().strip() if i < 2 else e.get() for i, e in enumerate(entries)
        )
        record = users.get(name)
        if len(secret) < 4:
            messagebox.showerror(
                'Invalid', 'New password needs at least 4 characters.', parent=window
            )
        elif record and record['email'].lower() == mail.lower():
            record['password'] = hash_password(secret)
            save_data()
            messagebox.showinfo(
                'Password Recovery', 'Password reset. You can now sign in.', parent=window
            )
            window.destroy()
        else:
            attempts.append(1)
            messagebox.showerror(
                'Invalid', 'Username and email do not match.', parent=window
            )
            if len(attempts) >= 3:
                window.destroy()

    orange_button(frame, 'Reset Password', submit, 28).place(x=30, y=270)


# Dictionary to track the navigation buttons
nav_buttons = {}


# Function to highlight the active navigation button
def highlight(key):
    for name, button in nav_buttons.items():
        button.config(bg='#D3D3D3' if name == key else 'white')


# Function to create the navigation buttons
def create_button(path, text, y, command):
    button = Button(
        dash_board,
        text=text,
        fg='gray',
        font=('Arial', 8),
        compound='top',
        bg='white',
        relief='flat',
        command=command,
    )
    if path.exists():
        photo = load_image(path, (40, 40), keep_ratio=True) if path.exists() else None
        if photo:
            button.config(image=photo)
            button.image = photo
    button.place(x=100, y=y)
    return button


# Scrollable Frame for items
product_frame = customtkinter.CTkScrollableFrame(dash_board, width=600, height=380)

# Login button
login_image_tk = load_image(NAVIGATION_DIR / 'login.png', (40, 40))
login_button = Button(
    dash_board,
    relief='flat',
    fg='gray',
    bg='white',
    text='Login',
    compound='top',
    command=login_display,
)
if login_image_tk:
    login_button.config(image=login_image_tk)
login_button.place(x=100, y=120)

# Create the buttons for each category
nav_buttons['home'] = create_button(
    NAVIGATION_DIR / 'home.png', 'Home', 180, show_category
)
for key, text, path, y in (
    ('pizza', 'Pizza', NAVIGATION_DIR / 'pizza.png', 240),
    ('burgers', 'Burger', NAVIGATION_DIR / 'burger.png', 300),
    ('fries', 'Fries', NAVIGATION_DIR / 'fries.png', 360),
    ('drinks', 'Drinks', NAVIGATION_DIR / 'drinks.png', 420),
):
    nav_buttons[key] = create_button(path, text, y, lambda k=key: show_category(k))

# Logout button (only shown after login)
logout_image_tk = load_image(NAVIGATION_DIR / 'Logout.png', (40, 40))
logout_button = Button(
    dash_board,
    relief='flat',
    fg='gray',
    bg='white',
    text='Logout',
    compound='top',
    command=logout,
)
if logout_image_tk:
    logout_button.config(image=logout_image_tk)

# Buttons for the admin (shown only after an admin logs in)
nav_buttons['profile'] = login_button
for key, text, command in (('edit', 'Edit', show_edit), ('add', 'Add', show_add), ('user', 'User', show_user)):
    nav_buttons[key] = create_button(NAVIGATION_DIR / f'{key}.png', text, 180, command)
    nav_buttons[key].place_forget()

# Title shown in place of the search bar
page_title = Label(dash_board, bg=ORANGE, fg='white', font=('Arial', 16, 'bold'), padx=10)

# Footer
ttk.Label(
    dash_board,
    text='© 2024 | Icons, backgrounds, and images are created and generated using Canva and Gemini AI',
    foreground='gray',
    background='#F2E1C9',
    font=('Arial', 8),
).place(relx=0.5, rely=1.0, anchor='s', y=-7)


# Function to start the app
def main():
    show_category()
    show_ads()
    dash_board.mainloop()


# Run the main loop
if __name__ == "__main__":
    main()