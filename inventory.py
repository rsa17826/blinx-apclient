#!/usr/bin/env python
import sys, os, threading

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from fastmem import FastMemWriter

SWEEPER_UNLOCKED = {
  "t1": True,
  "t2": False,
  "t3": False,
  "sand": False,
  "flame": False,
  "water": False,
}
TRASH_UNLOCKED = {
  "4d": False,
  "4f": False,
  "54": False,
}
TIME_UNLOCKED = {
  "02": False,
  "03": False,
  "04": False,
  "05": False,
  "06": False,
}


_reload_requested = threading.Event()


def reload():
  """Rebuild the image pickers. Safe to call from any thread, before or after main() starts."""
  _reload_requested.set()


import json

I = {}
if os.path.isfile("inventory.json"):
  with open("inventory.json", "r") as f:
    I = json.load(f)


def update(trash=None, time=None, sweeper=None, outfit=None) -> None:
  mem = FastMemWriter()
  try:
    if trash is not None:
      I["trash"] = trash
      max_trash = int.from_bytes(mem.read(0x9E3710, 1))
      if len(trash) > max_trash:
        raise ValueError(f"Trash list is limited to {max_trash} items.")

      mem.write(0x009E374D, (len(trash)).to_bytes(2, byteorder="little"))
      for i, value in enumerate(trash[::-1], start=1):
        mem.write(0x009E374D + i, bytes([value]))


    if time is not None:
      I["time"] = time
      max_time = int.from_bytes(mem.read(0x9E3712, 1))
      if len(time) > max_time:
        raise ValueError(f"Time list is limited to {max_time} items.")

      mem.write(0x009E373C, len(time).to_bytes(2, byteorder="little"))
      for i, value in enumerate(time, start=1):
        mem.write(0x009E3728 + ((i - 1) * 2), bytes([value, 0x0A]))


    if outfit is not None:
      # I["outfit"] = outfit
      mem.write(0x9E3714, bytes.fromhex(outfit))

    if sweeper is not None:
      # I["sweeper"] = sweeper
      mem.write(0x9E374C, bytes.fromhex(sweeper))


  finally:
    mem.close()
    with open("inventory.json", "w") as f:
      json.dump(I, f)



