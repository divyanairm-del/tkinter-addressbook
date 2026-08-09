```python
import tkinter as tk
from tkinter import messagebox

contacts = []


def clear_fields():
    entry_name.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    text_address.delete("1.0", tk.END)


def add_contact():
    name = entry_name.get().strip()
    phone = entry_phone.get().strip()
    address = text_address.get("1.0", tk.END).strip()

    if not name or not phone or not address:
        messagebox.showerror("Error", "Please fill in all the fields.")
        return

    contact = {
        "name": name,
        "phone": phone,
        "address": address
    }

    contacts.append(contact)
    listbox.insert(tk.END, name)

    clear_fields()
    messagebox.showinfo("Success", "Contact added successfully.")


def view_contact():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a contact.")
        return

    index = selected[0]
    contact = contacts[index]

    clear_fields()

    entry_name.insert(0, contact["name"])
    entry_phone.insert(0, contact["phone"])
    text_address.insert("1.0", contact["address"])


def update_contact():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a contact.")
        return

    name = entry_name.get().strip()
    phone = entry_phone.get().strip()
    address = text_address.get("1.0", tk.END).strip()

    if not name or not phone or not address:
        messagebox.showerror("Error", "Please fill in all the fields.")
        return

    index = selected[0]

    contacts[index] = {
        "name": name,
        "phone": phone,
        "address": address
    }

    listbox.delete(index)
    listbox.insert(index, name)

    messagebox.showinfo("Updated", "Contact updated successfully.")


def delete_contact():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a contact.")
        return

    index = selected[0]

    confirm = messagebox.askyesno(
        "Delete Contact",
        "Are you sure you want to delete this contact?"
    )

    if confirm:
        contacts.pop(index)
        listbox.delete(index)
        clear_fields()

        messagebox.showinfo("Deleted", "Contact deleted successfully.")


root = tk.Tk()
root.title("Address Book")
root.geometry("650x400")

# Labels
tk.Label(root, text="Name").grid(
    row=0, column=0, padx=10, pady=5, sticky="w"
)

tk.Label(root, text="Phone").grid(
    row=1, column=0, padx=10, pady=5, sticky="w"
)

tk.Label(root, text="Address").grid(
    row=2, column=0, padx=10, pady=5, sticky="nw"
)

# Input fields
entry_name = tk.Entry(root, width=30)
entry_name.grid(row=0, column=1, padx=10, pady=5)

entry_phone = tk.Entry(root, width=30)
entry_phone.grid(row=1, column=1, padx=10, pady=5)

text_address = tk.Text(root, width=25, height=5)
text_address.grid(row=2, column=1, padx=10, pady=5)

# Buttons
tk.Button(
    root,
    text="Add Contact",
    width=15,
    command=add_contact
).grid(row=3, column=0, pady=10)

tk.Button(
    root,
    text="View",
    width=15,
    command=view_contact
).grid(row=3, column=1)

tk.Button(
    root,
    text="Update",
    width=15,
    command=update_contact
).grid(row=4, column=0)

tk.Button(
    root,
    text="Delete",
    width=15,
    command=delete_contact
).grid(row=4, column=1)

# Contact list
listbox = tk.Listbox(root, width=30, height=15)
listbox.grid(
    row=0,
    column=2,
    rowspan=6,
    padx=20,
    pady=10
)

root.mainloop()
```
