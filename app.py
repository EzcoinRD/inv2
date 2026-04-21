
import streamlit as st
import sqlite3
from contextlib import closing
from datetime import datetime, date
from decimal import Decimal
import hashlib
import uuid

DB_PATH = "laundromat_app.db"

TEXT = {
    "en": {
        "app_title": "EZ Coin Laundry",
        "login_english": "Login English",
        "login_spanish": "Login Spanish",
        "username": "Username",
        "password": "Password",
        "sign_in": "Sign In",
        "biometric": "Use Face ID / Biometric",
        "logout": "Logout",
        "main_menu": "Main Menu",
        "sales": "Sales",
        "customer_count": "Customer Count",
        "change_given": "Change Given",
        "bathroom": "Bathroom",
        "close_day": "Close Day",
        "daily_overview": "Daily Overview",
        "purchases_refunds": "Purchases & Refunds",
        "reports": "Reports",
        "admin": "Admin",
        "product": "Product",
        "done": "Done",
        "save": "Save",
        "back": "Back",
        "cancel": "Cancel",
        "sale_summary": "Sale Summary",
        "confirm_save_sale": "Confirm / Save Sale",
        "back_to_edit": "Back to Edit",
        "cancel_sale": "Cancel Sale",
        "sale_saved": "Sale saved",
        "total_collected": "Total collected",
        "total_to_collect": "Total to Collect",
        "products_sold_today": "Products Sold Today",
        "customer_count_entries": "Customer Count Entries",
        "change_given_entries": "Change Given Entries",
        "bathroom_entries": "Bathroom Entries",
        "summary": "Summary",
        "product_sales": "Product Sales",
        "bathroom_sales": "Bathroom Sales",
        "total_sales": "Total Sales",
        "purchases": "Purchases",
        "refunds": "Refunds",
        "starting_cash": "Starting Cash",
        "money_on_hand": "Money on Hand",
        "expected_money_on_hand": "Expected Money on Hand",
        "over_short": "Over / Short",
        "notes": "Notes",
        "confirm_close_day": "Confirm Close Day",
        "add_adjustment": "Add Adjustment",
        "cash_coin_adjustments": "Cash / Coin Adjustments",
        "type": "Type",
        "purchase": "Purchase",
        "refund": "Refund",
        "category": "Category",
        "amount": "Amount",
        "description": "Description",
        "add_receipt": "Add receipt?",
        "yes": "Yes",
        "no": "No",
        "machine_number": "Machine Number",
        "customer_name": "Customer Name",
        "customer_phone": "Customer Phone",
        "issue_code": "Issue Code",
        "amount_refunded": "Amount Refunded",
        "issue_description": "Issue Description",
        "inventory_received": "Inventory Received",
        "cases_received": "Cases Received",
        "units_per_case": "Units Per Case",
        "confirm_save_receipt": "Confirm / Save Receipt",
        "void": "Void",
        "open": "Open",
        "closed": "Closed",
        "recorded_by": "Recorded By",
        "timestamp": "Timestamp",
        "status": "Status",
        "qty": "Qty",
        "line_total": "Line Total",
        "unit_price": "Unit Price",
        "close_day_saved": "Day closed",
        "insufficient_permissions": "You do not have permission to access this page.",
        "day_closed": "This day is closed.",
        "enter_value": "Enter a value greater than zero.",
        "no_items_selected": "No items selected.",
        "entry_voided": "Entry voided.",
        "inventory_units": "Inventory Units",
        "display_order": "Display Order",
        "active": "Active",
        "role": "Role",
        "starting_rolled_coin_reserve": "Starting Rolled Coin Reserve",
        "reopen_day": "Reopen Day",
        "reopen_reason": "Reopen Reason",
        "day_reopened": "Day reopened",
    },
    "es": {
        "app_title": "EZ Coin Laundry",
        "login_english": "Iniciar en Inglés",
        "login_spanish": "Iniciar en Español",
        "username": "Usuario",
        "password": "Contraseña",
        "sign_in": "Ingresar",
        "biometric": "Usar Face ID / Biométrico",
        "logout": "Cerrar sesión",
        "main_menu": "Menú Principal",
        "sales": "Ventas",
        "customer_count": "Conteo de Clientes",
        "change_given": "Cambio Entregado",
        "bathroom": "Baño",
        "close_day": "Cerrar Día",
        "daily_overview": "Resumen Diario",
        "purchases_refunds": "Compras y Reembolsos",
        "reports": "Reportes",
        "admin": "Admin",
        "product": "Producto",
        "done": "Hecho",
        "save": "Guardar",
        "back": "Regresar",
        "cancel": "Cancelar",
        "sale_summary": "Resumen de Venta",
        "confirm_save_sale": "Confirmar / Guardar Venta",
        "back_to_edit": "Regresar a Editar",
        "cancel_sale": "Cancelar Venta",
        "sale_saved": "Venta guardada",
        "total_collected": "Total cobrado",
        "total_to_collect": "Total a Cobrar",
        "products_sold_today": "Productos Vendidos Hoy",
        "customer_count_entries": "Entradas de Conteo de Clientes",
        "change_given_entries": "Entradas de Cambio Entregado",
        "bathroom_entries": "Entradas de Baño",
        "summary": "Resumen",
        "product_sales": "Ventas de Productos",
        "bathroom_sales": "Ventas de Baño",
        "total_sales": "Ventas Totales",
        "purchases": "Compras",
        "refunds": "Reembolsos",
        "starting_cash": "Efectivo Inicial",
        "money_on_hand": "Dinero en Mano",
        "expected_money_on_hand": "Dinero Esperado en Mano",
        "over_short": "Sobrante / Faltante",
        "notes": "Notas",
        "confirm_close_day": "Confirmar Cierre del Día",
        "add_adjustment": "Agregar Ajuste",
        "cash_coin_adjustments": "Ajustes de Efectivo / Moneda",
        "type": "Tipo",
        "purchase": "Compra",
        "refund": "Reembolso",
        "category": "Categoría",
        "amount": "Monto",
        "description": "Descripción",
        "add_receipt": "¿Agregar recibo?",
        "yes": "Sí",
        "no": "No",
        "machine_number": "Número de Máquina",
        "customer_name": "Nombre del Cliente",
        "customer_phone": "Teléfono del Cliente",
        "issue_code": "Código de Problema",
        "amount_refunded": "Monto Reembolsado",
        "issue_description": "Descripción del Problema",
        "inventory_received": "Inventario Recibido",
        "cases_received": "Cajas Recibidas",
        "units_per_case": "Unidades por Caja",
        "confirm_save_receipt": "Confirmar / Guardar Recibo",
        "void": "Anulado",
        "open": "Abierto",
        "closed": "Cerrado",
        "recorded_by": "Registrado Por",
        "timestamp": "Marca de Tiempo",
        "status": "Estado",
        "qty": "Cant.",
        "line_total": "Total de Línea",
        "unit_price": "Precio Unitario",
        "close_day_saved": "Día cerrado",
        "insufficient_permissions": "No tiene permiso para acceder a esta página.",
        "day_closed": "Este día está cerrado.",
        "enter_value": "Ingrese un valor mayor que cero.",
        "no_items_selected": "No hay productos seleccionados.",
        "entry_voided": "Entrada anulada.",
        "inventory_units": "Unidades de Inventario",
        "display_order": "Orden de Pantalla",
        "active": "Activo",
        "role": "Rol",
        "starting_rolled_coin_reserve": "Reserva Inicial de Moneda Enrollada",
        "reopen_day": "Reabrir Día",
        "reopen_reason": "Razón para Reabrir",
        "day_reopened": "Día reabierto",
    },
}