def main():
  import os

  import tkinter as tk
  from tkinter import ttk
  from PIL import Image, ImageTk, ImageOps

  BASE_DIR = os.path.dirname(os.path.abspath(__file__))
  INVENTORY_DIR = os.path.join(BASE_DIR, "inventory")
  THUMB_SIZE = (96, 72)

  photos = {} # Keep references so Tkinter does not discard the images.

  def image_records(category):
    """Find PNGs recursively; return (display name, path, unlocked)."""
    base = os.path.join(INVENTORY_DIR, category)
    records = []

    for folder, _, filenames in os.walk(base):
      for filename in filenames:
        if not filename.lower().endswith(".png"):
          continue

        path = os.path.join(folder, filename)
        stem = os.path.splitext(filename)[0]
        relative_folder = os.path.relpath(folder, base)

        if category == "sweeper":
          unlocked = SWEEPER_UNLOCKED.get(relative_folder, False)
          label = f"{relative_folder}/{stem}"
        elif category == "time":
          unlocked = TIME_UNLOCKED.get(stem, False)
          label = stem
        elif category == "trash":
          unlocked = TRASH_UNLOCKED.get(stem, False)
          label = stem
        else:
          unlocked = True
          label = stem

        records.append((label, path, unlocked))


    return sorted(records, key=lambda item: item[0].lower())

  def make_thumbnail(path, unlocked):
    image = Image.open(path).convert("RGBA")
    image.thumbnail(THUMB_SIZE)

    if not unlocked:
      image = ImageOps.grayscale(image).convert("RGBA")

    return ImageTk.PhotoImage(image)

  def byte_value(value):
    number = int(value, 16)
    if not 0 <= number <= 0xFF:
      raise ValueError(f"{value!r} is not a single byte")

    return number

  def add_to_ordered_list(listbox, value):
    # Inserts at the selected position, or appends if nothing is selected.
    selected = listbox.curselection()
    index = selected[0] if selected else tk.END
    listbox.insert(index, value)

  def move_item(listbox, offset):
    selected = listbox.curselection()
    if not selected:
      return

    old_index = selected[0]
    new_index = old_index + offset
    if not 0 <= new_index < listbox.size():
      return

    value = listbox.get(old_index)
    listbox.delete(old_index)
    listbox.insert(new_index, value)
    listbox.selection_set(new_index)
    listbox.activate(new_index)

  def remove_item(listbox):
    selected = listbox.curselection()
    if selected:
      listbox.delete(selected[0])


  def populate_image_picker(parent, records, on_add, columns=4):
    """Build a grid of clickable image tiles."""
    frame = ttk.Frame(parent)

    for index, (label, path, unlocked) in enumerate(records):
      photo = make_thumbnail(path, unlocked)
      photos[path] = photo

      tile = ttk.Frame(frame, padding=4)
      tile.grid(row=index // columns, column=index % columns, padx=3, pady=3)

      image_label = tk.Label(tile, image=photo, cursor="hand2")
      image_label.pack()
      text_label = tk.Label(
        tile,
        text=label,
        fg="black" if unlocked else "grey",
        cursor="hand2",
      )
      text_label.pack()

      # Capture this record's values for the click handler.
      callback = lambda value=label, enabled=unlocked: on_add(value) if enabled else None
      image_label.bind("<Button-1>", lambda _event, cb=callback: cb())
      text_label.bind("<Button-1>", lambda _event, cb=callback: cb())

    return frame

  def get_limit(address):
    mem = FastMemWriter()
    try:
      return int.from_bytes(mem.read(address, 1))

    finally:
      mem.close()


  def update_trash():
    values = [byte_value(v) for v in trash_list.get(0, tk.END)]
    limit = get_limit(0x9E3710)
    if len(values) > limit:
      raise ValueError(f"Trash list is limited to {limit} items.")

    update(trash=values)

  def update_time():
    values = [byte_value(v) for v in time_list.get(0, tk.END)]
    limit = get_limit(0x9E3712)
    if len(values) > limit:
      raise ValueError(f"Time list is limited to {limit} items.")

    update(time=values)

  def on_trash_add(value):
    limit = get_limit(0x9E3710)
    if trash_list.size() >= limit:
      status_var.set(f"Trash list is full (limit: {limit}).")
      return

    add_to_ordered_list(trash_list, value)
    update_trash()

  def on_time_add(value):
    limit = get_limit(0x9E3712)
    if time_list.size() >= limit:
      status_var.set(f"Time list is full (limit: {limit}).")
      return

    add_to_ordered_list(time_list, value)
    update_time()

  def on_trash_move(offset):
    move_item(trash_list, offset)
    update_trash()

  def on_time_move(offset):
    move_item(time_list, offset)
    update_time()

  def on_trash_remove():
    remove_item(trash_list)
    update_trash()

  def on_time_remove():
    remove_item(time_list)
    update_time()

  def on_trash_clear():
    trash_list.delete(0, tk.END)
    update_trash()

  def on_time_clear():
    time_list.delete(0, tk.END)
    update_time()

  def remove_clicked(event, remove_selected):
    listbox = event.widget
    index = listbox.nearest(event.y)
    bbox = listbox.bbox(index)
    # nearest() returns the last row for clicks below the items, so check the click is on the row.
    if bbox is None or not bbox[1] <= event.y < bbox[1] + bbox[3]:
      return

    listbox.selection_clear(0, tk.END)
    listbox.selection_set(index)
    remove_selected()

  def choose_sweeper(label):
    sweeper_var.set(label)
    selected_sweeper.config(text=f"Selected: {label}")
    update(sweeper=label.rsplit("/", 1)[-1])

  def choose_outfit(label):
    outfit_var.set(label)
    selected_outfit.config(text=f"Selected: {label}")
    update(outfit=label)

  root = tk.Tk()
  root.configure(bg="#202124")

  style = ttk.Style(root)
  style.theme_use("clam")
  style.configure(".", background="#202124", foreground="#eeeeee")
  style.configure("TFrame", background="#202124")
  style.configure("TLabel", background="#202124", foreground="#eeeeee")
  style.configure("TButton", background="#3c4043", foreground="#eeeeee")
  _ = style.map("TButton", background=[("active", "#5f6368")])
  style.configure("TNotebook", background="#202124", borderwidth=0)
  style.configure("TNotebook.Tab", background="#3c4043", foreground="#eeeeee")
  _ = style.map("TNotebook.Tab", background=[("selected", "#5f6368")])

  root.title("Inventory Selector")

  notebook = ttk.Notebook(root)
  notebook.pack(fill="both", expand=True, padx=8, pady=8)

  # Sweeper selection
  sweeper_tab = ttk.Frame(notebook, padding=8)
  notebook.add(sweeper_tab, text="Sweeper")
  sweeper_var = tk.StringVar()

  selected_sweeper = ttk.Label(sweeper_tab, text="Select an unlocked sweeper")
  sweeper_body = ttk.Frame(sweeper_tab) # rebuilt by reload_images()
  sweeper_body.pack(anchor="w")

  # Outfit selection
  outfit_tab = ttk.Frame(notebook, padding=8)
  notebook.add(outfit_tab, text="Outfit")
  outfit_var = tk.StringVar()

  selected_outfit = ttk.Label(outfit_tab, text="Select an outfit")
  selected_outfit.pack(anchor="w")
  outfit_body = ttk.Frame(outfit_tab) # rebuilt by reload_images()
  outfit_body.pack(anchor="w")

  # Ordered, duplicate-friendly trash list
  trash_tab = ttk.Frame(notebook, padding=8)
  notebook.add(trash_tab, text="Trash")
  trash_list = tk.Listbox(trash_tab, height=8, exportselection=False)
  trash_list.grid(row=0, column=1, rowspan=2, padx=8, pady=4)

  trash_body = ttk.Frame(trash_tab) # rebuilt by reload_images()
  trash_body.grid(row=0, column=0, sticky="nw")

  trash_controls = ttk.Frame(trash_tab)
  trash_controls.grid(row=1, column=1, sticky="n")
  ttk.Button(trash_controls, text="↑", command=lambda: on_trash_move(-1)).pack()
  ttk.Button(trash_controls, text="↓", command=lambda: on_trash_move(1)).pack()
  ttk.Button(trash_controls, text="Remove", command=on_trash_remove).pack()
  ttk.Button(trash_controls, text="Clear all", command=on_trash_clear).pack()
  trash_list.bind("<Double-Button-1>", lambda event: remove_clicked(event, on_trash_remove))

  # Ordered, duplicate-friendly time list
  time_tab = ttk.Frame(notebook, padding=8)
  notebook.add(time_tab, text="Time")
  time_list = tk.Listbox(time_tab, height=8, exportselection=False)
  time_list.grid(row=0, column=1, rowspan=2, padx=8, pady=4)

  time_body = ttk.Frame(time_tab) # rebuilt by reload_images()
  time_body.grid(row=0, column=0, sticky="nw")

  time_controls = ttk.Frame(time_tab)
  time_controls.grid(row=1, column=1, sticky="n")
  ttk.Button(time_controls, text="↑", command=lambda: on_time_move(-1)).pack()
  ttk.Button(time_controls, text="↓", command=lambda: on_time_move(1)).pack()
  ttk.Button(time_controls, text="Remove", command=on_time_remove).pack()
  ttk.Button(time_controls, text="Clear all", command=on_time_clear).pack()
  time_list.bind("<Double-Button-1>", lambda event: remove_clicked(event, on_time_remove))
  status_var = tk.StringVar(value="Click an image to select or add it.")
  status_bar = ttk.Frame(root)
  status_bar.pack(fill="x", padx=8, pady=(0, 4))
  ttk.Label(status_bar, textvariable=status_var).pack(side="left")

  def reload_images():
    """Re-scan the inventory folder and rebuild every picker. Lists are untouched."""
    for body in (sweeper_body, outfit_body, trash_body, time_body):
      for child in body.winfo_children():
        child.destroy()


    photos.clear()

    sweeper_sections = {}
    for label, path, unlocked in image_records("sweeper"):
      section = label.split("/", 1)[0]
      sweeper_sections.setdefault(section, []).append((label, path, unlocked))

    for column, (section, records) in enumerate(sorted(sweeper_sections.items())):
      section_frame = ttk.LabelFrame(sweeper_body, text=section, padding=6)
      section_frame.grid(row=0, column=column, padx=6, pady=6, sticky="n")
      populate_image_picker(
        section_frame,
        records,
        choose_sweeper,
        columns=1, # vertical items within each horizontal section
      ).pack()

    populate_image_picker(outfit_body, image_records("outfit"), choose_outfit).pack(anchor="w")
    populate_image_picker(trash_body, image_records("trash"), on_trash_add, columns=3).pack(anchor="nw")
    populate_image_picker(time_body, image_records("time"), on_time_add).pack(anchor="nw")
    status_var.set("Images reloaded.")

  def load_list(listbox, saved_values, category):
    """Fill a listbox from saved byte values, using the image labels as display text."""
    label_by_value = {byte_value(label): label for label, _, _ in image_records(category)}
    for value in saved_values:
      listbox.insert(tk.END, label_by_value[value])


  reload_images()
  # inventory.json may not exist yet on first run, so missing lists start empty.
  load_list(trash_list, I.get("trash", []), "trash")
  load_list(time_list, I.get("time", []), "time")
  status_var.set("Click an image to select or add it.")

  def poll_reload_requests():
    # reload() may be called from another thread; Tk widgets are only touched here.
    if _reload_requested.is_set():
      _reload_requested.clear()
      reload_images()

    root.after(100, poll_reload_requests)

  poll_reload_requests()
  try:
    root.mainloop()

  except KeyboardInterrupt:
    os._exit(0)

