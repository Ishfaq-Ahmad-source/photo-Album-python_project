import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk

class PhotoAlbumApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Photo Album Slideshow")
        self.root.configure(bg="#121212")  # Dark but contrast-friendly

# Full-screen
        self.root.state("zoomed")
        self.screen_w = self.root.winfo_screenwidth()
        self.screen_h = self.root.winfo_screenheight()

        self.index = 0
        self.is_playing = True
        self.delay = 2000  # 2 seconds per image

        self.load_images()
        self.create_layout()
        self.start_slideshow()

# Image Loading
    def load_images(self):
        base_dir = Path(__file__).parent
        image_dir = base_dir / "Images"
        self.images = []
        for path in image_dir.glob("*"):
            try:
                self.images.append(Image.open(path))
            except Exception as e:
                print(f"Failed to load {path}: {e}")

        if not self.images:
            raise RuntimeError("No images found in Images directory")
# Layout
    def create_layout(self):
# Image frame
        self.control_frame_height = 100
        remaining_height = self.screen_h - self.control_frame_height - 70  # top + padding

        self.image_frame = tk.Frame(self.root, bg="#1a1a1a", height=remaining_height)
        self.image_frame.pack(side="top", fill="x", pady=(20,0))
        self.image_frame.pack_propagate(False)

        self.image_label = tk.Label(self.image_frame, bg="#1a1a1a")
        self.image_label.pack(expand=True, fill="both")

# Top frame for Image Counter
        self.top_frame = tk.Frame(self.root, bg="#222222", height=50)
        self.top_frame.pack(side="top", fill="x")
        self.top_frame.pack_propagate(False)

        self.counter_label = tk.Label(
            self.top_frame, text="", font=("Segoe UI", 16, "bold"),
            fg="#ffcc00", bg="#222222"
        )
        self.counter_label.pack(expand=True)

# Bottom frame for interactive buttons
        self.bottom_frame = tk.Frame(self.root, bg="#222222", height=self.control_frame_height)
        self.bottom_frame.pack(side="bottom", fill="x")
        self.bottom_frame.pack_propagate(False)

        # Buttons style
        self.btn_bg = "#ff6600"
        self.btn_hover = "#ff9900"
        self.btn_fg = "white"
        btn_font = ("Segoe UI", 14, "bold")

# Create buttons
        self.prev_btn = tk.Button(self.bottom_frame, text="Previous", font=btn_font, bg=self.btn_bg,
                                  fg=self.btn_fg, bd=0, cursor="hand2", activebackground=self.btn_hover,
                                  activeforeground=self.btn_fg, width=14, relief="ridge", command=self.prev_image)
        self.curr_btn = tk.Button(self.bottom_frame, text="Play/Pause", font=btn_font, bg="#0099ff",
                                  fg=self.btn_fg, bd=0, cursor="hand2", activebackground="#33ccff",
                                  activeforeground=self.btn_fg, width=14, relief="ridge", command=self.toggle_play)
        self.next_btn = tk.Button(self.bottom_frame, text="Next", font=btn_font, bg="#33cc33",
                                  fg=self.btn_fg, bd=0, cursor="hand2", activebackground="#66ff66",
                                  activeforeground=self.btn_fg, width=14, relief="ridge", command=self.next_image)

        # Center buttons horizontally
        btn_container = tk.Frame(self.bottom_frame, bg="#222222")
        btn_container.pack(expand=True)
        self.prev_btn.pack(in_=btn_container, side="left", padx=25, pady=25)
        self.curr_btn.pack(in_=btn_container, side="left", padx=25, pady=25)
        self.next_btn.pack(in_=btn_container, side="left", padx=25, pady=25)

# Slideshow Logic
    def show_image(self):
        img = self.images[self.index]
        resized = self.resize_to_window(img)
        self.tk_img = ImageTk.PhotoImage(resized)
        self.image_label.config(image=self.tk_img)

# Update top counter
        self.counter_label.config(text=f"Image {self.index + 1} of {len(self.images)}")
    def start_slideshow(self):
        if self.is_playing:
            self.show_image()
            self.index = (self.index + 1) % len(self.images)
        self.root.after(self.delay, self.start_slideshow)

    def toggle_play(self):
        self.is_playing = not self.is_playing

    def next_image(self):
        self.index = (self.index + 1) % len(self.images)
        self.show_image()

    def prev_image(self):
        self.index = (self.index - 1) % len(self.images)
        self.show_image()

# Helpers
    def resize_to_window(self, img):
        control_height = self.control_frame_height + 50
        win_w = self.screen_w
        win_h = self.screen_h - control_height - 70  # top frame + padding

        img_ratio = img.width / img.height
        win_ratio = win_w / win_h

        if img_ratio > win_ratio:
            new_w = win_w
            new_h = int(win_w / img_ratio)
        else:
            new_h = win_h
            new_w = int(win_h * img_ratio)
        return img.resize((new_w, new_h), Image.Resampling.LANCZOS)

# Entry Point
if __name__ == "__main__":
    root = tk.Tk()
    PhotoAlbumApp(root)
    root.mainloop()
