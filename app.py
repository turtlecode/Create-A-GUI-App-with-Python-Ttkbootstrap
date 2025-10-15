"""
============================================================
  ttkbootstrap GUI EXAMPLES (1–7)
  Each section introduces new features progressively.
  Theme: Modern Tkinter UI
============================================================
"""

# ==========================================================
# EXAMPLE 1 - BASIC WINDOW
# ==========================================================
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

app = ttk.Window(themename="cosmo")
app.title("Example 1 - Basic Window")
app.geometry("900x600")

label = ttk.Label(app, text="Welcome to ttkbootstrap!", font=("Helvetica", 28, "bold"))
label.pack(expand=True)

app.mainloop()
"""

# ==========================================================
# EXAMPLE 2 - ADD A BIG BUTTON
# ==========================================================
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

app = ttk.Window(themename="cosmo")
app.title("Example 2 - Button")
app.geometry("900x600")

label = ttk.Label(app, text="Click the Button Below", font=("Helvetica", 26))
label.pack(pady=40)

button = ttk.Button(app, text="BIG BUTTON", bootstyle="success", width=20)
button.pack(pady=20, ipadx=20, ipady=20)

app.mainloop()
"""

# ==========================================================
# EXAMPLE 3 - BUTTON WITH ACTION
# ==========================================================
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

def on_click():
    label.config(text="You clicked the button!")

app = ttk.Window(themename="superhero")
app.title("Example 3 - Button Action")
app.geometry("900x600")

label = ttk.Label(app, text="Press the Button", font=("Helvetica", 26))
label.pack(pady=40)

button = ttk.Button(app, text="CLICK ME", bootstyle="info", width=20, command=on_click)
button.pack(pady=20, ipadx=20, ipady=20)

app.mainloop()
"""

# ==========================================================
# EXAMPLE 4 - TEXT ENTRY FIELD
# ==========================================================
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

def greet():
    name = entry.get()
    label.config(text=f"Hello, {name}!")

app = ttk.Window(themename="flatly")
app.title("Example 4 - Entry Field")
app.geometry("900x600")

ttk.Label(app, text="Enter your name:", font=("Helvetica", 22)).pack(pady=20)
entry = ttk.Entry(app, font=("Helvetica", 20), width=20)
entry.pack(pady=10, ipady=10)

button = ttk.Button(app, text="GREET", bootstyle="success", width=20, command=greet)
button.pack(pady=30, ipadx=20, ipady=20)

label = ttk.Label(app, text="", font=("Helvetica", 24))
label.pack(pady=40)

app.mainloop()
"""

# ==========================================================
# EXAMPLE 5 - CHECKBUTTONS & RADIOBUTTONS
# ==========================================================
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

def show_selection():
    label.config(text=f"Theme: {theme_var.get()} | Dark mode: {dark_mode.get()}")

app = ttk.Window(themename="minty")
app.title("Example 5 - Options")
app.geometry("900x600")

theme_var = ttk.StringVar(value="Cosmo")
dark_mode = ttk.BooleanVar()

ttk.Label(app, text="Choose Theme", font=("Helvetica", 22)).pack(pady=10)
rb1 = ttk.Radiobutton(app, text="Cosmo", variable=theme_var, value="Cosmo")
rb2 = ttk.Radiobutton(app, text="Superhero", variable=theme_var, value="Superhero")
rb1.pack(pady=5)
rb2.pack(pady=5)

cb = ttk.Checkbutton(app, text="Enable Dark Mode", variable=dark_mode)
cb.pack(pady=10)

ttk.Button(app, text="Show Selection", bootstyle="info", command=show_selection).pack(pady=20)
label = ttk.Label(app, text="", font=("Helvetica", 20))
label.pack(pady=20)

app.mainloop()
"""

# ==========================================================
# EXAMPLE 6 - COMBOBOX (DROPDOWN)
# ==========================================================
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

def selected():
    label.config(text=f"Language: {combo.get()}")

app = ttk.Window(themename="journal")
app.title("Example 6 - Combobox")
app.geometry("900x600")

ttk.Label(app, text="Select your favorite language:", font=("Helvetica", 22)).pack(pady=20)
combo = ttk.Combobox(app, values=["Python", "Java", "C++", "JavaScript"], font=("Helvetica", 20), width=20)
combo.pack(pady=20)
combo.set("Python")

ttk.Button(app, text="CONFIRM", bootstyle="success", command=selected).pack(pady=30)
label = ttk.Label(app, text="", font=("Helvetica", 22))
label.pack(pady=20)

app.mainloop()
"""

# ==========================================================
# EXAMPLE 7 - PROGRESSBAR (SLIDER-STYLE)
# ==========================================================
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import time

def start_progress():
    for i in range(0, 101, 10):
        pb['value'] = i
        app.update_idletasks()
        time.sleep(0.1)

app = ttk.Window(themename="darkly")
app.title("Example 7 - Progressbar")
app.geometry("900x600")

ttk.Label(app, text="Progress Example", font=("Helvetica", 26)).pack(pady=30)
pb = ttk.Progressbar(app, length=600, mode='determinate')
pb.pack(pady=30, ipady=10)

ttk.Button(app, text="START", bootstyle="primary", width=20, command=start_progress).pack(pady=20)
app.mainloop()
"""
