import tkinter as tk
from PIL import Image, ImageTk
import math
import pyautogui


# HSV to RGB

def hsv_to_rgb(h, s, v):
    h_i = int(h / 60) % 6
    f = (h / 60) - h_i
    p = v * (1 - s)
    q = v * (1 - f * s)
    t = v * (1 - (1 - f) * s)

    if h_i == 0:
        r, g, b = v, t, p
    elif h_i == 1:
        r, g, b = q, v, p
    elif h_i == 2:
        r, g, b = p, v, t
    elif h_i == 3:
        r, g, b = p, q, v
    elif h_i == 4:
        r, g, b = t, p, v
    else:
        r, g, b = v, p, q

    return int(r * 255), int(g * 255), int(b * 255)


# Generate Color Wheel

def generate_wheel(size=200):
    radius = size // 2
    image = Image.new("RGB", (size, size))
    px = image.load()

    for x in range(size):
        for y in range(size):
            dx = x - radius
            dy = y - radius
            dist = math.sqrt(dx * dx + dy * dy)

            if dist <= radius:
                angle = (math.degrees(math.atan2(dy, dx)) + 360) % 360
                sat = dist / radius
                px[x, y] = hsv_to_rgb(angle, sat, 1)
            else:
                px[x, y] = (240, 240, 240)
    return image


# Main App

class ColorPickerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ColorDrop Tool")
        self.root.geometry("600x400")
        self.root.configure(bg="#1e1e1e")

        self.selected_color = (255, 0, 0)
        self.saved_colors = []

        # COLOR WHEEL 
        wheel_size = 200
        self.wheel_img = generate_wheel(wheel_size)
        self.wheel_tk = ImageTk.PhotoImage(self.wheel_img)

        self.canvas = tk.Canvas(root, width=wheel_size, height=wheel_size, bg="#1e1e1e", highlightthickness=0)
        self.canvas.create_image(0, 0, anchor="nw", image=self.wheel_tk)
        self.canvas.bind("<Button-1>", self.pick_from_wheel)
        self.canvas.place(x=20, y=20)

        # COLOR PREVIEW 
        self.color_box = tk.Canvas(root, width=150, height=150, bg=self.rgb_to_hex(self.selected_color), highlightthickness=0)
        self.color_box.place(x=250, y=20)

        self.rgb_label = tk.Label(root, text="", fg="white", bg="#1e1e1e", font=("Segoe UI", 12))
        self.rgb_label.place(x=250, y=180)
        self.hex_label = tk.Label(root, text="", fg="white", bg="#1e1e1e", font=("Segoe UI", 12))
        self.hex_label.place(x=250, y=210)

        #  SAVED PALETTE 
        tk.Label(root, text="Saved Colors", fg="white", bg="#1e1e1e", font=("Segoe UI", 12, "bold")).place(x=250, y=290)
        self.palette_frame = tk.Frame(root, bg="#1e1e1e")
        self.palette_frame.place(x=250, y=320)

        # EYEDROPPER BUTTON 
        self.eye_button = tk.Button(root, text="Pick Color From Screen", command=self.start_eyedropper,
                                    font=("Segoe UI", 12), bg="#333", fg="white", relief="flat", width=20)
        self.eye_button.place(x=250, y=250)

        # Initialize default color (do NOT add to palette yet)
        self.update_color(self.selected_color, add_to_palette=False)

    # HELPERS 
    def rgb_to_hex(self, rgb):
        return "#%02x%02x%02x" % rgb

    def update_color(self, rgb, add_to_palette=True):
        self.selected_color = rgb
        hex_color = self.rgb_to_hex(rgb)
        self.color_box.configure(bg=hex_color)
        self.rgb_label.config(text=f"RGB: {rgb}")
        self.hex_label.config(text=f"HEX: {hex_color}")
        if add_to_palette:
            self.add_to_palette(rgb)

    def add_to_palette(self, rgb):
        if rgb in self.saved_colors:
            return
        self.saved_colors.append(rgb)
        hex_color = self.rgb_to_hex(rgb)
        swatch = tk.Canvas(self.palette_frame, width=30, height=30, bg=hex_color, highlightthickness=1, highlightbackground="#555")
        swatch.pack(side="left", padx=2)
        swatch.bind("<Button-1>", lambda e, c=rgb: self.update_color(c))

    #  COLOR WHEEL PICK 
    def pick_from_wheel(self, event):
        try:
            r, g, b = self.wheel_img.getpixel((event.x, event.y))
            self.update_color((r, g, b))
        except:
            pass

    #  EYEDROPPER 
    def start_eyedropper(self):
        self.root.withdraw()
        self.overlay = tk.Toplevel()
        self.overlay.attributes("-fullscreen", True)
        self.overlay.attributes("-alpha", 0.01)
        self.overlay.attributes("-topmost", True)
        self.overlay.config(cursor="crosshair")

        self.overlay.bind("<Motion>", self.update_preview)
        self.overlay.bind("<Button-1>", self.confirm_pick)

        # Live preview
        self.live_preview = tk.Toplevel()
        self.live_preview.overrideredirect(True)
        self.live_preview.attributes("-topmost", True)
        self.live_preview_canvas = tk.Canvas(self.live_preview, width=100, height=50)
        self.live_preview_canvas.pack()

    def update_preview(self, event):
        # Use pyautogui for exact pixel color
        x, y = pyautogui.position()
        r, g, b = pyautogui.screenshot().getpixel((x, y))
        hex_color = self.rgb_to_hex((r, g, b))
        self.live_preview_canvas.config(bg=hex_color)
        self.live_preview_canvas.delete("text")
        self.live_preview_canvas.create_text(50, 25, text=f"{hex_color}", fill="white")
        self.live_preview.geometry(f"+{x+20}+{y+20}")
        self.current_color = (r, g, b)

    def confirm_pick(self, event):
        r, g, b = self.current_color
        self.update_color((r, g, b))
        self.overlay.destroy()
        self.live_preview.destroy()
        self.root.deiconify()



# RUN APP

if __name__ == "__main__":
    root = tk.Tk()
    wheel_size = 200  # Define wheel_size here
    app = ColorPickerApp(root)
    root.mainloop()
