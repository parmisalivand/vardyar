
import sqlite3
import tkinter as tk
from tkinter import ttk

DATABASE_NAME = "vardyar.db"


def connect_db():
    return sqlite3.connect(DATABASE_NAME)


def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS missing_persons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            age INTEGER,
            last_seen_location TEXT,
            missing_date TEXT,
            description TEXT
        )
    """)

    connection.commit()
    connection.close()


def add_missing_person(full_name, age, last_seen_location, missing_date, description):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO missing_persons
        (full_name, age, last_seen_location, missing_date, description)
        VALUES (?, ?, ?, ?, ?)
    """, (full_name, age, last_seen_location, missing_date, description))

    connection.commit()
    connection.close()

    print("Report added successfully!")


def get_all_missing_persons():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM missing_persons")

    persons = cursor.fetchall()

    connection.close()

    return persons

def get_missing_person_by_id(person_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM missing_persons
        WHERE id = ?
    """, (person_id,))

    person = cursor.fetchone()

    connection.close()

    return person


def update_missing_person(person_id, full_name, age, last_seen_location, missing_date, description):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE missing_persons
        SET full_name = ?,
            age = ?,
            last_seen_location = ?,
            missing_date = ?,
            description = ?
        WHERE id = ?
    """, (full_name, age, last_seen_location, missing_date, description, person_id))

    connection.commit()
    updated = cursor.rowcount

    connection.close()

    return updated > 0


def delete_missing_person(person_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM missing_persons
        WHERE id = ?
    """, (person_id,))

    connection.commit()
    deleted = cursor.rowcount

    connection.close()

    return deleted > 0



def main():
    root = tk.Tk()
    root.title("وردیار | سامانه اطلاعات افراد گمشده")
    root.geometry("1100x700")
    root.minsize(900, 600)
    root.configure(bg="#EEF6FC")

    # رنگ‌بندی
    BG = "#EEF6FC"
    WHITE = "#FFFFFF"
    BLUE = "#3977B8"
    DARK = "#193653"
    LIGHT_BLUE = "#DCECF9"
    GRAY = "#71869A"

    FONT = "Vazirmatn"

    # سربرگ
    header = tk.Frame(root, bg=WHITE, height=90)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="وردیار",
        font=(FONT, 26, "bold"),
        bg=WHITE,
        fg=BLUE
    ).pack(side="right", padx=35, pady=20)

    tk.Label(
        header,
        text="سامانه مدیریت و جست‌وجوی افراد گمشده",
        font=(FONT, 12),
        bg=WHITE,
        fg=GRAY
    ).pack(side="right", padx=10)

    #صفحه اسکرول پذیر

main_container=tk.Frame(root,bg=BG)
main_container.pack(fill='both',expand=True)

canvas=tk.Canvas(
    main_container,
    bg=BG,
    highlightthickness=0

)
canvas.pack(side='left',fill='both',expend=True)

scrollbar=ttk.Scroller(
    main_container,
    orient='vertical',
    command=canvas.yview
)
scroller.pack(side='right',fill=y)

canvas.configure(yscrollcomand=scrollbar.set)

#محتوای داخل صفحه
content=tk.Frame(canvas,bg=BG)

content_window=canvas.create_window(
    (0,0),
    window.content,
    anchor='nw'
)

def update_scroll_region(event):
    canvas_configure(scrollregion=canvas.bbox('all'))

def update_content_width(event):
    canvas_itemconfigure(
        content_window,
        width=event.width
    )

content.bind('<Configure>',update_scroll_region)
canvas.bind('<Configure>',update_content_width)

#اسکرول کردن با چرخ موس

def on_mousewheel(event):
    canvas.yview_Scroll(
        int(-event.delta/120),
        'units'
    )

canvas.bind_all('<mousewheel>', n_mousewheel)


tk.Label(
    content,
    text="به وردیار خوش آمدید",
    font=(FONT, 23, "bold"),
    bg=BG,
    fg=DARK
).pack(anchor="e", pady=(10, 5))

tk.Label(
        content,
        text="مدیریت و جست‌وجوی گزارش‌های افراد گمشده",
        font=(FONT, 12),
        bg=BG,
        fg=GRAY
    ).pack(anchor="e", pady=(0, 25))

    # کارت‌های آمار
stats = tk.Frame(content, bg=BG)
stats.pack(fill="x", pady=10)

total = len(get_all_missing_persons())

cards = [
        ("تعداد کل گزارش‌ها", str(total)),
        ("وضعیت سامانه", "فعال"),
        ("وضعیت پایگاه داده", "متصل")
    ]

for title, value in cards:
    card = tk.Frame(
        stats,
        bg=WHITE,
        padx=25,
        pady=22,
        highlightbackground=LIGHT_BLUE,
        highlightthickness=1
     )

    card.pack(
        side="right",
        fill="both",
            expand=True,
            padx=8
        )

    tk.Label(
        card,
        text=title,
        font=(FONT, 11),
        bg=WHITE,
        fg=GRAY
    ).pack(anchor="e")

    tk.Label(
        card,
        text=value,
        font=(FONT, 19, "bold"),
        bg=WHITE,
        fg=BLUE
    ).pack(anchor="e", pady=(12, 0))

    # بخش دسترسی سریع
    actions = tk.Frame(content, bg=BG)
    actions.pack(fill="x", pady=35)

    tk.Label(
        actions,
        text="دسترسی سریع",
        font=(FONT, 17, "bold"),
        bg=BG,
        fg=DARK
    ).pack(anchor="e", pady=(0, 18))

    buttons = [
        "ثبت گزارش فرد گمشده",
        "جست‌وجوی افراد",
        "مشاهده تمام گزارش‌ها"
    ]

    for button_text in buttons:
        tk.Button(
            actions,
            text=button_text,
            font=(FONT, 12, "bold"),
            bg=BLUE,
            fg=WHITE,
            activebackground=DARK,
            activeforeground=WHITE,
            relief="flat",
            height=2,
            cursor="hand2"
        ).pack(fill="x", pady=7)

    root.mainloop()
    
    main()