PRODUCTS = [
    ("P001", "Tide polvo", 2.50, 1),
    ("P002", "Roma", 2.50, 2),
    ("P003", "Ariel", 2.50, 3),
    ("P004", "Tide 10oz", 2.50, 4),
    ("P005", "Gain 10oz", 2.50, 5),
    ("P006", "Tide Grande", 7.50, 6),
    ("P007", "Gain Grande", 7.50, 7),
    ("P008", "Tide 24", 6.50, 8),
    ("P009", "Awesome", 2.50, 9),
    ("P010", "Suavitel Sheet", 2.50, 10),
    ("P011", "Gain Sheet", 2.50, 11),
    ("P012", "Downey Grande", 4.00, 12),
    ("P013", "Downey Intense", 2.50, 13),
    ("P014", "Suavitel azul", 2.50, 14),
    ("P015", "Suavitel Sol", 2.50, 15),
    ("P016", "Clorox", 2.50, 16),
    ("P017", "Soillove", 2.50, 17),
    ("P018", "Bag", 1.00, 18),
    ("P019", "Soda", 1.50, 19),
    ("P020", "Water", 1.25, 20),
]

PURCHASE_CATEGORIES = ["Toilet paper", "Bleach", "Cleaning supplies", "Clean rags", "Other"]
REFUND_ISSUES = ["Too many clothes", "Too much soap", "Drained too quickly", "Did not spin", "Not enough water"]
ADJUSTMENT_TYPES = ["Cash Added", "Cash Taken", "Coin Added", "Coin Taken"]
VOIDABLE_TABLES = {
    "sale": ("sales_lines", "product_name", "line_total"),
    "customer": ("customer_count_entries", "count_added", None),
    "change": ("change_given_entries", "amount", None),
    "bathroom": ("bathroom_entries", "bathroom_count", "sales_amount"),
}

def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")

def today_iso() -> str:
    return date.today().isoformat()

def t(key: str) -> str:
    return TEXT[st.session_state.get("lang", "en")].get(key, key)

def current_user():
    return st.session_state.get("user")

def current_role():
    return st.session_state.get("role")

def require_role(*roles):
    if current_role() not in roles:
        st.error(t("insufficient_permissions"))
        st.stop()

def get_day_status(day_str: str) -> str:
    with closing(get_conn()) as conn:
        row = conn.execute(
            "SELECT status FROM day_close WHERE business_date = ? ORDER BY id DESC LIMIT 1",
            (day_str,),
        ).fetchone()
        return row["status"] if row else "Open"

def is_day_closed(day_str: str) -> bool:
    return get_day_status(day_str) == "Closed"

def guard_open_day():
    if is_day_closed(today_iso()):
        st.error(t("day_closed"))
        st.stop()

def fmt_ts(value: str) -> str:
    try:
        return datetime.fromisoformat(value).strftime("%I:%M %p")
    except Exception:
        return value

def seed_products(conn):
    existing = conn.execute("SELECT COUNT(*) c FROM products").fetchone()["c"]
    if existing == 0:
        conn.executemany(
            """
            INSERT INTO products (
                product_id, product_name, category, unit_sale_price, units_per_case,
                starting_inventory_units, active, display_order
            ) VALUES (?, ?, 'Product', ?, NULL, NULL, 1, ?)
            """,
            [(pid, name, price, order) for pid, name, price, order in PRODUCTS],
        )

