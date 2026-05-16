import tkinter as tk
from tkinter import ttk, messagebox

# =========================
# DATA
# =========================
students = []

# =========================
# APP
# =========================
root = tk.Tk()
root.title("Student Record System")
root.geometry("900x650")
root.configure(bg="#e6e6e6")

# =========================
# HEADER
# =========================
tk.Label(
    root,
    text="Student Record System",
    font=("Arial", 24, "bold"),
    bg="#d9d9d9"
).pack(fill="x")

# =========================
# CONTAINER
# =========================
container = tk.Frame(root, bg="#e6e6e6")
container.pack(fill="both", expand=True)

frames = {}

# =========================
# SHOW FRAME
# =========================
def show_frame(name):
    frames[name].tkraise()

    if name == "list":
        refresh_list()

    elif name == "update":
        refresh_update()

    elif name == "delete":
        refresh_delete()

# =====================================================
# MAIN MENU
# =====================================================
main = tk.Frame(container, bg="#e6e6e6")
frames["main"] = main
main.place(relwidth=1, relheight=1)

buttons = [
    ("Add Student", "add"),
    ("Add Subject", "subject"),
    ("Students List", "list"),
    ("Result", "result"),
    ("Update Student", "update"),
    ("Delete Student", "delete")
]

for text, page in buttons:
    tk.Button(
        main,
        text=text,
        width=20,
        height=2,
        command=lambda p=page: show_frame(p)
    ).pack(pady=10)

# =====================================================
# ADD STUDENT
# =====================================================
add = tk.Frame(container, bg="#e6e6e6")
frames["add"] = add
add.place(relwidth=1, relheight=1)

name_e = tk.Entry(add)
id_e = tk.Entry(add)
course_e = tk.Entry(add)

for label, entry in [
    ("Name", name_e),
    ("ID", id_e),
    ("Course", course_e)
]:
    tk.Label(add, text=label).pack()
    entry.pack()

def add_student():

    if name_e.get() and id_e.get() and course_e.get():

        students.append({
            "name": name_e.get(),
            "id": id_e.get(),
            "course": course_e.get(),
            "subjects": []
        })

        messagebox.showinfo(
            "Success",
            "Student Added Successfully"
        )

        name_e.delete(0, tk.END)
        id_e.delete(0, tk.END)
        course_e.delete(0, tk.END)

    else:
        messagebox.showerror(
            "Error",
            "Fill all fields"
        )

tk.Button(
    add,
    text="Add",
    command=add_student
).pack(pady=5)

tk.Button(
    add,
    text="Main Menu",
    command=lambda: show_frame("main")
).pack()

# =====================================================
# ADD SUBJECT
# =====================================================
subject = tk.Frame(container, bg="#e6e6e6")
frames["subject"] = subject
subject.place(relwidth=1, relheight=1)

idx_e = tk.Entry(subject)
sub_e = tk.Entry(subject)
grade_e = tk.Entry(subject)

for label, entry in [
    ("Student Index", idx_e),
    ("Subject", sub_e),
    ("Grade", grade_e)
]:
    tk.Label(subject, text=label).pack()
    entry.pack()

tk.Label(subject, text="Subjects").pack()

sub_table = ttk.Treeview(
    subject,
    columns=("Subject", "Grade"),
    show="headings",
    height=5
)

sub_table.heading("Subject", text="Subject")
sub_table.heading("Grade", text="Grade")

sub_table.pack(pady=5)

def update_subjects(index):

    for row in sub_table.get_children():
        sub_table.delete(row)

    if 0 <= index < len(students):

        for sub, grade in students[index]["subjects"]:
            sub_table.insert(
                "",
                "end",
                values=(sub, grade)
            )

def on_index_change(event=None):

    value = idx_e.get().strip()

    if value.isdigit():

        real_index = int(value) - 1
        update_subjects(real_index)

    else:
        update_subjects(-1)

idx_e.bind("<KeyRelease>", on_index_change)

def add_subject():

    try:
        index = int(idx_e.get()) - 1

        if 0 <= index < len(students):

            students[index]["subjects"].append(
                (
                    sub_e.get(),
                    float(grade_e.get())
                )
            )

            update_subjects(index)

            sub_e.delete(0, tk.END)
            grade_e.delete(0, tk.END)

        else:
            messagebox.showerror(
                "Error",
                "Invalid Student Index"
            )

    except:
        messagebox.showerror(
            "Error",
            "Enter valid data"
        )

