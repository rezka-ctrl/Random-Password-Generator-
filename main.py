import tkinter as tk
from tkinter import ttk, messagebox
import datetime

from generator import generate_password
from storage import load_history, save_history


def on_generate():
    """Обработчик кнопки генерации: создаёт пароль и добавляет его в историю."""
    length = length_var.get()
    use_digits = bool(digits_var.get())
    use_letters = bool(letters_var.get())
    use_special = bool(special_var.get())

    try:
        password = generate_password(length, use_digits, use_letters, use_special)
    except ValueError as exc:
        messagebox.showerror("Ошибка ввода", str(exc))
        return

    result_var.set(password)

    record = {
        "password": password,
        "length": length,
        "digits": use_digits,
        "letters": use_letters,
        "special": use_special,
        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    history.append(record)
    save_history(history)
    refresh_table()


def refresh_table():
    """Перерисовывает таблицу истории паролей."""
    for row in tree.get_children():
        tree.delete(row)
    for rec in history:
        tree.insert(
            "",
            tk.END,
            values=(
                rec.get("password", ""),
                rec.get("length", ""),
                "Да" if rec.get("digits") else "Нет",
                "Да" if rec.get("letters") else "Нет",
                "Да" if rec.get("special") else "Нет",
                rec.get("date", ""),
            ),
        )


# ── Главное окно ──────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("860x580")
root.resizable(False, False)

# ── Панель настроек ───────────────────────────────────────────────────────────
frm = tk.LabelFrame(root, text="Настройки пароля", padx=10, pady=8)
frm.pack(fill=tk.X, padx=12, pady=8)

tk.Label(frm, text="Длина пароля:").grid(row=0, column=0, sticky=tk.W)
length_var = tk.IntVar(value=12)
tk.Label(frm, textvariable=length_var, width=3).grid(row=0, column=2, sticky=tk.W)
tk.Scale(
    frm, from_=4, to=64, orient=tk.HORIZONTAL,
    variable=length_var, length=340,
).grid(row=0, column=1, padx=6)

digits_var = tk.IntVar(value=1)
letters_var = tk.IntVar(value=1)
special_var = tk.IntVar(value=0)

tk.Checkbutton(frm, text="Цифры (0–9)", variable=digits_var).grid(
    row=1, column=0, sticky=tk.W, pady=4)
tk.Checkbutton(frm, text="Буквы (a–Z)", variable=letters_var).grid(
    row=1, column=1, sticky=tk.W)
tk.Checkbutton(frm, text="Спецсимволы (!@#…)", variable=special_var).grid(
    row=1, column=2, sticky=tk.W)

tk.Button(
    frm, text="⚙  Сгенерировать пароль", command=on_generate,
    bg="#4CAF50", fg="white", padx=14, pady=5,
).grid(row=2, column=0, columnspan=3, pady=8)

# ── Результат ─────────────────────────────────────────────────────────────────
res_frm = tk.Frame(root, padx=12)
res_frm.pack(fill=tk.X)
tk.Label(res_frm, text="Пароль:").pack(side=tk.LEFT)
result_var = tk.StringVar()
tk.Entry(
    res_frm, textvariable=result_var, width=56,
    font=("Courier", 12), state="readonly",
).pack(side=tk.LEFT, padx=6)

# ── Таблица истории ───────────────────────────────────────────────────────────
tbl_frm = tk.LabelFrame(root, text="История паролей", padx=8, pady=6)
tbl_frm.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)

columns = ("Пароль", "Длина", "Цифры", "Буквы", "Спецсимволы", "Дата")
tree = ttk.Treeview(tbl_frm, columns=columns, show="headings", height=12)
for col, w in zip(columns, [220, 60, 60, 60, 100, 160]):
    tree.heading(col, text=col)
    tree.column(col, width=w, anchor=tk.CENTER)

sb = ttk.Scrollbar(tbl_frm, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscrollcommand=sb.set)
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
sb.pack(side=tk.RIGHT, fill=tk.Y)

# ── Загрузка сохранённой истории ──────────────────────────────────────────────
history = load_history()
refresh_table()

root.mainloop()