def init_db():
    with closing(get_conn()) as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL,
                active INTEGER NOT NULL DEFAULT 1,
                biometric_enabled INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS products (
                product_id TEXT PRIMARY KEY,
                product_name TEXT NOT NULL,
                category TEXT NOT NULL,
                unit_sale_price REAL NOT NULL,
                units_per_case INTEGER,
                starting_inventory_units INTEGER,
                active INTEGER NOT NULL DEFAULT 1,
                display_order INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS sales_lines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id TEXT NOT NULL,
                business_date TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                product_id TEXT NOT NULL,
                product_name TEXT NOT NULL,
                unit_price REAL NOT NULL,
                qty INTEGER NOT NULL,
                line_total REAL NOT NULL,
                entered_by TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Saved',
                voided_by TEXT,
                voided_timestamp TEXT,
                void_reason TEXT
            );

            CREATE TABLE IF NOT EXISTS customer_count_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_date TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                count_added INTEGER NOT NULL,
                recorded_by TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Saved',
                voided_by TEXT,
                voided_timestamp TEXT,
                void_reason TEXT
            );

            CREATE TABLE IF NOT EXISTS bathroom_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_date TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                bathroom_count INTEGER NOT NULL,
                sales_amount REAL NOT NULL,
                recorded_by TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Saved',
                voided_by TEXT,
                voided_timestamp TEXT,
                void_reason TEXT
            );

            CREATE TABLE IF NOT EXISTS change_given_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_date TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                amount REAL NOT NULL,
                recorded_by TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Saved',
                voided_by TEXT,
                voided_timestamp TEXT,
                void_reason TEXT
            );

            CREATE TABLE IF NOT EXISTS purchase_refund_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_date TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                entry_type TEXT NOT NULL,
                category TEXT,
                amount REAL,
                description TEXT,
                receipt_image_name TEXT,
                receipt_image_bytes BLOB,
                machine_number INTEGER,
                customer_name TEXT,
                customer_phone TEXT,
                issue_code TEXT,
                issue_description TEXT,
                recorded_by TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Saved'
            );

            CREATE TABLE IF NOT EXISTS inventory_receipts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                receipt_id TEXT NOT NULL,
                business_date TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                product_id TEXT NOT NULL,
                product_name TEXT NOT NULL,
                units_per_case INTEGER,
                cases_received INTEGER NOT NULL,
                units_added INTEGER NOT NULL,
                recorded_by TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Saved'
            );

            CREATE TABLE IF NOT EXISTS cash_adjustments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_date TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                adjustment_type TEXT NOT NULL,
                amount REAL NOT NULL,
                note TEXT,
                recorded_by TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Saved'
            );

            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            );

            CREATE TABLE IF NOT EXISTS day_close (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_date TEXT NOT NULL,
                closed_timestamp TEXT NOT NULL,
                closed_by TEXT NOT NULL,
                product_sales REAL NOT NULL,
                bathroom_sales REAL NOT NULL,
                total_sales REAL NOT NULL,
                customer_count INTEGER NOT NULL,
                change_given REAL NOT NULL,
                purchases REAL NOT NULL,
                refunds REAL NOT NULL,
                starting_cash REAL NOT NULL,
                money_on_hand REAL NOT NULL,
                expected_money_on_hand REAL NOT NULL,
                over_short REAL NOT NULL,
                notes TEXT,
                status TEXT NOT NULL DEFAULT 'Closed'
            );

            CREATE TABLE IF NOT EXISTS day_reopen_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_date TEXT NOT NULL,
                reopened_timestamp TEXT NOT NULL,
                reopened_by TEXT NOT NULL,
                reason TEXT
            );
            """
        )

        if conn.execute("SELECT COUNT(*) c FROM users").fetchone()["c"] == 0:
            conn.execute(
                "INSERT INTO users (username, password_hash, role, biometric_enabled) VALUES (?, ?, ?, ?)",
                ("admin", hash_password("admin123"), "admin", 1),
            )
            conn.execute(
                "INSERT INTO users (username, password_hash, role, biometric_enabled) VALUES (?, ?, ?, ?)",
                ("editor", hash_password("editor123"), "editor", 0),
            )
            conn.execute(
                "INSERT INTO users (username, password_hash, role, biometric_enabled) VALUES (?, ?, ?, ?)",
                ("viewer", hash_password("viewer123"), "viewer", 0),
            )

        seed_products(conn)

        defaults = {
            "starting_cash_default": "0",
            "starting_rolled_coin_reserve": "0",
        }
        for k, v in defaults.items():
            row = conn.execute("SELECT value FROM settings WHERE key = ?", (k,)).fetchone()
            if not row:
                conn.execute("INSERT INTO settings (key, value) VALUES (?, ?)", (k, v))

        conn.commit()

def fetch_products(active_only=True):
    with closing(get_conn()) as conn:
        query = "SELECT * FROM products"
        if active_only:
            query += " WHERE active = 1"
        query += " ORDER BY display_order, product_name"
        return conn.execute(query).fetchall()

def get_setting(key: str, default="0") -> str:
    with closing(get_conn()) as conn:
        row = conn.execute("SELECT value FROM settings WHERE key = ?", (key,)).fetchone()
        return row["value"] if row else default

def set_setting(key: str, value: str):
    with closing(get_conn()) as conn:
        conn.execute(
            "INSERT INTO settings(key, value) VALUES(?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (key, value),
        )
        conn.commit()

def summary_totals(day_str: str):
    with closing(get_conn()) as conn:
        product_sales = conn.execute(
            "SELECT COALESCE(SUM(line_total),0) s FROM sales_lines WHERE business_date = ? AND status != 'Void'",
            (day_str,),
        ).fetchone()["s"]
        bathroom_sales = conn.execute(
            "SELECT COALESCE(SUM(sales_amount),0) s FROM bathroom_entries WHERE business_date = ? AND status != 'Void'",
            (day_str,),
        ).fetchone()["s"]
        customer_count = conn.execute(
            "SELECT COALESCE(SUM(count_added),0) s FROM customer_count_entries WHERE business_date = ? AND status != 'Void'",
            (day_str,),
        ).fetchone()["s"]
        change_given = conn.execute(
            "SELECT COALESCE(SUM(amount),0) s FROM change_given_entries WHERE business_date = ? AND status != 'Void'",
            (day_str,),
        ).fetchone()["s"]
        purchases = conn.execute(
            "SELECT COALESCE(SUM(amount),0) s FROM purchase_refund_entries WHERE business_date = ? AND entry_type = 'Purchase' AND status != 'Void'",
            (day_str,),
        ).fetchone()["s"]
        refunds = conn.execute(
            "SELECT COALESCE(SUM(amount),0) s FROM purchase_refund_entries WHERE business_date = ? AND entry_type = 'Refund' AND status != 'Void'",
            (day_str,),
        ).fetchone()["s"]
        net_adjustments = conn.execute(
            """
            SELECT COALESCE(SUM(CASE
                WHEN adjustment_type IN ('Cash Added','Coin Added') THEN amount
                WHEN adjustment_type IN ('Cash Taken','Coin Taken') THEN -amount
                ELSE 0
            END),0) s
            FROM cash_adjustments
            WHERE business_date = ? AND status != 'Void'
            """,
            (day_str,),
        ).fetchone()["s"]
        return {
            "product_sales": float(product_sales or 0),
            "bathroom_sales": float(bathroom_sales or 0),
            "total_sales": float((product_sales or 0) + (bathroom_sales or 0)),
            "customer_count": int(customer_count or 0),
            "change_given": float(change_given or 0),
            "purchases": float(purchases or 0),
            "refunds": float(refunds or 0),
            "net_adjustments": float(net_adjustments or 0),
        }

def get_carry_forward_starting_cash(day_str: str) -> float:
    with closing(get_conn()) as conn:
        prior = conn.execute(
            "SELECT money_on_hand FROM day_close WHERE business_date < ? AND status = 'Closed' ORDER BY business_date DESC, id DESC LIMIT 1",
            (day_str,),
        ).fetchone()
        if prior:
            return float(prior["money_on_hand"])
    return float(get_setting("starting_cash_default", "0"))

def render_login():
    st.title(TEXT[st.session_state.get("lang", "en")]["app_title"])
    col1, col2 = st.columns(2)
    if col1.button(TEXT["en"]["login_english"], use_container_width=True):
        st.session_state.lang = "en"
    if col2.button(TEXT["es"]["login_spanish"], use_container_width=True):
        st.session_state.lang = "es"

    with st.form("login_form"):
        username = st.text_input(t("username"))
        password = st.text_input(t("password"), type="password")
        submitted = st.form_submit_button(t("sign_in"), use_container_width=True)
        if submitted:
            with closing(get_conn()) as conn:
                row = conn.execute(
                    "SELECT * FROM users WHERE username = ? AND active = 1",
                    (username,),
                ).fetchone()
            if row and row["password_hash"] == hash_password(password):
                st.session_state.authenticated = True
                st.session_state.user = row["username"]
                st.session_state.role = row["role"]
                st.session_state.page = "main_menu"
                st.rerun()
            st.error("Invalid login")

    st.button(t("biometric"), disabled=True, use_container_width=True)

def top_nav():
    cols = st.columns(3)
    if current_role() in ["admin", "viewer"]:
        if cols[0].button(t("reports"), use_container_width=True):
            st.session_state.page = "reports"
            st.rerun()
    else:
        cols[0].button(t("reports"), disabled=True, use_container_width=True)

    if current_role() == "admin":
        if cols[1].button(t("admin"), use_container_width=True):
            st.session_state.page = "admin"
            st.rerun()
    else:
        cols[1].button(t("admin"), disabled=True, use_container_width=True)

    if cols[2].button(t("logout"), use_container_width=True):
        keep_lang = st.session_state.get("lang", "en")
        st.session_state.clear()
        st.session_state.lang = keep_lang
        st.rerun()

def render_main_menu():
    st.title(t("main_menu"))
    top_nav()
    buttons = [
        ("sales_home", t("sales")),
        ("customer_count", t("customer_count")),
        ("change_given", t("change_given")),
        ("bathroom", t("bathroom")),
        ("close_day", t("close_day")),
        ("daily_overview", t("daily_overview")),
        ("purchases_refunds", t("purchases_refunds")),
    ]
    if current_role() == "admin":
        buttons.append(("inventory_received", t("inventory_received")))

    for page_key, label in buttons:
        if st.button(label, use_container_width=True):
            st.session_state.page = page_key
            st.rerun()

def render_sales_home():
    require_role("admin", "editor")
    st.title(t("sales"))
    if msg := st.session_state.pop("flash_message", None):
        st.success(msg)
    if st.button(t("product"), use_container_width=True):
        st.session_state.cart = {}
        st.session_state.page = "product_entry"
        st.rerun()
    if st.button(t("back"), use_container_width=True):
        st.session_state.page = "main_menu"
        st.rerun()

def render_product_entry():
    require_role("admin", "editor")
    guard_open_day()
    st.title(t("product"))
    cart = st.session_state.setdefault("cart", {})
    for product in fetch_products():
        pid = product["product_id"]
        qty = int(cart.get(pid, 0))
        cols = st.columns([4, 1.2, 1, 1.2, 1])
        cols[0].write(product["product_name"])
        cols[1].write(f"${float(product['unit_sale_price']):.2f}")
        if cols[2].button("-", key=f"minus_{pid}"):
            cart[pid] = max(0, qty - 1)
            st.rerun()
        cols[3].number_input("qty", min_value=0, value=qty, step=1, key=f"qty_{pid}", label_visibility="collapsed", disabled=True)
        if cols[4].button("+", key=f"plus_{pid}"):
            cart[pid] = qty + 1
            st.rerun()

    if st.button(t("done"), use_container_width=True):
        if not any(v > 0 for v in cart.values()):
            st.warning(t("no_items_selected"))
        else:
            st.session_state.page = "sale_summary"
            st.rerun()

def render_sale_summary():
    require_role("admin", "editor")
    st.title(t("sale_summary"))
    cart = st.session_state.get("cart", {})
    products = {row["product_id"]: row for row in fetch_products(False)}
    rows = []
    total = 0.0
    for pid, qty in cart.items():
        if qty > 0 and pid in products:
            p = products[pid]
            line_total = qty * float(p["unit_sale_price"])
            total += line_total
            rows.append((p["product_name"], qty, float(p["unit_sale_price"]), line_total))

    for name, qty, unit_price, line_total in rows:
        st.write(f"{name} | {t('qty')}: {qty} | ${unit_price:.2f} | ${line_total:.2f}")
    st.subheader(f"{t('total_to_collect')}: ${total:.2f}")

    c1, c2, c3 = st.columns(3)
    if c1.button(t("confirm_save_sale"), use_container_width=True):
        txid = str(uuid.uuid4())
        ts = now_iso()
        with closing(get_conn()) as conn:
            for pid, qty in cart.items():
                if qty > 0 and pid in products:
                    p = products[pid]
                    line_total = qty * float(p["unit_sale_price"])
                    conn.execute(
                        """
                        INSERT INTO sales_lines (
                            transaction_id, business_date, timestamp, product_id, product_name,
                            unit_price, qty, line_total, entered_by, status
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'Saved')
                        """,
                        (txid, today_iso(), ts, pid, p["product_name"], float(p["unit_sale_price"]), int(qty), float(line_total), current_user()),
                    )
                    conn.execute(
                        "UPDATE products SET starting_inventory_units = CASE WHEN starting_inventory_units IS NULL THEN NULL ELSE starting_inventory_units - ? END WHERE product_id = ?",
                        (int(qty), pid),
                    )
            conn.commit()
        st.session_state.cart = {}
        st.session_state.flash_message = f"{t('sale_saved')} | {t('total_collected')}: ${total:.2f}"
        st.session_state.page = "sales_home"
        st.rerun()

    if c2.button(t("back_to_edit"), use_container_width=True):
        st.session_state.page = "product_entry"
        st.rerun()

    if c3.button(t("cancel_sale"), use_container_width=True):
        st.session_state.cart = {}
        st.session_state.page = "sales_home"
        st.rerun()

def render_simple_counter(page_key: str, label: str, save_fn, step=1, max_value=None, currency=False):
    require_role("admin", "editor")
    guard_open_day()
    st.title(label)
    state_key = f"counter_{page_key}"
    current = int(st.session_state.get(state_key, 0))
    cols = st.columns([1, 2, 1])
    minus_label = f"- ${step}" if currency else "-"
    plus_label = f"+${step}" if currency else "+"
    if cols[0].button(minus_label, use_container_width=True):
        st.session_state[state_key] = max(0, current - step)
        st.rerun()
    cols[1].text_input("value", value=f"${current}" if currency else str(current), disabled=True, label_visibility="collapsed")
    if cols[2].button(plus_label, use_container_width=True):
        new_value = current + step
        st.session_state[state_key] = min(new_value, max_value) if max_value is not None else new_value
        st.rerun()
    if st.button(t("save"), use_container_width=True):
        current = int(st.session_state.get(state_key, 0))
        if current <= 0:
            st.warning(t("enter_value"))
        else:
            save_fn(current)
            st.session_state[state_key] = 0
            st.session_state.page = "main_menu"
            st.rerun()

def save_customer_count(count: int):
    with closing(get_conn()) as conn:
        conn.execute(
            "INSERT INTO customer_count_entries (business_date, timestamp, count_added, recorded_by, status) VALUES (?, ?, ?, ?, 'Saved')",
            (today_iso(), now_iso(), int(count), current_user()),
        )
        conn.commit()

def save_bathroom(count: int):
    with closing(get_conn()) as conn:
        conn.execute(
            "INSERT INTO bathroom_entries (business_date, timestamp, bathroom_count, sales_amount, recorded_by, status) VALUES (?, ?, ?, ?, ?, 'Saved')",
            (today_iso(), now_iso(), int(count), float(count), current_user()),
        )
        conn.commit()

def save_change_given(amount: int):
    with closing(get_conn()) as conn:
        conn.execute(
            "INSERT INTO change_given_entries (business_date, timestamp, amount, recorded_by, status) VALUES (?, ?, ?, ?, 'Saved')",
            (today_iso(), now_iso(), float(amount), current_user()),
        )
        conn.commit()

def render_void_tools():
    if current_role() not in ["admin", "editor"] or is_day_closed(today_iso()):
        return
    st.divider()
    with st.expander("Void entries on open days"):
        entry_type = st.selectbox("Entry type", list(VOIDABLE_TABLES.keys()))
        table_name, label_column, extra_column = VOIDABLE_TABLES[entry_type]
        with closing(get_conn()) as conn:
            rows = conn.execute(
                f"SELECT id, timestamp, {label_column} as label{', ' + extra_column + ' as extra' if extra_column else ''} FROM {table_name} WHERE business_date = ? AND status = 'Saved' ORDER BY id DESC LIMIT 25",
                (today_iso(),),
            ).fetchall()
            if not rows:
                st.info("No saved entries available.")
                return
            options = {}
            for row in rows:
                text = f"{row['id']} | {fmt_ts(row['timestamp'])} | {row['label']}"
                if extra_column:
                    text += f" | {row['extra']}"
                options[text] = row["id"]
            selected = st.selectbox("Select entry", list(options.keys()))
            reason = st.text_input("Void reason")
            if st.button(t("void"), use_container_width=True):
                conn.execute(
                    f"UPDATE {table_name} SET status = 'Void', voided_by = ?, voided_timestamp = ?, void_reason = ? WHERE id = ?",
                    (current_user(), now_iso(), reason, options[selected]),
                )
                conn.commit()
                st.success(t("entry_voided"))
                st.rerun()

def render_daily_overview():
    st.title(t("daily_overview"))
    totals = summary_totals(today_iso())
    st.subheader(t("summary"))
    st.write(f"{t('product_sales')}: ${totals['product_sales']:.2f}")
    st.write(f"{t('bathroom_sales')}: ${totals['bathroom_sales']:.2f}")
    st.write(f"{t('total_sales')}: ${totals['total_sales']:.2f}")
    st.write(f"{t('customer_count')}: {totals['customer_count']}")
    st.write(f"{t('change_given')}: ${totals['change_given']:.2f}")

    with closing(get_conn()) as conn:
        sections = [
            (t("products_sold_today"), "SELECT timestamp, product_name label, qty, line_total, entered_by actor, status FROM sales_lines WHERE business_date = ? ORDER BY id DESC"),
            (t("customer_count_entries"), "SELECT timestamp, count_added label, NULL qty, NULL line_total, recorded_by actor, status FROM customer_count_entries WHERE business_date = ? ORDER BY id DESC"),
            (t("change_given_entries"), "SELECT timestamp, amount label, NULL qty, NULL line_total, recorded_by actor, status FROM change_given_entries WHERE business_date = ? ORDER BY id DESC"),
            (t("bathroom_entries"), "SELECT timestamp, bathroom_count label, NULL qty, sales_amount line_total, recorded_by actor, status FROM bathroom_entries WHERE business_date = ? ORDER BY id DESC"),
        ]
        for title, sql in sections:
            st.subheader(title)
            for row in conn.execute(sql, (today_iso(),)).fetchall():
                if title == t("products_sold_today"):
                    st.write(f"{fmt_ts(row['timestamp'])} | {row['label']} x{row['qty']} | ${row['line_total']:.2f} | {row['actor']} | {row['status']}")
                elif title == t("change_given_entries"):
                    st.write(f"{fmt_ts(row['timestamp'])} | ${float(row['label']):.2f} | {row['actor']} | {row['status']}")
                elif title == t("bathroom_entries"):
                    st.write(f"{fmt_ts(row['timestamp'])} | {row['label']} | ${float(row['line_total']):.2f} | {row['actor']} | {row['status']}")
                else:
                    st.write(f"{fmt_ts(row['timestamp'])} | +{row['label']} | {row['actor']} | {row['status']}")
    render_void_tools()

def render_purchases_refunds():
    require_role("admin", "editor")
    guard_open_day()
    st.title(t("purchases_refunds"))
    entry_type = st.selectbox(t("type"), [t("purchase"), t("refund")])
    with st.form("purchase_refund_form"):
        if entry_type == t("purchase"):
            category = st.selectbox(t("category"), PURCHASE_CATEGORIES)
            amount = st.number_input(t("amount"), min_value=0.0, format="%.2f")
            description = st.text_input(t("description")) if category == "Other" else ""
            submitted = st.form_submit_button(t("save"), use_container_width=True)
            if submitted:
                st.session_state.pending_purchase = {
                    "category": category,
                    "amount": amount,
                    "description": description,
                }
                st.session_state.page = "purchase_receipt_prompt"
                st.rerun()
        else:
            machine_number = st.number_input(t("machine_number"), min_value=0, step=1)
            customer_name = st.text_input(t("customer_name"))
            customer_phone = st.text_input(t("customer_phone"))
            issue_code = st.text_input(t("issue_code"))
            amount_refunded = st.number_input(t("amount_refunded"), min_value=0.0, format="%.2f")
            issue_description = st.selectbox(t("issue_description"), REFUND_ISSUES)
            submitted = st.form_submit_button(t("save"), use_container_width=True)
            if submitted:
                with closing(get_conn()) as conn:
                    conn.execute(
                        """
                        INSERT INTO purchase_refund_entries (
                            business_date, timestamp, entry_type, machine_number, customer_name,
                            customer_phone, issue_code, amount, issue_description, recorded_by, status
                        ) VALUES (?, ?, 'Refund', ?, ?, ?, ?, ?, ?, ?, 'Saved')
                        """,
                        (today_iso(), now_iso(), int(machine_number), customer_name, customer_phone, issue_code, amount_refunded, issue_description, current_user()),
                    )
                    conn.commit()
                st.session_state.page = "main_menu"
                st.rerun()

def render_purchase_receipt_prompt():
    require_role("admin", "editor")
    guard_open_day()
    st.title(t("add_receipt"))
    cols = st.columns(2)
    if cols[0].button(t("yes"), use_container_width=True):
        st.session_state.page = "purchase_receipt_upload"
        st.rerun()
    if cols[1].button(t("no"), use_container_width=True):
        data = st.session_state.pop("pending_purchase", None)
        if data:
            with closing(get_conn()) as conn:
                conn.execute(
                    "INSERT INTO purchase_refund_entries (business_date, timestamp, entry_type, category, amount, description, recorded_by, status) VALUES (?, ?, 'Purchase', ?, ?, ?, ?, 'Saved')",
                    (today_iso(), now_iso(), data["category"], data["amount"], data["description"], current_user()),
                )
                conn.commit()
        st.session_state.page = "main_menu"
        st.rerun()

def render_purchase_receipt_upload():
    require_role("admin", "editor")
    guard_open_day()
    st.title(t("add_receipt"))
    photo = st.camera_input("Receipt photo")
    if st.button(t("save"), use_container_width=True):
        data = st.session_state.pop("pending_purchase", None)
        if data:
            photo_name = photo.name if photo else None
            photo_bytes = photo.getvalue() if photo else None
            with closing(get_conn()) as conn:
                conn.execute(
                    "INSERT INTO purchase_refund_entries (business_date, timestamp, entry_type, category, amount, description, receipt_image_name, receipt_image_bytes, recorded_by, status) VALUES (?, ?, 'Purchase', ?, ?, ?, ?, ?, ?, 'Saved')",
                    (today_iso(), now_iso(), data["category"], data["amount"], data["description"], photo_name, photo_bytes, current_user()),
                )
                conn.commit()
        st.session_state.page = "main_menu"
        st.rerun()

def render_inventory_received():
    require_role("admin")
    guard_open_day()
    st.title(t("inventory_received"))
    case_cart = st.session_state.setdefault("inventory_cases", {})
    for product in fetch_products(False):
        pid = product["product_id"]
        qty = int(case_cart.get(pid, 0))
        cols = st.columns([4, 1.5, 1, 1.1, 1])
        cols[0].write(product["product_name"])
        cols[1].write(str(product["units_per_case"] or ""))
        if cols[2].button("-", key=f"inv_minus_{pid}"):
            case_cart[pid] = max(0, qty - 1)
            st.rerun()
        cols[3].number_input("cases", min_value=0, value=qty, step=1, key=f"case_display_{pid}", label_visibility="collapsed", disabled=True)
        if cols[4].button("+", key=f"inv_plus_{pid}"):
            case_cart[pid] = qty + 1
            st.rerun()
    if st.button(t("done"), use_container_width=True):
        st.session_state.page = "inventory_received_summary"
        st.rerun()

def render_inventory_received_summary():
    require_role("admin")
    st.title(t("inventory_received"))
    case_cart = st.session_state.get("inventory_cases", {})
    products = {row["product_id"]: row for row in fetch_products(False)}
    total_units = 0
    selected = []
    for pid, cases_received in case_cart.items():
        if cases_received > 0:
            product = products[pid]
            units_per_case = int(product["units_per_case"] or 0)
            units_added = cases_received * units_per_case
            total_units += units_added
            selected.append((product, cases_received, units_per_case, units_added))
            st.write(f"{product['product_name']} | {t('cases_received')}: {cases_received} | {t('units_per_case')}: {units_per_case} | Units Added: {units_added}")
    st.write(f"Total Units Added: {total_units}")
    cols = st.columns(3)
    if cols[0].button(t("confirm_save_receipt"), use_container_width=True):
        receipt_id = str(uuid.uuid4())
        ts = now_iso()
        with closing(get_conn()) as conn:
            for product, cases_received, units_per_case, units_added in selected:
                conn.execute(
                    "INSERT INTO inventory_receipts (receipt_id, business_date, timestamp, product_id, product_name, units_per_case, cases_received, units_added, recorded_by, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'Saved')",
                    (receipt_id, today_iso(), ts, product["product_id"], product["product_name"], units_per_case, int(cases_received), int(units_added), current_user()),
                )
                conn.execute(
                    "UPDATE products SET starting_inventory_units = COALESCE(starting_inventory_units, 0) + ? WHERE product_id = ?",
                    (int(units_added), product["product_id"]),
                )
            conn.commit()
        st.session_state.inventory_cases = {}
        st.session_state.page = "main_menu"
        st.rerun()
    if cols[1].button(t("back_to_edit"), use_container_width=True):
        st.session_state.page = "inventory_received"
        st.rerun()
    if cols[2].button(t("cancel"), use_container_width=True):
        st.session_state.inventory_cases = {}
        st.session_state.page = "main_menu"
        st.rerun()

def render_close_day():
    require_role("admin", "editor")
    st.title(t("close_day"))
    totals = summary_totals(today_iso())
    st.subheader(t("summary"))
    st.write(f"{t('product_sales')}: ${totals['product_sales']:.2f}")
    st.write(f"{t('bathroom_sales')}: ${totals['bathroom_sales']:.2f}")
    st.write(f"{t('total_sales')}: ${totals['total_sales']:.2f}")
    st.write(f"{t('customer_count')}: {totals['customer_count']}")
    st.write(f"{t('change_given')}: ${totals['change_given']:.2f}")
    st.write(f"{t('purchases')}: ${totals['purchases']:.2f}")
    st.write(f"{t('refunds')}: ${totals['refunds']:.2f}")

    st.subheader(t("cash_coin_adjustments"))
    with closing(get_conn()) as conn:
        rows = conn.execute(
            "SELECT * FROM cash_adjustments WHERE business_date = ? AND status != 'Void' ORDER BY id",
            (today_iso(),),
        ).fetchall()
        for row in rows:
            st.write(f"{fmt_ts(row['timestamp'])} | {row['adjustment_type']} | ${row['amount']:.2f} | {row['recorded_by']} | {row['note'] or ''}")

    with st.expander(t("add_adjustment")):
        with st.form("adjustment_form"):
            adjustment_type = st.selectbox("Adjustment Type", ADJUSTMENT_TYPES)
            amount = st.number_input(t("amount"), min_value=0.0, format="%.2f")
            note = st.text_input(t("notes"))
            if st.form_submit_button(t("save"), use_container_width=True):
                with closing(get_conn()) as conn:
                    conn.execute(
                        "INSERT INTO cash_adjustments (business_date, timestamp, adjustment_type, amount, note, recorded_by, status) VALUES (?, ?, ?, ?, ?, ?, 'Saved')",
                        (today_iso(), now_iso(), adjustment_type, amount, note, current_user()),
                    )
                    conn.commit()
                st.rerun()

    starting_cash_default = get_carry_forward_starting_cash(today_iso())
    with st.form("close_day_form"):
        starting_cash = st.number_input(t("starting_cash"), min_value=0.0, value=float(starting_cash_default), format="%.2f")
        money_on_hand = st.number_input(t("money_on_hand"), min_value=0.0, format="%.2f")
        expected_money_on_hand = starting_cash + totals["total_sales"] - totals["change_given"] - totals["refunds"] - totals["purchases"] + totals["net_adjustments"]
        over_short = money_on_hand - expected_money_on_hand
        st.write(f"{t('expected_money_on_hand')}: ${expected_money_on_hand:.2f}")
        st.write(f"{t('over_short')}: ${over_short:.2f}")
        notes = st.text_area(t("notes"))
        if st.form_submit_button(t("confirm_close_day"), use_container_width=True):
            with closing(get_conn()) as conn:
                conn.execute(
                    "INSERT INTO day_close (business_date, closed_timestamp, closed_by, product_sales, bathroom_sales, total_sales, customer_count, change_given, purchases, refunds, starting_cash, money_on_hand, expected_money_on_hand, over_short, notes, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Closed')",
                    (
                        today_iso(), now_iso(), current_user(), totals["product_sales"], totals["bathroom_sales"], totals["total_sales"],
                        totals["customer_count"], totals["change_given"], totals["purchases"], totals["refunds"],
                        float(starting_cash), float(money_on_hand), float(expected_money_on_hand), float(over_short), notes,
                    ),
                )
                conn.commit()
            st.success(t("close_day_saved"))
            st.session_state.page = "main_menu"
            st.rerun()

def render_reports():
    require_role("admin", "viewer")
    st.title(t("reports"))
    selected_day = st.date_input("Date", value=date.today()).isoformat()
    totals = summary_totals(selected_day)
    st.write(totals)
    with closing(get_conn()) as conn:
        closed = conn.execute(
            "SELECT * FROM day_close WHERE business_date = ? ORDER BY id DESC LIMIT 1",
            (selected_day,),
        ).fetchone()
        if closed:
            st.subheader(t("close_day"))
            st.write(dict(closed))

def render_admin():
    require_role("admin")
    st.title(t("admin"))
    tabs = st.tabs(["Products", "Users", "Settings"])
    with tabs[0]:
        with closing(get_conn()) as conn:
            rows = conn.execute("SELECT * FROM products ORDER BY display_order, product_name").fetchall()
        for row in rows:
            st.write(
                f"{row['display_order']} | {row['product_name']} | ${row['unit_sale_price']:.2f} | {t('units_per_case')}: {row['units_per_case']} | {t('inventory_units')}: {row['starting_inventory_units']} | {t('active')}: {row['active']}"
            )
    with tabs[1]:
        with closing(get_conn()) as conn:
            rows = conn.execute("SELECT username, role, active, biometric_enabled FROM users ORDER BY username").fetchall()
        for row in rows:
            st.write(f"{row['username']} | {t('role')}: {row['role']} | {t('active')}: {row['active']} | biometric: {row['biometric_enabled']}")
    with tabs[2]:
        current_cash_default = float(get_setting("starting_cash_default", "0"))
        current_reserve = float(get_setting("starting_rolled_coin_reserve", "0"))
        with st.form("settings_form"):
            starting_cash_default = st.number_input("Starting Cash Default", min_value=0.0, value=current_cash_default, format="%.2f")
            rolled_coin_reserve = st.number_input(t("starting_rolled_coin_reserve"), min_value=0.0, value=current_reserve, format="%.2f")
            if st.form_submit_button(t("save"), use_container_width=True):
                set_setting("starting_cash_default", str(starting_cash_default))
                set_setting("starting_rolled_coin_reserve", str(rolled_coin_reserve))
                st.success(t("save"))

def main():
    st.set_page_config(page_title="EZ Coin Laundry", layout="wide")
    init_db()
    st.session_state.setdefault("lang", "en")
    st.session_state.setdefault("page", "login")

    if not st.session_state.get("authenticated", False):
        render_login()
        return

    page = st.session_state.get("page", "main_menu")
    page_map = {
        "main_menu": render_main_menu,
        "sales_home": render_sales_home,
        "product_entry": render_product_entry,
        "sale_summary": render_sale_summary,
        "customer_count": lambda: render_simple_counter("customer", t("customer_count"), save_customer_count),
        "bathroom": lambda: render_simple_counter("bathroom", t("bathroom"), save_bathroom),
        "change_given": lambda: render_simple_counter("change_given", t("change_given"), save_change_given, step=5, max_value=30, currency=True),
        "daily_overview": render_daily_overview,
        "purchases_refunds": render_purchases_refunds,
        "purchase_receipt_prompt": render_purchase_receipt_prompt,
        "purchase_receipt_upload": render_purchase_receipt_upload,
        "inventory_received": render_inventory_received,
        "inventory_received_summary": render_inventory_received_summary,
        "close_day": render_close_day,
        "reports": render_reports,
        "admin": render_admin,
    }
    page_map.get(page, render_main_menu)()

if __name__ == "__main__":
    main()
