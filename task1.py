import customtkinter as ctk
import tkinter as tk
from PIL import Image

# Theme configuration
ctk.set_appearance_mode("Dark")

class TempConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window settings
        self.title("Temperature Converter")
        self.geometry("480x560")
        self.configure(fg_color="#090d16") # Deep space dark background
        self.resizable(False, False)
        self.center_window()
        
        # State variables
        self.input_value = ctk.StringVar(value="0")
        self.source_unit = ctk.StringVar(value="Celsius")

        # Load and apply translucent background image first
        self.setup_background()
        
        self.create_widgets()
        self.convert()  # Run initial conversion

    def center_window(self):
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

    def setup_background(self):
        try:
            # Open the generated image and convert to RGBA
            original = Image.open("temp_bg.png").convert("RGBA")
            
            # Make the image translucent (approx 12% opacity)
            r, g, b, a = original.split()
            a = a.point(lambda p: int(p * 0.12))
            translucent_img = Image.merge("RGBA", (r, g, b, a))
            
            # Create CTkImage for high DPI support
            self.bg_image = ctk.CTkImage(
                light_image=translucent_img,
                dark_image=translucent_img,
                size=(480, 560)
            )
            
            # Add background label covering the whole window
            self.bg_label = ctk.CTkLabel(self, image=self.bg_image, text="")
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Could not load background image: {e}")

    def create_widgets(self):
        # Header title
        title_label = ctk.CTkLabel(
            self,
            text="Temperature Converter",
            font=("Segoe UI", 26, "bold"),
            text_color="#f8fafc",
            bg_color="transparent"
        )
        title_label.pack(pady=(35, 5))
        
        subtitle_label = ctk.CTkLabel(
            self,
            text="Convert values across Celsius, Fahrenheit, and Kelvin",
            font=("Segoe UI", 12),
            text_color="#94a3b8",
            bg_color="transparent"
        )
        subtitle_label.pack(pady=(0, 25))

        # Main Card Frame
        main_card = ctk.CTkFrame(
            self,
            fg_color="#111827",      # Slate 950 (darker solid card for contrast)
            corner_radius=16,
            border_width=1,
            border_color="#1f2937"   # Slate 800
        )
        main_card.pack(fill="both", expand=True, padx=25, pady=(0, 30))

        # Input Section
        input_label = ctk.CTkLabel(
            main_card,
            text="Enter Temperature",
            font=("Segoe UI", 12, "bold"),
            text_color="#cbd5e1"
        )
        input_label.pack(anchor="w", padx=25, pady=(20, 8))

        # Row frame for entry and menu
        row_frame = ctk.CTkFrame(main_card, fg_color="transparent")
        row_frame.pack(fill="x", padx=25, pady=(0, 20))

        self.entry = ctk.CTkEntry(
            row_frame,
            textvariable=self.input_value,
            font=("Segoe UI", 16),
            height=45,
            corner_radius=8,
            fg_color="#030712",      # Near black entry box
            text_color="#f8fafc",
            border_color="#374151",  # Gray 700
            border_width=1,
            placeholder_text="Enter number"
        )
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.entry.bind("<KeyRelease>", lambda e: self.convert())

        self.unit_menu = ctk.CTkOptionMenu(
            row_frame,
            variable=self.source_unit,
            values=["Celsius", "Fahrenheit", "Kelvin"],
            command=self.convert,
            width=120,
            height=45,
            corner_radius=8,
            fg_color="#8b5cf6",        # Violet 500
            button_color="#7c3aed",   # Violet 600
            button_hover_color="#6d28d9", # Violet 700
            font=("Segoe UI", 13, "bold"),
            dropdown_font=("Segoe UI", 12),
            dropdown_fg_color="#111827",
            dropdown_hover_color="#1f2937",
            dropdown_text_color="#f8fafc"
        )
        self.unit_menu.pack(side="right")

        # Results Frame
        results_container = ctk.CTkFrame(main_card, fg_color="transparent")
        results_container.pack(fill="both", expand=True, padx=25, pady=(0, 15))

        # Result Card 1
        self.res_card1 = ctk.CTkFrame(
            results_container,
            fg_color="#1f2937",      # Slate 800
            corner_radius=10,
            height=85
        )
        self.res_card1.pack(fill="x", pady=(0, 12))
        self.res_card1.pack_propagate(False)

        self.val_lbl1 = ctk.CTkLabel(
            self.res_card1,
            text="--",
            font=("Segoe UI", 24, "bold"),
            text_color="#a78bfa"     # Light Violet
        )
        self.val_lbl1.pack(anchor="w", padx=20, pady=(12, 0))

        self.unit_lbl1 = ctk.CTkLabel(
            self.res_card1,
            text="Fahrenheit",
            font=("Segoe UI", 11, "bold"),
            text_color="#94a3b8"
        )
        self.unit_lbl1.pack(anchor="w", padx=20, pady=(0, 10))

        # Result Card 2
        self.res_card2 = ctk.CTkFrame(
            results_container,
            fg_color="#1f2937",      # Slate 800
            corner_radius=10,
            height=85
        )
        self.res_card2.pack(fill="x")
        self.res_card2.pack_propagate(False)

        self.val_lbl2 = ctk.CTkLabel(
            self.res_card2,
            text="--",
            font=("Segoe UI", 24, "bold"),
            text_color="#a78bfa"
        )
        self.val_lbl2.pack(anchor="w", padx=20, pady=(12, 0))

        self.unit_lbl2 = ctk.CTkLabel(
            self.res_card2,
            text="Kelvin",
            font=("Segoe UI", 11, "bold"),
            text_color="#94a3b8"
        )
        self.unit_lbl2.pack(anchor="w", padx=20, pady=(0, 10))

        # Warning Alert Label
        self.warning_lbl = ctk.CTkLabel(
            main_card,
            text="",
            font=("Segoe UI", 11, "italic"),
            text_color="#f87171"
        )
        self.warning_lbl.pack(fill="x", side="bottom", pady=(0, 15))

    def convert(self, *args):
        raw_val = self.input_value.get().strip()
        if not raw_val:
            self.update_ui("--", "--", "")
            return

        try:
            val = float(raw_val)
        except ValueError:
            self.update_ui("Error", "Error", "⚠️ Please enter a valid number")
            return

        unit = self.source_unit.get()
        msg = ""

        # Check for absolute zero limits
        if unit == "Celsius" and val < -273.15:
            msg = "⚠️ Below Absolute Zero (-273.15 °C)"
        elif unit == "Fahrenheit" and val < -459.67:
            msg = "⚠️ Below Absolute Zero (-459.67 °F)"
        elif unit == "Kelvin" and val < 0.0:
            msg = "⚠️ Below Absolute Zero (0 K)"

        if unit == "Celsius":
            f = (val * 9/5) + 32
            k = val + 273.15
            self.update_ui(f"{f:.2f} °F", f"{k:.2f} K", msg)
            self.unit_lbl1.configure(text="Fahrenheit")
            self.unit_lbl2.configure(text="Kelvin")

        elif unit == "Fahrenheit":
            c = (val - 32) * 5/9
            k = (val - 32) * 5/9 + 273.15
            self.update_ui(f"{c:.2f} °C", f"{k:.2f} K", msg)
            self.unit_lbl1.configure(text="Celsius")
            self.unit_lbl2.configure(text="Kelvin")

        elif unit == "Kelvin":
            c = val - 273.15
            f = (val - 273.15) * 9/5 + 32
            self.update_ui(f"{c:.2f} °C", f"{f:.2f} °F", msg)
            self.unit_lbl1.configure(text="Celsius")
            self.unit_lbl2.configure(text="Fahrenheit")

    def update_ui(self, res1, res2, msg):
        self.val_lbl1.configure(text=res1)
        self.val_lbl2.configure(text=res2)
        self.warning_lbl.configure(text=msg)

if __name__ == "__main__":
    app = TempConverterApp()
    app.mainloop()
