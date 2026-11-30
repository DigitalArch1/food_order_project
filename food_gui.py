import os
import subprocess
import tkinter as tk
from tkinter import messagebox

from order_machine import (TAX_RATE, calculate_subtotal, format_price, menu,
                           parse_whole_number, save_order)

IMAGE_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")

# Your original .jpeg filenames
IMAGE_FILES = {
    1: "burger.jpeg",
    2: "pizza.jpeg",
    3: "spagetthi.jpeg",
    4: "wrap.jpeg",
    5: "fries.jpeg",
    6: "onions.jpeg",
    7: "soda.jpeg",
    8: "lemonade.jpeg",
    9: "icecream.jpeg",
    10: "brownie.jpeg",
}


def ensure_png_versions():
    """Automatically converts your .jpeg files to .png in the background

    using macOS's built-in tool so Tkinter can read them with zero installs!
    """
    for item_number, filename in IMAGE_FILES.items():
        jpeg_path = os.path.join(IMAGE_FOLDER, filename)
        png_filename = filename.replace(".jpeg", ".png")
        png_path = os.path.join(IMAGE_FOLDER, png_filename)

        # If the jpeg exists but the png doesn't yet, convert it automatically
        if os.path.exists(jpeg_path) and not os.path.exists(png_path):
            try:
                subprocess.run(
                    ["sips", "-s", "format", "png", jpeg_path, "--out", png_path],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                )
            except Exception:
                pass


def load_image(item_number):
    filename = IMAGE_FILES.get(item_number)
    if not filename:
        return None
    
    # Try loading the automatically generated .png version first
    png_filename = filename.replace(".jpeg", ".png")
    path = os.path.join(IMAGE_FOLDER, png_filename)
    
    if not os.path.exists(path):
        path = os.path.join(IMAGE_FOLDER, filename)
        if not os.path.exists(path):
            return None

    try:
        return tk.PhotoImage(file=path)
    except tk.TclError:
        return None


class FoodOrderWindow:
    def __init__(self, window):
        # Automatically prepare images on startup
        ensure_png_versions()

        self.item_numbers = list(menu)
        self.position = 0
        self.cart = {}
        self.cart_rows = []
        self.photo = None

        tk.Label(window, text="PYTHON DINER", font=("Arial", 18, "bold")).pack(pady=(10, 0))
        main_area = tk.Frame(window)
        main_area.pack(padx=10, pady=10)
        item_panel = tk.Frame(main_area)
        item_panel.pack(side="left", padx=(0, 15))
        cart_panel = tk.Frame(main_area)
        cart_panel.pack(side="left", anchor="n")

        self.build_item_panel(item_panel)
        self.build_cart_panel(cart_panel)
        self.show_item()
        self.refresh_cart()

    def build_item_panel(self, parent):
        picture_frame = tk.Frame(parent, width=320, height=320)
        picture_frame.pack_propagate(False)
        picture_frame.pack()
        self.image_label = tk.Label(picture_frame)
        self.image_label.pack(expand=True)

        self.name_label = tk.Label(parent, font=("Arial", 16, "bold"))
        self.name_label.pack(pady=(10, 0))
        self.price_label = tk.Label(parent)
        self.price_label.pack()

        buttons = tk.Frame(parent)
        buttons.pack(pady=10)
        tk.Button(buttons, text="< Previous", command=self.previous_item).pack(side="left", padx=5)
        tk.Button(buttons, text="Add to cart", command=self.add_to_cart).pack(side="left", padx=5)
        tk.Button(buttons, text="Next >", command=self.next_item).pack(side="left", padx=5)

    def build_cart_panel(self, parent):
        tk.Label(parent, text="Your cart", font=("Arial", 14, "bold")).pack()
        self.cart_list = tk.Listbox(parent, width=34, height=12)
        self.cart_list.pack(pady=5)
        tk.Button(parent, text="Remove selected", command=self.remove_selected).pack()
        self.subtotal_label = tk.Label(parent)
        self.subtotal_label.pack(pady=5)

        form = tk.Frame(parent)
        form.pack(pady=5)
        tk.Label(form, text="Name:").grid(row=0, column=0, sticky="e")
        self.name_entry = tk.Entry(form, width=18)
        self.name_entry.grid(row=0, column=1, pady=2)
        tk.Label(form, text="Tip %:").grid(row=1, column=0, sticky="e")
        self.tip_entry = tk.Entry(form, width=18)
        self.tip_entry.insert(0, "0")
        self.tip_entry.grid(row=1, column=1, pady=2)

        tk.Button(parent, text="Checkout", command=self.checkout_clicked).pack(pady=5)

    def show_item(self):
        item_number = self.item_numbers[self.position]
        item = menu[item_number]
        self.name_label.config(text=f"{item_number}. {item['name']}")
        self.price_label.config(text=f"{format_price(item['price'])}  ({item['type']})")

        photo = load_image(item_number)
        if photo is None:
            self.image_label.config(image="", text="No image yet")
        else:
            self.image_label.config(image=photo, text="")
        self.photo = photo

    def next_item(self):
        self.position = (self.position + 1) % len(self.item_numbers)
        self.show_item()

    def previous_item(self):
        self.position = (self.position - 1) % len(self.item_numbers)
        self.show_item()

    def add_to_cart(self):
        item_number = self.item_numbers[self.position]
        self.cart[item_number] = self.cart.get(item_number, 0) + 1
        self.refresh_cart()

    def remove_selected(self):
        selected = self.cart_list.curselection()
        if not selected:
            messagebox.showinfo("Remove", "Click an item in the cart first.")
            return
        del self.cart[self.cart_rows[selected[0]]]
        self.refresh_cart()

    def refresh_cart(self):
        self.cart_list.delete(0, tk.END)
        self.cart_rows = []
        for item_number, quantity in self.cart.items():
            line_cost = menu[item_number]["price"] * quantity
            self.cart_list.insert(tk.END, f"{quantity} x {menu[item_number]['name']} - {format_price(line_cost)}")
            self.cart_rows.append(item_number)
        self.subtotal_label.config(text=f"Subtotal: {format_price(calculate_subtotal(self.cart))}")

    def checkout_clicked(self):
        if not self.cart:
            messagebox.showinfo("Checkout", "Your cart is empty.")
            return

        tip_percent = parse_whole_number(self.tip_entry.get())
        if tip_percent is None:
            messagebox.showwarning("Tip", "Tip must be a whole number like 0, 10 or 15.")
            return

        customer_name = self.name_entry.get().strip()
        if customer_name == "":
            customer_name = "Guest"

        subtotal = calculate_subtotal(self.cart)
        tax = subtotal * TAX_RATE
        tip = subtotal * tip_percent / 100
        total = subtotal + tax + tip

        save_order(customer_name, self.cart, total)
        messagebox.showinfo(
            "Order placed",
            f"Thanks {customer_name}!\n\n"
            f"Subtotal: {format_price(subtotal)}\n"
            f"Tax: {format_price(tax)}\n"
            f"Tip: {format_price(tip)}\n"
            f"TOTAL: {format_price(total)}",
        )
        self.cart = {}
        self.refresh_cart()


def main():
    window = tk.Tk()
    window.title("Python Diner")
    FoodOrderWindow(window)
    window.mainloop()


if __name__ == "__main__":
    main()