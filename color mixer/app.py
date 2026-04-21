import tkinter as tk

def update_color(event=None):
    r = red_slider.get()
    g = green_slider.get()
    b = blue_slider.get()

    # RGB text
    rgb_label.config(text=f"RGB: ({r}, {g}, {b})")

    # HEX conversion
    hex_color = f"#{r:02x}{g:02x}{b:02x}"
    hex_label.config(text=f"HEX: {hex_color}")

    # Update color display
    color_display.config(bg=hex_color)


# Window
root = tk.Tk()
root.title("RGB Color Mixer 🎨")
root.geometry("400x400")

# Title
tk.Label(root, text="RGB Color Mixer", font=("Arial", 16)).pack(pady=10)

# Sliders
red_slider = tk.Scale(root, from_=0, to=255, orient="horizontal",
                      label="Red", command=update_color)
red_slider.pack(fill="x", padx=20)

green_slider = tk.Scale(root, from_=0, to=255, orient="horizontal",
                        label="Green", command=update_color)
green_slider.pack(fill="x", padx=20)

blue_slider = tk.Scale(root, from_=0, to=255, orient="horizontal",
                       label="Blue", command=update_color)
blue_slider.pack(fill="x", padx=20)

# Color Display
color_display = tk.Label(root, bg="black", width=20, height=5)
color_display.pack(pady=20)

# Labels
rgb_label = tk.Label(root, text="RGB: (0, 0, 0)")
rgb_label.pack()

hex_label = tk.Label(root, text="HEX: #000000")
hex_label.pack()

# Run
root.mainloop()