tk.Button(
    subject,
    text="Add Subject",
    command=add_subject
).pack(pady=5)

tk.Button(
    subject,
    text="Main Menu",
    command=lambda: show_frame("main")
).pack()

# =====================================================
# STUDENT LIST
# =====================================================
list_f = tk.Frame(container, bg="#e6e6e6")
frames["list"] = list_f
list_f.place(relwidth=1, relheight=1)

phone_list = tk.Frame(list_f, bg="white", bd=2, relief="ridge")
phone_list.place(relx=0.5, rely=0.5, anchor="center", width=550, height=450)

tk.Label(
    phone_list,
    text="Student List",
    bg="white",
    font=("Arial", 12, "bold")
).pack(pady=5)

table = ttk.Treeview(
    phone_list,
    columns=("Index", "ID", "Course", "Name", "GWA", "Status"),
    show="headings",
    height=10
)

for col in ("Index", "ID", "Course", "Name", "GWA", "Status"):
    table.heading(col, text=col)
    table.column(col, width=80)

table.pack(pady=10)

def refresh_list():

    for row in table.get_children():
        table.delete(row)

    for i, s in enumerate(students, start=1):

        gwa = ""
        status = ""

        if s["subjects"]:

            average = sum(g for _, g in s['subjects']) / len(s['subjects'])
            gwa = f"{average:.2f}"

            if 1.00 <= average <= 3.00:
                status = "PASS"
            else:
                status = "FAIL"

        table.insert(
            "",
            "end",
            values=(
                i,
                s["id"],
                s["course"],
                s["name"],
                gwa,
                status
            )
        )

tk.Button(
    phone_list,
    text="Main Menu",
    width=15,
    command=lambda: show_frame("main")
).pack(pady=10)

# =====================================================
# RESULT SCREEN
# =====================================================
result = tk.Frame(container, bg="#e6e6e6")
frames["result"] = result
result.place(relwidth=1, relheight=1)

phone_result = tk.Frame(result, bg="white", bd=2, relief="ridge")
phone_result.place(relx=0.5, rely=0.5, anchor="center", width=400, height=500)

tk.Label(
    phone_result,
    text="Result",
    bg="white",
    font=("Arial", 12, "bold")
).pack(pady=5)

tk.Label(phone_result, text="Student Index", bg="white").pack()

result_index = tk.Entry(phone_result)
result_index.pack()

result_table = ttk.Treeview(
    phone_result,
    columns=("Subject", "Grade"),
    show="headings",
    height=6
)

result_table.heading("Subject", text="Subject")
result_table.heading("Grade", text="Grade")

result_table.pack(pady=10)

avg_label = tk.Label(
    phone_result,
    text="Average: ",
    bg="white",
    font=("Arial", 11, "bold")
)
avg_label.pack(pady=10)

def show_result():

    for row in result_table.get_children():
        result_table.delete(row)

    try:
        index = int(result_index.get()) - 1

        if 0 <= index < len(students):

            grades = []

            for sub, grade in students[index]["subjects"]:

                result_table.insert(
                    "",
                    "end",
                    values=(sub, grade)
                )

                grades.append(grade)

            if grades:

                average = sum(grades) / len(grades)

                # PASS OR FAIL
                if 1.00 <= average <= 3.00:
                    status = "PASS"
                else:
                    status = "FAIL"

                avg_label.config(
                    text=f"Average: {average:.2f} | {status}"
                )

            else:
                avg_label.config(
                    text="Average: No grades"
                )

        else:
            messagebox.showerror(
                "Error",
                "Invalid Student Index"
            )

    except:
        messagebox.showerror(
            "Error",
            "Invalid Student Index"
        )

tk.Button(
    phone_result,
    text="Show Result",
    command=show_result
).pack(pady=5)

tk.Button(
    phone_result,
    text="Main Menu",
    width=15,
    command=lambda: show_frame("main")
).pack(pady=10)

# =====================================================
# UPDATE STUDENT
# =====================================================
update = tk.Frame(container, bg="#e6e6e6")
frames["update"] = update
update.place(relwidth=1, relheight=1)

phone_update = tk.Frame(update, bg="white", bd=2, relief="ridge")
phone_update.place(relx=0.5, rely=0.5, anchor="center", width=350, height=500)

tk.Label(
    phone_update,
    text="Update Student",
    bg="white",
    font=("Arial", 12, "bold")
).pack(pady=5)

