import os
import base64
from io import BytesIO
import tkinter as tk
from tkinter import filedialog, messagebox

import requests
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from PIL import Image, ImageTk
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("sk-ZEIdn01ZhdTCYSabb3pLRKX7OjOSZRNtHc81qb1V09ut7MI2")
API_URL = "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image"

generated_images = []
prompt_history = []
selected_image = None


def generate_image(prompt):
    prompt = prompt.strip()
    if not prompt:
        messagebox.showwarning("Missing Prompt", "Enter a text prompt first.")
        return
    if not API_KEY:
        messagebox.showerror("API Key Missing", "Add STABILITY_API_KEY to your local .env file.")
        return
    try:
        width, height = map(int, size_dropdown.get().split("x"))
        headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json", "Accept": "application/json"}
        payload = {"text_prompts": [{"text": prompt}], "cfg_scale": 7, "height": height, "width": width, "samples": 1, "steps": 30}
        generate_btn.config(state=tk.DISABLED)
        app.update_idletasks()
        response = requests.post(API_URL, headers=headers, json=payload, timeout=120)
        if response.status_code != 200:
            messagebox.showerror("Generation Failed", f"HTTP {response.status_code}\n{response.text[:1000]}")
            return
        image_data = base64.b64decode(response.json()["artifacts"][0]["base64"])
        image = Image.open(BytesIO(image_data)).convert("RGB")
        add_to_gallery(image)
        if prompt not in prompt_history:
            prompt_history.insert(0, prompt)
            prompt_listbox.insert(0, prompt)
    except requests.RequestException as error:
        messagebox.showerror("Network Error", str(error))
    except Exception as error:
        messagebox.showerror("Error", str(error))
    finally:
        generate_btn.config(state=tk.NORMAL)


def add_to_gallery(image):
    thumbnail = image.copy()
    thumbnail.thumbnail((220, 220))
    photo = ImageTk.PhotoImage(thumbnail)
    label = tk.Label(gallery_inner, image=photo, bg="#1e1e2f")
    label.image = photo
    label.pack(padx=8, pady=8)
    label.bind("<Button-1>", lambda event, img=image, widget=label: select_image(img, widget))
    generated_images.append((image, label))


def select_image(image, label):
    global selected_image
    selected_image = image
    for _, item in generated_images:
        item.config(bd=0, relief=tk.FLAT)
    label.config(bd=2, relief=tk.SOLID)
    save_button.config(state=tk.NORMAL)


def save_image():
    if selected_image is None:
        messagebox.showwarning("No Image", "Select an image from the gallery.")
        return
    path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")])
    if path:
        selected_image.save(path)
        messagebox.showinfo("Saved", f"Image saved to:\n{path}")


def regenerate_from_history(event=None):
    selection = prompt_listbox.curselection()
    if selection:
        prompt = prompt_listbox.get(selection[0])
        prompt_entry.delete(0, tk.END)
        prompt_entry.insert(0, prompt)
        generate_image(prompt)


app = ttk.Window(themename="darkly")
app.title("AI Image Generator")
app.geometry("1100x720")
app.minsize(850, 600)

ttk.Label(app, text="AI Image Generator", font=("Arial", 20, "bold")).pack(pady=14)

prompt_frame = ttk.Frame(app)
prompt_frame.pack(pady=10)
prompt_entry = ttk.Entry(prompt_frame, width=48)
prompt_entry.pack(side=tk.LEFT, padx=8)
prompt_entry.bind("<Return>", lambda event: generate_image(prompt_entry.get()))

size_dropdown = ttk.Combobox(prompt_frame, values=["1152x896", "1024x1024", "1216x832"], width=12, state="readonly")
size_dropdown.set("1024x1024")
size_dropdown.pack(side=tk.LEFT, padx=5)

generate_btn = ttk.Button(prompt_frame, text="Generate Image", bootstyle=SUCCESS, command=lambda: generate_image(prompt_entry.get()))
generate_btn.pack(side=tk.LEFT, padx=5)

content = ttk.Frame(app)
content.pack(fill=tk.BOTH, expand=True, padx=16, pady=12)

history_frame = ttk.Labelframe(content, text="Prompt History", padding=8)
history_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
prompt_listbox = tk.Listbox(history_frame, bg="#2e2e3f", fg="white", width=30)
prompt_listbox.pack(fill=tk.BOTH, expand=True)
prompt_listbox.bind("<Double-Button-1>", regenerate_from_history)

gallery_frame = ttk.Labelframe(content, text="Generated Images Gallery", padding=8)
gallery_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
canvas = tk.Canvas(gallery_frame, bg="#1e1e2f", highlightthickness=0)
scrollbar = ttk.Scrollbar(gallery_frame, orient=tk.VERTICAL, command=canvas.yview)
gallery_inner = ttk.Frame(canvas)
gallery_inner.bind("<Configure>", lambda event: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=gallery_inner, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

save_button = ttk.Button(app, text="Save Selected Image", bootstyle=INFO, command=save_image, state=tk.DISABLED)
save_button.pack(pady=(0, 14))

app.mainloop()
