# REVBOY Exhaust (Inventory & Cashier Desktop App)

A desktop application for small workshops/stores to manage **storehouse inventory**, **imports/exports**, **customers**, **employees**, and a **cashier (POS) flow**. Built with **Python**, **CustomTkinter** (Tkinter theme), and **SQLite**.

## ✨ Main Features
- **Login screen** with username/password (reads from `users` table in SQLite).
- **Main hub** with buttons for: _Storehouse (Locker)_, _Casher (POS)_, _Employees_, and _Calendar_. Language toggle **E/ع**.
- **Locker (Storehouse)** window:
  - Material / Equipments **Import** (+ add/update/remove, search, two treeviews).
  - **Export** reporting by year/month with total price.
  - **Materials in storehouse** view with update/remove (affects DB).
  - **Customers** view (search by name).
  - **Inventory** view.
- **Casher (POS)** window:
  - Browse items from **Locker** (Category/Name/Quantity), add to bill, update quantities, remove.
  - Add optional **service fees**.
  - **Save** creates:
    - Customer record in `Customers` (Name, Car, Phone, Payment, Amount, Date).
    - Export records in `Export` (Name, Quantity, Price, Date) and decrements stock from `Locker`.
- **Employees** window (admins only UI): scaffold with add/search/apply/remove buttons and a treeview for employee records.

## 🧩 Tech Stack
- Python 3.x
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) + Tkinter
- SQLite (`./DB/app.db`)
- Pillow (for images)

## 📁 Project Structure (key files)
```
app.py               # Login screen and app launcher
appOnDB.py           # Main window (REVBOY Exhaust) and navigation to sub‑windows
DBFunctions.py       # Reusable DB helpers (insert/fetch/update/delete, stock inc/dec)
lockerwindowfile.py  # Locker: Import/Export, Materials, Customers, Inventory
casherWindowFile.py  # Cashier/POS flow: basket, fees, save to Customers/Export, stock decrement
employeewindowfile.py# Employees window (admin UI scaffold)
DB/app.db            # SQLite database (expected to exist)
imgs/                # Button/hero images (icons, backgrounds)
Themes/azure.tcl     # Tk theme used by main window
```

## 🔧 Installation
1. **Create and activate** a virtual environment (recommended).
2. **Install dependencies**:
   ```bash
   pip install customtkinter pillow
   ```
   _Tkinter and sqlite3 ship with standard Python on most platforms._

3. Ensure the **database file** exists: `./DB/app.db` (see “Database & Tables” below).

## ▶️ Run
From the project root:
```bash
python app.py
```
- This opens the **Login** window. Enter a username/password that exist in the `users` table.
- On success, the **REVBOY Exhaust** main window opens with buttons to **Storehouse**, **Casher**, **Employees**, and **Calendar**.

## 🗄️ Database & Tables (expected by the code)
The application uses `./DB/app.db` and expects the following tables (column names inferred from the code):

- **users**: `name`, `password`, `Admin`  
  Used by login and role checks.

- **Locker**: `Name`, `Category`, `Quantity`, `Cost`, `Price` (aka Sell)  
  - POS fetches `Price` by `Name` and decrements `Quantity` on sales.
  - Materials view updates `Cost` and removes rows by `Name`.

- **Export**: `name`, `quantity`, `price`, `date`  
  - Filled when saving a sale; used by Export reporting (filter by year/month).

- **Customers**: `Name`, `Car`, `Phone`, `Payment`, `Amount`, `Date`  
  - New row added on each POS save with total bill `Amount`.

- **Material** and **Equipments** (for Import logs): `name`, `category`, `quantity`, `cost`, `sell price`, `date`  
  - Used by Import tab with dual treeviews and search.

> If your database is empty, create these tables with the columns above before running. (A simple seed of `users` is required to log in.)

## 🌐 Localization
- The UI supports **English** and **Arabic**. Use the **E/ع** buttons on the main window to toggle labels and button texts.

## 🧠 How things connect
- `app.py` launches the **login** and, on success, instantiates `joining` from `appOnDB.py` (the main hub).
- The hub opens **toplevel** windows:
  - **Locker**: import/export/materials/customers/inventory management.
  - **Casher**: point‑of‑sale that writes to **Customers** and **Export**, and **updates Locker stock**.
  - **Employees**: admin UI scaffold.
- `DBFunctions.py` provides shared helpers: insert, select, update, delete and stock increment/decrement.

## ✅ Roadmap / Notes
- Add **input validation** and **parameterized SQL** to avoid SQL injection in raw f‑strings.
- Centralize and version **DB schema migrations**.
- Replace magic strings with **enums/constants** for table/column names.
- Persist **roles/permissions** and enforce in UI (currently mostly UI‑level).

## 📄 License
Add your preferred license here (e.g., MIT).

---

### Screenshots (optional)
Place screenshots of the main window, Locker, and Casher here (`imgs/`).

