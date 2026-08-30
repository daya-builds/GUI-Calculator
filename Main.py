import math
import customtkinter as ctk

# Configure CustomTkinter defaults
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class ModernCalculator(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("NeonCalc Pro")
        self.geometry("620x650")
        self.resizable(False, False)

        self.history = []
        self.is_dark = True

        # Main Layout: 2 Columns (Calculator + History Sidebar)
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(0, weight=1)

        self._build_calc_panel()
        self._build_history_panel()

        # Keyboard Bindings
        self.bind("<Key>", self.on_key_press)

    def _build_calc_panel(self):
        calc_container = ctk.CTkFrame(self, corner_radius=15)
        calc_container.grid(
            row=0, column=0, sticky="nsew", padx=(15, 5), pady=15
        )

        # Display Section
        self.expr_var = ctk.StringVar(value="")
        self.display = ctk.CTkEntry(
            calc_container,
            textvariable=self.expr_var,
            font=("Consolas", 26, "bold"),
            justify="right",
            height=65,
            corner_radius=10,
        )
        self.display.pack(fill="x", padx=10, pady=(15, 10))

        # Mode Selector (Basic vs Advanced Buttons)
        self.tabview = ctk.CTkTabview(calc_container, height=450)
        self.tabview.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        tab_basic = self.tabview.add("Standard")
        tab_adv = self.tabview.add("Scientific")

        # --- Standard Grid ---
        basic_layout = [
            [("C", "#E74C3C"), ("⌫", "#C0392B"), ("Theme", "#5B2C6F"), ("/", "#E67E22")],
            [("sin", "#8E44AD"), ("cos", "#8E44AD"), ("tan", "#8E44AD"), ("*", "#E67E22")],
            [("7", None), ("8", None), ("9", None), ("-", "#E67E22")],
            [("4", None), ("5", None), ("6", None), ("+", "#E67E22")],
            [("1", None), ("2", None), ("3", None), ("(", "#D35400")],
            [("0", None), (".", None), (")", "#D35400"), ("=", "#2ECC71")],
        ]
        self._populate_grid(tab_basic, basic_layout)

        # --- Scientific Grid ---
        adv_layout = [
            [("x²", "#2980B9"), ("x³", "#2980B9"), ("xⁿ", "#8E44AD"), ("%", "#2980B9")],
            [("asin", "#8E44AD"), ("acos", "#8E44AD"), ("atan", "#8E44AD"), ("mod", "#E67E22")],
            [("ln", "#2980B9"), ("log", "#8E44AD"), ("1/x", "#2980B9"), ("n!", "#2980B9")],
            [("π", "#8E44AD"), ("e", "#8E44AD"), ("|x|", "#2980B9"), ("∛", "#8E44AD")],
            [("rad", "#16A085"), ("deg", "#16A085"), ("⌫", "#C0392B"), ("=", "#2ECC71")],
        ]
        self._populate_grid(tab_adv, adv_layout)

    def _populate_grid(self, parent, layout):
        for r_idx, row in enumerate(layout):
            parent.grid_rowconfigure(r_idx, weight=1)
            for c_idx, (text, color) in enumerate(row):
                parent.grid_columnconfigure(c_idx, weight=1)

                btn_color = color if color else ("#D0D3D4" if not self.is_dark else "#2C3E50")
                hover_color = "#1ABC9C" if color == "#2ECC71" else "#34495E"

                btn = ctk.CTkButton(
                    parent,
                    text=text,
                    font=("Segoe UI", 14, "bold"),
                    fg_color=btn_color,
                    hover_color=hover_color,
                    corner_radius=8,
                    command=lambda t=text: self.on_click(t),
                )
                btn.grid(row=r_idx, column=c_idx, sticky="nsew", padx=3, pady=3)

    def _build_history_panel(self):
        hist_container = ctk.CTkFrame(self, corner_radius=15)
        hist_container.grid(
            row=0, column=1, sticky="nsew", padx=(5, 15), pady=15
        )

        title = ctk.CTkLabel(
            hist_container, text="History", font=("Segoe UI", 16, "bold")
        )
        title.pack(padx=10, pady=(15, 5))

        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", self.filter_history)
        search_bar = ctk.CTkEntry(
            hist_container,
            placeholder_text="Search calculations...",
            textvariable=self.search_var,
            corner_radius=8,
        )
        search_bar.pack(fill="x", padx=10, pady=5)

        self.hist_scroll = ctk.CTkScrollableFrame(
            hist_container, corner_radius=10
        )
        self.hist_scroll.pack(fill="both", expand=True, padx=10, pady=(5, 15))

    def remove_last(self):
        """Smart backspace: removes multi-character functions (e.g. sin(, sqrt() at once."""
        curr = self.expr_var.get()
        if not curr:
            return

        funcs = [
            "radians(", "degrees(", "factorial(", "sqrt(", "cbrt(",
            "asin(", "acos(", "atan(", "sin(", "cos(", "tan(",
            "log(", "abs(", "ln(", "**2", "**3", "/100"
        ]

        for func in funcs:
            if curr.endswith(func):
                self.expr_var.set(curr[:-len(func)])
                return

        # Default single character backspace
        self.expr_var.set(curr[:-1])

    def on_click(self, char):
        curr = self.expr_var.get()

        if char == "C":
            self.expr_var.set("")
        elif char == "⌫":
            self.remove_last()
        elif char == "Theme":
            self.is_dark = not self.is_dark
            ctk.set_appearance_mode("Dark" if self.is_dark else "Light")
        elif char == "=":
            self.calculate()
        elif char in ("sin", "cos", "tan", "log", "ln", "asin", "acos", "atan"):
            self.expr_var.set(curr + f"{char}(")
        elif char == "√":
            self.expr_var.set(curr + "sqrt(")
        elif char == "∛":
            self.expr_var.set(curr + "cbrt(")
        elif char == "x²":
            self.expr_var.set(curr + "**2")
        elif char == "x³":
            self.expr_var.set(curr + "**3")
        elif char == "xⁿ":
            self.expr_var.set(curr + "**")
        elif char == "1/x":
            self.expr_var.set(curr + "1/")
        elif char == "n!":
            self.expr_var.set(curr + "factorial(")
        elif char == "|x|":
            self.expr_var.set(curr + "abs(")
        elif char == "mod":
            self.expr_var.set(curr + "%")
        elif char == "%":
            self.expr_var.set(curr + "/100")
        elif char == "π":
            self.expr_var.set(curr + "pi")
        elif char == "e":
            self.expr_var.set(curr + "e")
        elif char == "rad":
            self.expr_var.set(curr + "radians(")
        elif char == "deg":
            self.expr_var.set(curr + "degrees(")
        else:
            self.expr_var.set(curr + str(char))

    def on_key_press(self, event):
        """Allows backspace, enter, and number keys directly from keyboard."""
        if event.keysym == "BackSpace":
            self.remove_last()
        elif event.keysym in ("Return", "KP_Enter"):
            self.calculate()

    def calculate(self):
        raw = self.expr_var.get()
        if not raw:
            return

        try:
            context = {
                "sin": lambda x: math.sin(math.radians(x)),
                "cos": lambda x: math.cos(math.radians(x)),
                "tan": lambda x: math.tan(math.radians(x)),
                "asin": lambda x: math.degrees(math.asin(x)),
                "acos": lambda x: math.degrees(math.acos(x)),
                "atan": lambda x: math.degrees(math.atan(x)),
                "log": math.log10,
                "ln": math.log,
                "sqrt": math.sqrt,
                "cbrt": lambda x: x ** (1 / 3),
                "factorial": math.factorial,
                "abs": abs,
                "radians": math.radians,
                "degrees": math.degrees,
                "pi": math.pi,
                "e": math.e,
            }

            res = str(eval(raw, {"__builtins__": None}, context))

            if "." in res and len(res.split(".")[1]) > 6:
                res = f"{float(res):.6f}".rstrip("0").rstrip(".")

            entry_str = f"{raw} = {res}"
            self.history.append(entry_str)
            self.filter_history()
            self.expr_var.set(res)
        except Exception:
            self.expr_var.set("Error")

    def filter_history(self, *args):
        for child in self.hist_scroll.winfo_children():
            child.destroy()

        query = self.search_var.get().lower()

        for item in reversed(self.history):
            if query in item.lower():
                btn = ctk.CTkButton(
                    self.hist_scroll,
                    text=item,
                    fg_color="transparent",
                    text_color=("#2C3E50", "#ECF0F1"),
                    anchor="w",
                    height=28,
                    font=("Consolas", 12),
                    command=lambda val=item.split(" = ")[-1]: self.expr_var.set(val),
                )
                btn.pack(fill="x", pady=2)


if __name__ == "__main__":
    app = ModernCalculator()
    app.mainloop()