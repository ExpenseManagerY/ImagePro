from tkinter import Tk, Button, Label, filedialog, Entry, messagebox, Toplevel
from PIL import Image, ImageTk
import random

def scramble_image(image_path, password):
    img = Image.open(image_path)
    pixels = list(img.getdata())
    random.seed(password)
    scrambled_pixels = pixels[:]
    random.shuffle(scrambled_pixels)

    scrambled_img = Image.new(img.mode, img.size)
    scrambled_img.putdata(scrambled_pixels)
    return scrambled_img


def descramble_image(image_path, password):
    img = Image.open(image_path)
    scrambled_pixels = list(img.getdata())
    random.seed(password)
    indices = list(range(len(scrambled_pixels)))
    random.shuffle(indices)

    descrambled_pixels = [None] * len(scrambled_pixels)
    for i, idx in enumerate(indices):
        descrambled_pixels[idx] = scrambled_pixels[i]

    descrambled_img = Image.new(img.mode, img.size)
    descrambled_img.putdata(descrambled_pixels)
    return descrambled_img


def show_preview(img, save_path, password_entry):
    """Show live preview before saving"""
    preview = Toplevel(root)
    preview.title("Preview")
    preview.geometry("500x500")

    img_resized = img.copy()
    img_resized.thumbnail((450, 450))
    tk_img = ImageTk.PhotoImage(img_resized)

    lbl = Label(preview, image=tk_img)
    lbl.image = tk_img
    lbl.pack(pady=10)

    def save_and_close():
        img.save(save_path)
        messagebox.showinfo("Done", f"Saved: {save_path}")
        password_entry.delete(0, 'end')  # clear password box
        preview.destroy()

    Button(preview, text="Save", command=save_and_close, bg="lightgreen", width=15).pack(pady=10)
    Button(preview, text="Cancel", command=preview.destroy, bg="lightcoral", width=15).pack(pady=5)


def encrypt_action():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp")])
    if not file_path: return
    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Enter a password!")
        return
    output = file_path + ".scrambled.png"
    scrambled_img = scramble_image(file_path, password)
    show_preview(scrambled_img, output, password_entry)


def decrypt_action():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp")])
    if not file_path: return
    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Enter a password!")
        return
    output = file_path.replace(".scrambled", "_decrypted")
    descrambled_img = descramble_image(file_path, password)
    show_preview(descrambled_img, output, password_entry)


# GUI
root = Tk()
root.title("Image Scrambler (Encrypt/Decrypt)")
root.geometry("400x250")

Label(root, text="🔒 Image Encryptor", font=("Arial", 14)).pack(pady=10)
Label(root, text="Password:").pack()
password_entry = Entry(root, show="*", width=30)
password_entry.pack(pady=5)

Button(root, text="Encrypt Image", command=encrypt_action, width=20, height=2, bg="lightblue").pack(pady=10)
Button(root, text="Decrypt Image", command=decrypt_action, width=20, height=2, bg="lightgreen").pack(pady=10)

root.mainloop()