upd_table = ttk.Treeview(
    phone_update,
    columns=("ID", "Course", "Name", "GWA"),
    show="headings",
    height=5
)

for col in ("ID", "Course", "Name", "GWA"):
    upd_table.heading(col, text=col)
    upd_table.column(col, width=70)

upd_table.pack(pady=5)

u_name = tk.Entry(phone_update)
u_id = tk.Entry(phone_update)
u_course = tk.Entry(phone_update)

for label, entry in [
    ("Name", u_name),
    ("ID", u_id),
    ("Course", u_course)
]:
    tk.Label(phone_update, text=label, bg="white").pack()
    entry.pack()

def refresh_update():

    for row in upd_table.get_children():
        upd_table.delete(row)

    for s in students:

        gwa = ""

        if s["subjects"]:
            gwa = f"{sum(g for _, g in s['subjects']) / len(s['subjects']):.2f}"

        upd_table.insert(
            "",
            "end",
            values=(
                s["id"],
                s["course"],
                s["name"],
                gwa
            )
        )

def load_update(event=None):

    selected = upd_table.selection()

    if selected:

        values = upd_table.item(selected[0], "values")

        u_name.delete(0, tk.END)
        u_id.delete(0, tk.END)
        u_course.delete(0, tk.END)

        u_name.insert(0, values[2])
        u_id.insert(0, values[0])
        u_course.insert(0, values[1])

upd_table.bind("<<TreeviewSelect>>", load_update)

def do_update():

    selected = upd_table.selection()

    if selected:

        values = upd_table.item(selected[0], "values")

        for s in students:

            if s["id"] == values[0]:

                s["name"] = u_name.get()
                s["id"] = u_id.get()
                s["course"] = u_course.get()

                break

        refresh_update()

tk.Label(
    phone_update,
    text="Are you sure you want to update?",
    bg="white"
).pack()

btn_frame_u = tk.Frame(phone_update, bg="white")
btn_frame_u.pack()

tk.Button(
    btn_frame_u,
    text="yes",
    width=5,
    command=do_update
).pack(side="left", padx=5)

tk.Button(
    btn_frame_u,
    text="no",
    width=5,
    command=lambda: show_frame("main")
).pack(side="left", padx=5)

tk.Button(
    phone_update,
    text="Main Menu",
    width=15,
    command=lambda: show_frame("main")
).pack(pady=10)

# =====================================================
# DELETE STUDENT
# =====================================================
delete = tk.Frame(container, bg="#e6e6e6")
frames["delete"] = delete
delete.place(relwidth=1, relheight=1)

phone_delete = tk.Frame(delete, bg="white", bd=2, relief="ridge")
phone_delete.place(relx=0.5, rely=0.5, anchor="center", width=350, height=450)

tk.Label(
    phone_delete,
    text="Delete Student",
    bg="white",
    font=("Arial", 12, "bold")
).pack(pady=5)

del_table = ttk.Treeview(
    phone_delete,
    columns=("ID", "Course", "Name", "GWA"),
    show="headings",
    height=5
)

for col in ("ID", "Course", "Name", "GWA"):
    del_table.heading(col, text=col)
    del_table.column(col, width=70)

del_table.pack(pady=5)

def refresh_delete():

    for row in del_table.get_children():
        del_table.delete(row)

    for s in students:

        gwa = ""

        if s["subjects"]:
            gwa = f"{sum(g for _, g in s['subjects']) / len(s['subjects']):.2f}"

        del_table.insert(
            "",
            "end",
            values=(
                s["id"],
                s["course"],
                s["name"],
                gwa
            )
        )

def do_delete():

    selected = del_table.selection()

    if selected:

        values = del_table.item(selected[0], "values")

        for i, s in enumerate(students):

            if s["id"] == values[0]:

                students.pop(i)
                break

        refresh_delete()

tk.Label(
    phone_delete,
    text="Are you sure you want to delete?",
    bg="white"
).pack()

btn_frame_d = tk.Frame(phone_delete, bg="white")
btn_frame_d.pack()

tk.Button(
    btn_frame_d,
    text="yes",
    width=5,
    command=do_delete
).pack(side="left", padx=5)

tk.Button(
    btn_frame_d,
    text="no",
    width=5,
    command=lambda: show_frame("main")
).pack(side="left", padx=5)

tk.Button(
    phone_delete,
    text="Main Menu",
    width=15,
    command=lambda: show_frame("main")
).pack(pady=10)

# =====================================================
# START
# =====================================================
show_frame("main")
root.mainloop()