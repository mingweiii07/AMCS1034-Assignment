import re
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, date
from backend import TaskManager, SimpleBudgetTracker, CountdownTimer, GuestListManager


class EventApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Event Manager Pro")

        # Geometry
        self.root.geometry("1050x700")
        self.root.resizable(True, True)

        # Pink/Pastel Color Palette
        self.BG_MAIN = "#FFF0F5"
        self.BG_CARD = "#FFFFFF"
        self.FG_TEXT = "#5D4037"
        self.ACCENT = "#EC407A"
        self.HOVER = "#F8BBD0"
        self.SUCCESS = "#66BB6A"
        self.DANGER = "#EF5350"
        self.INPUT_BG = "#FAFAFA"

        self.root.configure(bg=self.BG_MAIN)

        # Initialize Logic Classes (Added guest_manager)
        self.timer = CountdownTimer()
        self.tracker = SimpleBudgetTracker()
        self.task_manager = TaskManager()
        self.guest_manager = GuestListManager()

        self.setup_styles(root)

        # --- GLOBAL HEADER LABEL ---
        self.title_label = ttk.Label(
            root, text="", style="Header.TLabel"
        )

        # Page container
        self.page_container = tk.Frame(root, bg=self.BG_MAIN)
        self.page_container.pack(fill="both", expand=True)

        # Pages
        self.page_welcome = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_home = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_guest_list = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_task = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_budget = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_timer = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_settings = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_about = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_contact = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_faq = tk.Frame(self.page_container, bg=self.BG_MAIN)
        self.page_register = tk.Frame(self.page_container, bg=self.BG_MAIN)

        # Loop to place all pages
        for pg in (self.page_welcome, self.page_home, self.page_guest_list,
                   self.page_task, self.page_budget, self.page_timer, self.page_settings,
                   self.page_about, self.page_contact, self.page_faq, self.page_register):
            pg.place(x=0, y=0, relwidth=1, relheight=1)

        # Build pages
        self.build_welcome_page()
        self.build_home_page()
        self.build_guest_list_page()
        self.build_task_page()
        self.build_budget_page()
        self.build_timer_page()
        self.build_settings_page()
        self.build_about_page()
        self.build_contact_page()
        self.build_faq_page()
        self.build_register_page()

        # Show welcome page first
        self.show_page(self.page_welcome)

        # Bottom navigation bar
        self.create_navbar()
        self.navbar.pack_forget()

    # Setup Styles
    def setup_styles(self, root):
        style = ttk.Style(root)
        style.theme_use("clam")

        style.configure('.', background=self.BG_MAIN, foreground=self.FG_TEXT)

        # Header Style
        style.configure("Header.TLabel", background=self.BG_MAIN, foreground=self.ACCENT,
                        font=("Arial", 24, "bold"))

        # Button Styles
        style.configure("Primary.TButton", background=self.ACCENT, foreground="white",
                        font=("Arial", 11, "bold"), borderwidth=0)
        style.map("Primary.TButton", background=[('active', "#D81B60")])

        style.configure("Danger.TButton", background=self.DANGER, foreground="white",
                        font=("Arial", 11, "bold"), borderwidth=0)
        style.map("Danger.TButton", background=[('active', "#C62828")])

        style.configure("Success.TButton", background=self.SUCCESS, foreground="white",
                        font=("Arial", 11, "bold"), borderwidth=0)
        style.map("Success.TButton", background=[('active', "#2E7D32")])

        # Input Styles
        style.configure("TEntry", fieldbackground=self.INPUT_BG, foreground=self.FG_TEXT)
        style.configure("TCombobox", fieldbackground=self.INPUT_BG, foreground=self.FG_TEXT,
                        background=self.BG_CARD, arrowcolor=self.ACCENT)
        style.configure("Treeview.Heading", background=self.ACCENT, foreground="white",
                        font=("Arial", 12, "bold"), relief="flat")
        style.configure("Treeview", background=self.BG_CARD, foreground=self.FG_TEXT,
                        fieldbackground=self.BG_CARD, rowheight=30)
        style.map("Treeview", background=[('selected', self.HOVER)], foreground=[('selected', self.FG_TEXT)])

    # ------------------------------
    # PAGE SWITCHING
    # ------------------------------
    def show_page(self, page):
        page.tkraise()

    def switch(self, title, page):
        if page == self.page_welcome:
            self.title_label.pack_forget()
        else:
            self.title_label.config(text=title)
            self.title_label.pack(pady=(60, 20), side=tk.TOP, before=self.page_container)

        self.show_page(page)

    def add_hover(self, widget, normal_bg, hover_bg):
        widget.bind("<Enter>", lambda e: widget.config(bg=hover_bg))
        widget.bind("<Leave>", lambda e: widget.config(bg=normal_bg))

    # ------------------------------
    # WELCOME PAGE
    # ------------------------------
    def build_welcome_page(self):
        frame = self.page_welcome

        # --- 1. Top Navbar ---
        navbar = tk.Frame(frame, bg=self.BG_MAIN)
        navbar.pack(fill="x", padx=50, pady=20)

        # Logo
        logo_lbl = tk.Label(navbar, text="EVENT MANAGER PRO", font=("Arial", 16, "bold"),
                            bg=self.BG_MAIN, fg=self.ACCENT)
        logo_lbl.pack(side="left")

        # Right Side Container
        right_nav = tk.Frame(navbar, bg=self.BG_MAIN)
        right_nav.pack(side="right")

        nav_items = {
            "ABOUT US": ("About Us", self.page_about),
            "CONTACT US": ("Contact Us", self.page_contact),
            "FAQ": ("Frequently Asked Questions", self.page_faq)
        }

        for text, (title, page_obj) in nav_items.items():
            btn = tk.Button(right_nav, text=text, font=("Arial", 10, "bold"),
                            bg=self.BG_MAIN, fg=self.FG_TEXT, bd=0,
                            activebackground=self.BG_MAIN, activeforeground=self.ACCENT,
                            cursor="hand2",
                            command=lambda t=title, p=page_obj: self.switch(t, p))
            btn.pack(side="left", padx=15)
            btn.bind("<Enter>", lambda e, b=btn: b.config(fg=self.ACCENT))
            btn.bind("<Leave>", lambda e, b=btn: b.config(fg=self.FG_TEXT))

        # Join Button
        nav_join_btn = tk.Button(right_nav, text="Join", font=("Arial", 10, "bold"),
                                 bg=self.ACCENT, fg="white", bd=0, padx=15, pady=5, cursor="hand2",
                                 command=lambda: self.switch("Member Registration", self.page_register))
        nav_join_btn.pack(side="left", padx=(10, 0))

        # --- 2. Hero Section ---
        hero_frame = tk.Frame(frame, bg=self.BG_MAIN)
        hero_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(hero_frame, text="WELCOME", font=("Helvetica", 65),
                 bg=self.BG_MAIN, fg=self.ACCENT).pack(pady=(0, 10))

        desc = "Your all-in-one event planning assistant app.\nPlan. Track. Celebrate."
        tk.Label(hero_frame, text=desc, font=("Arial", 14),
                 bg=self.BG_MAIN, fg=self.FG_TEXT, justify="center").pack(pady=(0, 40))

        main_join_btn = tk.Button(hero_frame, text="START NOW", font=("Arial", 14, "bold"),
                                  bg=self.BG_CARD, fg=self.ACCENT,
                                  activebackground=self.ACCENT, activeforeground="white",
                                  width=20, height=2, bd=0, relief="flat", cursor="hand2",
                                  highlightthickness=2, highlightbackground=self.ACCENT,
                                  command=lambda: (
                                      self.switch("Event Manager Pro", self.page_home),
                                      self.navbar.pack(side="bottom", fill="x")
                                  ))
        main_join_btn.pack()
        self.add_hover(main_join_btn, self.BG_CARD, self.HOVER)

    def build_about_page(self):
        frame = self.page_about
        container = tk.Frame(frame, bg=self.BG_MAIN)
        container.pack(expand=True, fill="both", padx=100, pady=50)

        card = tk.Frame(container, bg=self.BG_CARD, padx=40, pady=40)
        card.pack(fill="both", expand=True)

        tk.Label(card, text="Our Story", font=("Arial", 22, "bold"), bg=self.BG_CARD, fg=self.ACCENT).pack(anchor="w",
                                                                                                           pady=(0, 20))
        about_text = ("Event Manager Pro was born out of a passion for organization and celebration. "
                      "We believe that planning an event should be just as enjoyable as attending it.\n\n"
                      "Our tools are designed to streamline the chaos of guest lists, budgets, "
                      "and timelines into a simple, beautiful interface.")

        tk.Label(card, text=about_text, font=("Arial", 12), bg=self.BG_CARD, fg=self.FG_TEXT,
                 justify="left", wraplength=700).pack(anchor="w")

        tk.Button(card, text="← Back to Home", font=("Arial", 11), bg=self.BG_MAIN, fg=self.FG_TEXT, bd=0,
                  command=lambda: self.switch("", self.page_welcome)).pack(anchor="w", pady=(40, 0))

    def build_contact_page(self):
        frame = self.page_contact
        container = tk.Frame(frame, bg=self.BG_MAIN)
        container.pack(expand=True, fill="both", padx=100, pady=50)

        left_side = tk.Frame(container, bg=self.BG_MAIN)
        left_side.pack(side="left", fill="both", expand=True, padx=(0, 20))

        right_side = tk.Frame(container, bg=self.BG_CARD, padx=30, pady=30)
        right_side.pack(side="right", fill="both", expand=True)

        tk.Label(left_side, text="Get in Touch", font=("Arial", 28, "bold"), bg=self.BG_MAIN, fg=self.ACCENT).pack(
            anchor="w", pady=(0, 10))
        tk.Label(left_side, text="We'd love to hear from you!", font=("Arial", 14), bg=self.BG_MAIN,
                 fg=self.FG_TEXT).pack(anchor="w", pady=(0, 30))

        details = "📍 Kuala Lumpur, Malaysia\n📞 +60 11-1295 1447\n📧 support@eventpro.com"
        tk.Label(left_side, text=details, font=("Arial", 12), bg=self.BG_MAIN, fg=self.FG_TEXT, justify="left").pack(
            anchor="w")

        tk.Button(left_side, text="← Back to Home", font=("Arial", 11, "bold"), bg=self.BG_MAIN, fg=self.ACCENT,
                  bd=0,
                  command=lambda: self.switch("", self.page_welcome)).pack(anchor="w", pady=(50, 0))

        tk.Label(right_side, text="Send a Message", font=("Arial", 16, "bold"), bg=self.BG_CARD, fg=self.FG_TEXT).pack(
            anchor="w", pady=(0, 20))

        tk.Label(right_side, text="Name", bg=self.BG_CARD, font=("Arial", 10, "bold")).pack(anchor="w")
        ttk.Entry(right_side, font=("Arial", 12)).pack(fill="x", pady=(5, 15))

        tk.Label(right_side, text="Email", bg=self.BG_CARD, font=("Arial", 10, "bold")).pack(anchor="w")
        ttk.Entry(right_side, font=("Arial", 12)).pack(fill="x", pady=(5, 15))

        tk.Label(right_side, text="Message", bg=self.BG_CARD, font=("Arial", 10, "bold")).pack(anchor="w")
        tk.Text(right_side, height=5, font=("Arial", 10), bg=self.INPUT_BG, bd=1).pack(fill="x", pady=(5, 15))

        ttk.Button(right_side, text="Send Message", style="Primary.TButton",
                   command=lambda: messagebox.showinfo("Sent", "We have received your message!")).pack(fill="x")

    def build_faq_page(self):
        frame = self.page_faq
        canvas = tk.Canvas(frame, bg=self.BG_MAIN, highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.BG_MAIN)

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        canvas.create_window((150, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=50, pady=20)
        scrollbar.pack(side="right", fill="y")

        tk.Button(scrollable_frame, text="← Back to Home", font=("Arial", 11), bg=self.BG_MAIN, fg=self.ACCENT, bd=0,
                  command=lambda: self.switch("", self.page_welcome)).pack(anchor="w", pady=(20, 10))

        faqs = [
            ("Is Event Manager Pro free?",
             "Yes! The core features including guest management, budgeting, and tasks are completely free to use."),
            ("Does my data save automatically?",
             "Yes. All data is saved locally on your computer as soon as you add an item."),
            ("Can I export my guest list?",
             "Currently, we only support in-app viewing, but an export to CSV feature is coming soon!"),
            ("How do I reset my data?",
             "Go to Settings > Caution Zone > Reset All Data. Be careful, this cannot be undone.")
        ]

        for q, a in faqs:
            item_frame = tk.Frame(scrollable_frame, bg=self.BG_CARD, padx=20, pady=20)
            item_frame.pack(fill="x", pady=10, ipadx=20)
            tk.Label(item_frame, text=q, font=("Arial", 14, "bold"), bg=self.BG_CARD, fg=self.ACCENT).pack(anchor="w")
            tk.Label(item_frame, text=a, font=("Arial", 12), bg=self.BG_CARD, fg=self.FG_TEXT, wraplength=700,
                     justify="left").pack(anchor="w", pady=(5, 0))

    def build_register_page(self):
        frame = self.page_register
        container = tk.Frame(frame, bg=self.BG_MAIN)
        container.place(relx=0.5, rely=0.5, anchor="center")

        card = tk.Frame(container, bg=self.BG_CARD, padx=40, pady=40, bd=1, relief="solid")
        card.pack()

        tk.Label(card, text="BECOME A MEMBER", font=("Arial", 24, "bold"),
                 bg=self.BG_CARD, fg=self.ACCENT).pack(pady=(0, 20))

        tk.Label(card, text="Join Event Manager Pro for exclusive updates.",
                 font=("Arial", 12), bg=self.BG_CARD, fg="#888").pack(pady=(0, 30))

        tk.Label(card, text="Full Name", bg=self.BG_CARD, fg=self.FG_TEXT,
                 font=("Arial", 11, "bold")).pack(anchor="w")
        self.reg_name = ttk.Entry(card, font=("Arial", 12), width=35)
        self.reg_name.pack(pady=(5, 15))

        tk.Label(card, text="Phone Number", bg=self.BG_CARD, fg=self.FG_TEXT,
                 font=("Arial", 11, "bold")).pack(anchor="w")
        self.reg_phone = ttk.Entry(card, font=("Arial", 12), width=35)
        self.reg_phone.pack(pady=(5, 15))

        tk.Label(card, text="Email Address", bg=self.BG_CARD, fg=self.FG_TEXT,
                 font=("Arial", 11, "bold")).pack(anchor="w")
        self.reg_email = ttk.Entry(card, font=("Arial", 12), width=35)
        self.reg_email.pack(pady=(5, 25))

        btn_register = tk.Button(card, text="CREATE ACCOUNT", font=("Arial", 12, "bold"),
                                 bg=self.ACCENT, fg="white", bd=0, padx=20, pady=10, cursor="hand2",
                                 activebackground="#D81B60", activeforeground="white",
                                 command=self.submit_registration)
        btn_register.pack(fill="x", pady=5)

        btn_back = tk.Button(card, text="Cancel", font=("Arial", 11),
                             bg=self.BG_CARD, fg="#888", bd=0, cursor="hand2",
                             command=lambda: self.switch("", self.page_welcome))
        btn_back.pack(pady=10)

    def submit_registration(self):
        name = self.reg_name.get().strip()
        phone = self.reg_phone.get().strip()
        email = self.reg_email.get().strip()

        # 1. Check for empty fields
        if not name or not phone or not email:
            messagebox.showwarning("Missing Info", "Please fill in all fields.")
            return

        # 2. Validate Phone Number (Must be digits only AND exactly 11 characters)
        if not phone.isdigit():
            messagebox.showerror("Invalid Phone", "Phone number must contain numbers only.")
            return

        if len(phone) != 11:
            messagebox.showerror("Invalid Phone", "Phone number must be exactly 11 digits.")
            return

        # 3. Validate Email (Must look like an email address)
        # This regex checks for: chars + @ + chars + . + chars
        email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

        if not re.match(email_pattern, email):
            messagebox.showerror("Invalid Email", "Please enter a valid email address (e.g., name@gmail.com).")
            return

        # 4. Save Data (Only runs if all checks above pass)
        try:
            with open("members.txt", "a") as f:
                f.write(f"{datetime.now()} | {name} | {phone} | {email}\n")

            messagebox.showinfo("Success", f"Welcome, {name}!\nYour account has been created.")

            # Clear fields and redirect
            self.reg_name.delete(0, tk.END)
            self.reg_phone.delete(0, tk.END)
            self.reg_email.delete(0, tk.END)
            self.switch("Event Manager Pro", self.page_home)
            self.navbar.pack(side="bottom", fill="x")

        except Exception as e:
            messagebox.showerror("Error", f"Could not save data: {e}")

    def build_home_page(self):
        frame = self.page_home
        center_frame = tk.Frame(frame, bg=self.BG_MAIN)
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        def box_button(text, icon, target_title, target_page, row, col):
            border_frame = tk.Frame(center_frame, bg=self.ACCENT, padx=2, pady=2)
            border_frame.grid(row=row, column=col, padx=30, pady=30)

            btn = tk.Button(border_frame, text=f"{icon}\n{text}", font=("Arial", 17, "bold"),
                            bg=self.BG_CARD, fg=self.ACCENT,
                            activebackground=self.HOVER, activeforeground=self.ACCENT,
                            width=25, height=6, bd=0, relief="flat", cursor="hand2",
                            command=lambda: self.switch(target_title, target_page))
            btn.pack()
            self.add_hover(btn, self.BG_CARD, self.HOVER)
            return btn

        box_button("Guest List", "👥", "👥 Guest List Manager", self.page_guest_list, 0, 0)
        box_button("Checklist", "✅", "✅ Task Checklist", self.page_task, 0, 1)
        box_button("Budget", "💰", "💰 Budget Tracker", self.page_budget, 1, 0)
        box_button("Timer", "⏳", "⏳ Countdown Timer", self.page_timer, 1, 1)

    def build_task_page(self):
        frame = self.page_task

        tk.Button(frame, text="← Back", font=("Arial", 11, "bold"),
                  bg=self.BG_MAIN, fg=self.ACCENT, bd=0, cursor="hand2",
                  command=lambda: self.switch("Event Manager Pro", self.page_home)).pack(anchor="w", padx=20, pady=10)

        main_container = tk.Frame(frame, bg=self.BG_MAIN)
        main_container.pack(fill=tk.BOTH, expand=True, padx=60, pady=(0, 40))

        self.task_card = tk.Frame(main_container, bg=self.BG_CARD)
        self.task_card.pack(fill=tk.BOTH, expand=True)

        header_frame = tk.Frame(self.task_card, bg=self.BG_CARD)
        header_frame.pack(fill=tk.X, padx=40, pady=(30, 20))

        tk.Label(header_frame, text="My Tasks", font=("Arial", 24, "bold"),
                 bg=self.BG_CARD, fg=self.FG_TEXT).pack(side=tk.LEFT)

        self.add_task_btn = tk.Button(header_frame, text="＋ New Task", command=self.task_show_add_frame,
                                      bg=self.SUCCESS, fg="white", font=("Arial", 11, "bold"),
                                      padx=20, pady=8, bd=0, cursor="hand2")
        self.add_task_btn.pack(side=tk.RIGHT)

        tk.Frame(self.task_card, bg="#EEEEEE", height=2).pack(fill="x", padx=40)

        self.task_main_content = tk.Frame(self.task_card, bg=self.BG_CARD)
        self.task_main_content.pack(fill=tk.BOTH, expand=True, padx=40, pady=20)

        self.task_list_frame = tk.Frame(self.task_main_content, bg=self.BG_CARD)
        scrollbar = ttk.Scrollbar(self.task_list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_listbox = tk.Listbox(
            self.task_list_frame, selectmode=tk.SINGLE, font=("Arial", 14),
            bg=self.BG_CARD, fg=self.FG_TEXT,
            selectbackground=self.HOVER, selectforeground=self.FG_TEXT,
            bd=0, highlightthickness=0, yscrollcommand=scrollbar.set,
            activestyle="none"
        )
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)
        self.task_list_frame.pack(fill=tk.BOTH, expand=True)

        self.task_add_frame = tk.Frame(self.task_main_content, bg=self.BG_CARD)
        tk.Label(self.task_add_frame, text="What needs to be done?", font=("Arial", 16, "bold"),
                 bg=self.BG_CARD, fg=self.ACCENT).pack(pady=(10, 10), anchor="w")

        self.task_input_text = tk.Text(self.task_add_frame, height=5, font=("Arial", 14),
                                       bg=self.INPUT_BG, fg=self.FG_TEXT, bd=1, relief="solid",
                                       padx=10, pady=10)
        self.task_input_text.pack(fill="x", pady=10)

        add_btns = tk.Frame(self.task_add_frame, bg=self.BG_CARD)
        add_btns.pack(fill="x", pady=10)
        tk.Button(add_btns, text="Save Task", command=self.task_confirm_add,
                  bg=self.SUCCESS, fg="white", font=("Arial", 12, "bold"), bd=0, padx=20, pady=5).pack(side=tk.LEFT)
        tk.Button(add_btns, text="Cancel", command=self.task_show_list,
                  bg="#EEE", fg="#333", font=("Arial", 12), bd=0, padx=20, pady=5).pack(side=tk.LEFT, padx=10)

        self.task_deadline_frame = tk.Frame(self.task_main_content, bg=self.BG_CARD)
        tk.Label(self.task_deadline_frame, text="Set Deadline", font=("Arial", 16, "bold"),
                 bg=self.BG_CARD, fg=self.ACCENT).pack(pady=20)

        date_frame = tk.Frame(self.task_deadline_frame, bg=self.BG_CARD)
        date_frame.pack(pady=10)

        current_year = datetime.now().year
        self.task_year_var = tk.StringVar(value=str(current_year))
        self.task_month_var = tk.StringVar(value=str(datetime.now().month).zfill(2))
        self.task_day_var = tk.StringVar(value=str(datetime.now().day).zfill(2))
        self.task_hour_var = tk.StringVar(value=str(datetime.now().hour).zfill(2))
        self.task_min_var = tk.StringVar(value=str(datetime.now().minute).zfill(2))

        ttk.Combobox(date_frame, textvariable=self.task_year_var,
                     values=[str(y) for y in range(current_year, current_year + 5)], width=6, font=("Arial", 12)).grid(
            row=0, column=0, padx=5)
        ttk.Combobox(date_frame, textvariable=self.task_month_var, values=[str(m).zfill(2) for m in range(1, 13)],
                     width=4, font=("Arial", 12)).grid(row=0, column=1, padx=5)
        ttk.Combobox(date_frame, textvariable=self.task_day_var, values=[str(d).zfill(2) for d in range(1, 32)],
                     width=4, font=("Arial", 12)).grid(row=0, column=2, padx=5)

        time_frame = tk.Frame(self.task_deadline_frame, bg=self.BG_CARD)
        time_frame.pack(pady=10)
        ttk.Combobox(time_frame, textvariable=self.task_hour_var, values=[str(h).zfill(2) for h in range(0, 24)],
                     width=4, font=("Arial", 12)).grid(row=0, column=0, padx=5)
        tk.Label(time_frame, text=":", bg=self.BG_CARD, font=("Arial", 12, "bold")).grid(row=0, column=1)
        ttk.Combobox(time_frame, textvariable=self.task_min_var, values=[str(m).zfill(2) for m in range(0, 60)],
                     width=4, font=("Arial", 12)).grid(row=0, column=2, padx=5)

        deadline_btns = tk.Frame(self.task_deadline_frame, bg=self.BG_CARD)
        deadline_btns.pack(pady=20)
        tk.Button(deadline_btns, text="Save Date", command=self.task_confirm_deadline, bg=self.ACCENT, fg="white",
                  font=("Arial", 12, "bold"), bd=0, padx=20, pady=5).pack(side=tk.LEFT)
        tk.Button(deadline_btns, text="Cancel", command=self.task_show_list, bg="#EEE", fg="#333", font=("Arial", 12),
                  bd=0, padx=20, pady=5).pack(side=tk.LEFT, padx=10)

        self.footer_frame = tk.Frame(self.task_card, bg="#FAFAFA", height=80)
        self.footer_frame.pack(fill=tk.X, side=tk.BOTTOM)

        action_inner = tk.Frame(self.footer_frame, bg="#FAFAFA")
        action_inner.pack(pady=20)

        def make_action_btn(txt, cmd, color, icon=""):
            return tk.Button(action_inner, text=f"{icon} {txt}", command=cmd,
                             bg=color, fg="white", font=("Arial", 11, "bold"),
                             bd=0, padx=15, pady=8, cursor="hand2")

        make_action_btn("Done", self.task_mark_done, self.SUCCESS, "✓").pack(side=tk.LEFT, padx=10)
        make_action_btn("Undo", self.task_undo_done, "#FF9800", "↺").pack(side=tk.LEFT, padx=10)
        make_action_btn("Deadline", self.task_show_deadline, self.ACCENT, "⏰").pack(side=tk.LEFT, padx=10)
        make_action_btn("Delete", self.task_delete, self.DANGER, "✕").pack(side=tk.LEFT, padx=10)

        self.task_refresh_list()

    def task_refresh_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.task_manager.tasks:
            status = "✅" if task["done"] else "⬜"
            deadline = task.get("time", "No deadline")
            content = task['content']
            if len(content) > 60: content = content[:60] + "..."
            task_text = f"{status} {content} | {deadline}"
            self.task_listbox.insert(tk.END, task_text)
            self.task_listbox.itemconfig(tk.END, fg=self.SUCCESS if task["done"] else self.FG_TEXT)

    def task_show_list(self):
        self.task_add_frame.pack_forget()
        self.task_deadline_frame.pack_forget()
        self.task_list_frame.pack(fill=tk.BOTH, expand=True)
        self.footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        self.add_task_btn.pack(side=tk.RIGHT)

    def task_show_add_frame(self):
        self.task_list_frame.pack_forget()
        self.task_deadline_frame.pack_forget()
        self.task_add_frame.pack(fill=tk.BOTH, expand=True)
        self.task_input_text.delete(1.0, tk.END)
        self.task_input_text.focus()
        self.footer_frame.pack_forget()
        self.add_task_btn.pack_forget()

    def task_confirm_add(self):
        content = self.task_input_text.get(1.0, tk.END).strip()
        if not content:
            messagebox.showwarning("Warning", "Please enter a task!")
            return
        if self.task_manager.add_task(content):
            self.task_refresh_list()
            self.task_show_list()
        else:
            messagebox.showerror("Error", "Failed to save task")

    def task_show_deadline(self):
        sel = self.task_listbox.curselection()
        if not sel:
            messagebox.showwarning("Warning", "Select a task first!")
            return
        self.task_selected_idx = sel[0]
        self.task_list_frame.pack_forget()
        self.task_add_frame.pack_forget()
        self.task_deadline_frame.pack(fill=tk.BOTH, expand=True)
        self.footer_frame.pack_forget()
        self.add_task_btn.pack_forget()

    def task_confirm_deadline(self):
        date_str = f"{self.task_year_var.get()}-{self.task_month_var.get()}-{self.task_day_var.get()} {self.task_hour_var.get()}:{self.task_min_var.get()}"
        if self.task_manager.update_deadline(self.task_selected_idx, date_str):
            self.task_refresh_list()
            self.task_show_list()

    def task_mark_done(self):
        sel = self.task_listbox.curselection()
        if not sel:
            messagebox.showwarning("Warning", "Select a task first!")
            return
        if sel:
            self.task_manager.toggle_done(sel[0], True)
            self.task_refresh_list()

    def task_undo_done(self):
        sel = self.task_listbox.curselection()
        if not sel:
            messagebox.showwarning("Warning", "Select a task first!")
            return
        if sel:
            self.task_manager.toggle_done(sel[0], False)
            self.task_refresh_list()

    def task_delete(self):
        sel = self.task_listbox.curselection()
        if not sel:
            messagebox.showwarning("Warning", "Select a task first!")
            return
        if messagebox.askyesno("Confirm", "Delete selected task?"):
            self.task_manager.delete_task(sel[0])
            self.task_refresh_list()

    # ------------------------------
    # GUEST LIST PAGE
    # ------------------------------
    def build_guest_list_page(self):
        frame = self.page_guest_list
        # Removed local set, using backend manager now

        tk.Button(frame, text="← Back", font=("Arial", 11, "bold"),
                  bg=self.BG_MAIN, fg=self.ACCENT, bd=0, cursor="hand2",
                  command=lambda: self.switch("Event Manager Pro", self.page_home)).pack(anchor="w", padx=20,
                                                                                                pady=10)

        main_container = tk.Frame(frame, bg=self.BG_MAIN)
        main_container.pack(fill=tk.BOTH, expand=True, padx=50, pady=(0, 20))

        input_frame = tk.LabelFrame(main_container, text="Guest Controls", bg=self.BG_MAIN, fg=self.ACCENT,
                                    font=("Arial", 12, "bold"))
        input_frame.pack(fill=tk.X, pady=10, padx=5)

        tk.Label(input_frame, text="Name:", fg=self.FG_TEXT, bg=self.BG_MAIN, font=("Arial", 12)).grid(row=0, column=0,
                                                                                                       pady=10, padx=10)
        self.name_entry = ttk.Entry(input_frame, width=30, font=("Arial", 12))
        self.name_entry.grid(row=0, column=1, padx=10)

        tk.Label(input_frame, text="RSVP:", fg=self.FG_TEXT, bg=self.BG_MAIN, font=("Arial", 12)).grid(row=0, column=2,
                                                                                                       pady=10, padx=10)
        self.rsvp_var = tk.StringVar(value="Not Responded")
        ttk.Combobox(input_frame, textvariable=self.rsvp_var, values=["Not Responded", "Yes", "No", "Maybe"],
                     state="readonly", width=20, font=("Arial", 12)).grid(row=0, column=3, padx=10)

        ttk.Button(input_frame, text="Add Guest", style="Success.TButton", command=self.add_guest).grid(row=0, column=4,
                                                                                                        padx=10)
        ttk.Button(input_frame, text="Delete Selected", style="Danger.TButton", command=self.delete_guest).grid(row=0,
                                                                                                                column=5,
                                                                                                                padx=10)

        self.tree = ttk.Treeview(main_container, columns=("Name", "RSVP"), show="headings", height=15)
        self.tree.heading("Name", text="Guest Name")
        self.tree.heading("RSVP", text="RSVP Status")
        self.tree.column("Name", width=400, anchor="w")
        self.tree.column("RSVP", width=200, anchor="center")
        self.tree.pack(fill=tk.BOTH, expand=True, pady=10, padx=5)

        self.msg_label = tk.Label(main_container, text="", fg=self.DANGER, bg=self.BG_MAIN, font=("Arial", 12))
        self.msg_label.pack(pady=5)

        # Load existing guests
        self.refresh_guest_list()

    def show_message(self, text, color=None):
        self.msg_label.config(text=text, fg=self.SUCCESS if color == "green" else self.DANGER)

    def refresh_guest_list(self):
        # Clear tree
        for item in self.tree.get_children():
            self.tree.delete(item)
        # Load from backend
        for guest in self.guest_manager.guests:
            self.tree.insert("", "end", values=(guest['name'], guest['rsvp']))

    def add_guest(self):
        name = self.name_entry.get().strip()
        rsvp = self.rsvp_var.get()

        # 1. Check if empty
        if not name:
            messagebox.showwarning("Input Error", "Guest name cannot be empty.")
            return

        # 2. Check for invalid symbols
        # Pattern explanation:
        # ^       = Start of string
        # a-zA-Z  = Alphabets
        # \s      = Spaces
        # /       = Forward slash (for A/L, A/P)
        # +$      = Until end of string
        if not re.match(r"^[a-zA-Z\s/]+$", name):
            messagebox.showerror("Invalid Name",
                                 "Name contains invalid characters.\n"
                                 "Only letters, spaces, and '/' are allowed.")
            return

        # 3. Add to backend if validation passes
        success, msg = self.guest_manager.add_guest(name, rsvp)

        if success:
            self.refresh_guest_list()
            self.name_entry.delete(0, tk.END)
            self.show_message(f"Successfully added: {name}", "green")
        else:
            messagebox.showerror("Error", msg)

    def delete_guest(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select a guest to delete.")
            return

        values = self.tree.item(selected[0])["values"]
        original_name = values[0]

        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to remove '{original_name}'?"):
            if self.guest_manager.delete_guest(original_name):
                self.refresh_guest_list()
                self.show_message(f"Deleted: {original_name}", "green")
            else:
                self.show_message("Error deleting guest")

    # ------------------------------
    # BUDGET PAGE
    # ------------------------------
    def build_budget_page(self):
        frame = self.page_budget

        tk.Button(frame, text="← Back", font=("Arial", 11, "bold"),
                  bg=self.BG_MAIN, fg=self.ACCENT, bd=0, cursor="hand2",
                  command=lambda: self.switch("Event Manager Pro", self.page_home)).pack(anchor="w", padx=20,
                                                                                                pady=10)

        main_frame = tk.Frame(frame, bg=self.BG_MAIN)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=(0, 20))

        add_frame = tk.LabelFrame(main_frame, text="Add Budget Item", bg=self.BG_CARD, fg=self.ACCENT,
                                  font=("Arial", 12, "bold"))
        add_frame.pack(fill=tk.X, pady=10)
        input_frame = tk.Frame(add_frame, bg=self.BG_CARD)
        input_frame.pack(fill=tk.X, padx=20, pady=20)

        tk.Label(input_frame, text="Category:", bg=self.BG_CARD, fg=self.FG_TEXT, font=("Arial", 12)).grid(row=0,
                                                                                                           column=0,
                                                                                                           sticky='w')
        self.cat_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.cat_var, width=25, font=("Arial", 12)).grid(row=0, column=1, padx=10)
        tk.Label(input_frame, text="Amount ($):", bg=self.BG_CARD, fg=self.FG_TEXT, font=("Arial", 12)).grid(row=0,
                                                                                                             column=2,
                                                                                                             sticky='w',
                                                                                                             padx=(20,
                                                                                                                   0))
        self.amt_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.amt_var, width=15, font=("Arial", 12)).grid(row=0, column=3, padx=10)
        ttk.Button(input_frame, text="Add Item", command=self.add_budget_item, style="Success.TButton").grid(row=0,
                                                                                                             column=4,
                                                                                                             padx=20)

        self.budget_summary_frame = tk.LabelFrame(main_frame, text="Total Summary", bg=self.BG_CARD, fg=self.ACCENT,
                                                  font=("Arial", 12, "bold"))
        self.budget_summary_frame.pack(fill=tk.X, pady=10)

        items_frame = tk.LabelFrame(main_frame, text="Expense Items", bg=self.BG_CARD, fg=self.ACCENT,
                                    font=("Arial", 12, "bold"))
        items_frame.pack(fill=tk.BOTH, expand=True)

        self.budget_canvas = tk.Canvas(items_frame, bg=self.BG_CARD, highlightthickness=0)
        scrollbar = ttk.Scrollbar(items_frame, orient="vertical", command=self.budget_canvas.yview)
        self.budget_scroll_frame = tk.Frame(self.budget_canvas, bg=self.BG_CARD)
        self.budget_scroll_frame.bind("<Configure>", lambda e: self.budget_canvas.configure(
            scrollregion=self.budget_canvas.bbox("all")))
        self.budget_canvas.create_window((0, 0), window=self.budget_scroll_frame, anchor="nw", width=900)
        self.budget_canvas.configure(yscrollcommand=scrollbar.set)
        self.budget_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.refresh_budget_display()

    def add_budget_item(self):
        cat = self.cat_var.get().strip()
        amt = self.amt_var.get().strip()

        if not cat or not amt:
            return

        try:
            # Convert to float to check value
            amount_val = float(amt)

            # Check for negative numbers
            if amount_val < 0:
                messagebox.showerror("Error", "Planned amount cannot be negative.")
                return

            # If valid, proceed to add
            self.tracker.add_budget_item(cat, amt)
            self.cat_var.set("")
            self.amt_var.set("")
            self.refresh_budget_display()

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")

    def refresh_budget_display(self):
        for w in self.budget_summary_frame.winfo_children(): w.destroy()
        for w in self.budget_scroll_frame.winfo_children(): w.destroy()

        summary = self.tracker.get_budget_summary()

        if not summary['has_data']:
            tk.Label(self.budget_summary_frame, text="No items yet", bg=self.BG_CARD, fg="#aaa",
                     font=("Arial", 12)).pack(pady=10)
            return

        total_diff = summary['total_difference']
        diff_color = self.DANGER if total_diff > 0 else self.SUCCESS

        summary_row = tk.Frame(self.budget_summary_frame, bg=self.BG_CARD)
        summary_row.pack(pady=10)

        tk.Label(summary_row, text=f"Planned: ${summary['total_planned']:.2f}",
                 bg=self.BG_CARD, fg=self.FG_TEXT, font=("Arial", 14, "bold")).pack(side=tk.LEFT, padx=10)

        tk.Label(summary_row, text="|", bg=self.BG_CARD, fg="#ccc", font=("Arial", 14)).pack(side=tk.LEFT)

        tk.Label(summary_row, text=f"Actual: ${summary['total_actual']:.2f}",
                 bg=self.BG_CARD, fg=self.FG_TEXT, font=("Arial", 14, "bold")).pack(side=tk.LEFT, padx=10)

        tk.Label(summary_row, text="|", bg=self.BG_CARD, fg="#ccc", font=("Arial", 14)).pack(side=tk.LEFT)

        tk.Label(summary_row, text=f"Difference: ${total_diff:.2f}",
                 bg=self.BG_CARD, fg=diff_color, font=("Arial", 14, "bold")).pack(side=tk.LEFT, padx=10)

        for item in summary['items']:
            f = tk.Frame(self.budget_scroll_frame, bg=self.BG_CARD, pady=8)
            f.pack(fill=tk.X, padx=10)

            item_diff = item['actual_amount'] - item['planned_amount']
            item_color = self.DANGER if item_diff > 0 else self.SUCCESS

            tk.Label(f, text=f"{item['category']}", bg=self.BG_CARD, fg=self.FG_TEXT,
                     font=("Arial", 12, "bold"), width=15, anchor="w").pack(side=tk.LEFT)

            tk.Label(f, text=f"Plan: ${item['planned_amount']:.0f}", bg=self.BG_CARD, fg="#888",
                     font=("Arial", 11), width=10, anchor="w").pack(side=tk.LEFT)

            tk.Label(f, text=f"Act: ${item['actual_amount']:.0f}", bg=self.BG_CARD, fg="#888",
                     font=("Arial", 11), width=10, anchor="w").pack(side=tk.LEFT)

            tk.Label(f, text=f"Diff: ${item_diff:.0f}", bg=self.BG_CARD, fg=item_color,
                     font=("Arial", 11, "bold"), width=10, anchor="w").pack(side=tk.LEFT)

            ttk.Button(f, text="X", style="Danger.TButton", width=3,
                       command=lambda i=item['id']: self.delete_budget_item(i)).pack(side=tk.RIGHT, padx=5)

            ttk.Button(f, text="Track Spending", style="Primary.TButton",
                       command=lambda i=item['id']: self.update_budget_item(i)).pack(side=tk.RIGHT, padx=5)

            tk.Frame(self.budget_scroll_frame, bg="#EEE", height=1).pack(fill="x", padx=10)

    def update_budget_item(self, iid):
        amt = simpledialog.askstring("Update", "Actual Amount Spent ($):")

        if amt is not None:  # Check if user didn't press Cancel
            try:
                # Convert to float to check value
                actual_val = float(amt)

                # Check for negative numbers
                if actual_val < 0:
                    messagebox.showerror("Error", "Actual amount cannot be negative.")
                    return

                self.tracker.update_actual_spending(iid, amt)
                self.refresh_budget_display()

            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number.")
            except Exception:
                pass

    def delete_budget_item(self, iid):
        self.tracker.delete_budget_item(iid)
        self.refresh_budget_display()

    # ------------------
    # TIMER PAGE
    # ------------------
    def build_timer_page(self):
        frame = self.page_timer

        tk.Button(frame, text="← Back", font=("Arial", 11, "bold"),
                  bg=self.BG_MAIN, fg=self.ACCENT, bd=0, cursor="hand2",
                  command=lambda: self.switch("Event Manager Pro", self.page_home)).pack(anchor="w", padx=20,
                                                                                                pady=10)

        main = tk.Frame(frame, bg=self.BG_MAIN)
        main.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(main, text="Event Name", bg=self.BG_MAIN, fg=self.FG_TEXT, font=("Arial", 12)).pack(anchor="w")
        self.timer_name = tk.StringVar()
        ttk.Entry(main, textvariable=self.timer_name, width=40, font=("Arial", 14)).pack(fill=tk.X, pady=(5, 20))

        tk.Label(main, text="Event Date", bg=self.BG_MAIN, fg=self.FG_TEXT, font=("Arial", 12)).pack(anchor="w")

        date_frame = tk.Frame(main, bg=self.BG_MAIN)
        date_frame.pack(anchor="w", pady=5)

        current_year = datetime.now().year
        self.timer_year_var = tk.StringVar(value=str(current_year))
        self.timer_month_var = tk.StringVar(value=str(datetime.now().month).zfill(2))
        self.timer_day_var = tk.StringVar(value=str(datetime.now().day).zfill(2))

        ttk.Combobox(date_frame, textvariable=self.timer_year_var,
                     values=[str(y) for y in range(current_year, current_year + 10)],
                     width=6, font=("Arial", 12), state="readonly").pack(side=tk.LEFT, padx=(0, 10))

        ttk.Combobox(date_frame, textvariable=self.timer_month_var,
                     values=[str(m).zfill(2) for m in range(1, 13)],
                     width=4, font=("Arial", 12), state="readonly").pack(side=tk.LEFT, padx=(0, 10))

        ttk.Combobox(date_frame, textvariable=self.timer_day_var,
                     values=[str(d).zfill(2) for d in range(1, 32)],
                     width=4, font=("Arial", 12), state="readonly").pack(side=tk.LEFT)

        btn_f = tk.Frame(main, bg=self.BG_MAIN)
        btn_f.pack(pady=30)

        ttk.Button(btn_f, text="Set Event Date", command=self.timer_set, style="Primary.TButton").pack(side=tk.LEFT,
                                                                                                       padx=10)
        ttk.Button(btn_f, text="Clear Timer", command=self.timer_clear, style="Danger.TButton").pack(side=tk.LEFT,
                                                                                                     padx=10)

        self.display_box = tk.Frame(main, bg=self.BG_CARD, relief="groove", bd=2, padx=20, pady=20)
        self.display_box.pack(fill="x", pady=20)

        self.lbl_name = tk.Label(self.display_box, text="", font=("Arial", 14, "bold"),
                                 bg=self.BG_CARD, fg=self.FG_TEXT)
        self.lbl_name.pack(pady=(0, 5))

        self.lbl_count = tk.Label(self.display_box, text="No Event Set", font=("Arial", 40, "bold"),
                                  bg=self.BG_CARD, fg=self.ACCENT)
        self.lbl_count.pack()

        self.lbl_date = tk.Label(self.display_box, text="", font=("Arial", 10),
                                 bg=self.BG_CARD, fg="#888")
        self.lbl_date.pack(pady=(5, 0))

        self.timer_load()

    def timer_load(self):
        info = self.timer.get_countdown_info()

        if info['has_event']:
            self.timer_name.set(info['event_name'])
            d = info['event_date']
            self.timer_year_var.set(str(d.year))
            self.timer_month_var.set(str(d.month).zfill(2))
            self.timer_day_var.set(str(d.day).zfill(2))

            self.lbl_name.config(text=info['event_name'].upper())
            self.lbl_name.pack(pady=(0, 5))

            days = info['days_remaining']
            if days == 0:
                txt = "TODAY!"
                color = self.ACCENT
            elif days < 0:
                txt = "PASSED"
                color = "#888"
            else:
                txt = f"{days} DAYS LEFT"
                color = self.ACCENT

            self.lbl_count.config(text=txt, fg=color, font=("Arial", 40, "bold"))

            nice_date = d.strftime("%B %d, %Y")
            self.lbl_date.config(text=f"Target: {nice_date}")
            self.lbl_date.pack(pady=(5, 0))

        else:
            self.lbl_name.config(text="")
            self.lbl_name.pack_forget()

            self.lbl_count.config(text="No Event Set", fg=self.ACCENT, font=("Arial", 40, "bold"))

            self.lbl_date.config(text="")
            self.lbl_date.pack_forget()

    def timer_set(self):
        try:
            y = int(self.timer_year_var.get())
            m = int(self.timer_month_var.get())
            d = int(self.timer_day_var.get())

            new_date = date(y, m, d)
            success, msg = self.timer.set_event(self.timer_name.get(), new_date)

            if success:
                self.timer_load()
            else:
                messagebox.showerror("Error", msg)

        except ValueError:
            messagebox.showerror("Error", "Invalid Date Selection (e.g., Feb 30 does not exist)")

    def timer_clear(self):
        self.timer.clear_event()
        self.timer_name.set("")
        today = datetime.now()
        self.timer_year_var.set(str(today.year))
        self.timer_month_var.set(str(today.month).zfill(2))
        self.timer_day_var.set(str(today.day).zfill(2))
        self.timer_load()

    # ------------------------------
    # SETTINGS PAGE
    # ------------------------------
    def build_settings_page(self):
        frame = self.page_settings

        tk.Button(frame, text="← Back", font=("Arial", 11, "bold"),
                  bg=self.BG_MAIN, fg=self.ACCENT, bd=0, cursor="hand2",
                  command=lambda: self.switch("Event Manager Pro", self.page_home)).pack(anchor="w", padx=20,
                                                                                                pady=10)

        container = tk.Frame(frame, bg=self.BG_MAIN)
        container.pack(expand=True, fill="both", pady=(10, 50), padx=100)

        fb_frame = tk.LabelFrame(container, text="Support & Feedback", bg=self.BG_CARD, fg=self.ACCENT,
                                 font=("Arial", 14, "bold"))
        fb_frame.pack(fill="x", pady=20, padx=10)

        tk.Label(fb_frame, text="Found a bug or have a suggestion? Let us know!", bg=self.BG_CARD, fg="#888",
                 font=("Arial", 12)).pack(pady=10)

        ttk.Button(fb_frame, text="💬 Send Feedback", command=self.open_feedback_window, style="Primary.TButton").pack(
            pady=20)

        warn_frame = tk.LabelFrame(container, text="Caution", bg=self.BG_CARD, fg=self.DANGER,
                                   font=("Arial", 14, "bold"))
        warn_frame.pack(fill="x", pady=20, padx=10)

        tk.Label(warn_frame, text="This will delete all tasks, guests, budgets, and timer data.", bg=self.BG_CARD,
                 fg="#888", font=("Arial", 12)).pack(pady=10)

        ttk.Button(warn_frame, text="⚠️ RESET ALL DATA", command=self.reset_app_data, style="Danger.TButton").pack(
            pady=20)

    def open_feedback_window(self):
        popup = tk.Toplevel(self.root)
        popup.title("Send Feedback")
        popup.geometry("500x450")
        popup.configure(bg=self.BG_MAIN)

        self.selected_rating = 0
        self.star_buttons = []

        def set_rating(rating):
            self.selected_rating = rating
            update_stars()

        def update_stars():
            for i, btn in enumerate(self.star_buttons):
                if i < self.selected_rating:
                    btn.config(text="★", fg="#FFD700")
                else:
                    btn.config(text="☆", fg="#AAA")

        tk.Label(popup, text="Rate Your Experience:", bg=self.BG_MAIN, fg=self.FG_TEXT,
                 font=("Arial", 12, "bold")).pack(pady=(20, 5))

        star_frame = tk.Frame(popup, bg=self.BG_MAIN)
        star_frame.pack(pady=5)

        for i in range(1, 6):
            btn = tk.Button(star_frame, text="☆", font=("Arial", 24),
                            bg=self.BG_MAIN, fg="#AAA", bd=0,
                            activebackground=self.BG_MAIN, activeforeground="#FFD700",
                            cursor="hand2", command=lambda r=i: set_rating(r))
            btn.pack(side=tk.LEFT, padx=5)
            self.star_buttons.append(btn)

        tk.Label(popup, text="Your Feedback:", bg=self.BG_MAIN, fg=self.FG_TEXT,
                 font=("Arial", 12, "bold")).pack(pady=(20, 5))

        text_area = tk.Text(popup, height=8, width=50, bg="white", fg=self.FG_TEXT, bd=1, font=("Arial", 11))
        text_area.pack(pady=5, padx=10)

        def submit():
            content = text_area.get("1.0", tk.END).strip()
            if self.selected_rating == 0:
                messagebox.showwarning("Rating Required", "Please give us a star rating!")
                return

            if content:
                try:
                    with open("user_feedback.txt", "a", encoding="utf-8") as f:
                        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                        star_str = "★" * self.selected_rating + "☆" * (5 - self.selected_rating)
                        f.write(f"[{timestamp}] Rating: {star_str} ({self.selected_rating}/5)\n")
                        f.write(f"Feedback: {content}\n")
                        f.write("-" * 40 + "\n")
                    messagebox.showinfo("Thank You", "Feedback sent successfully!")
                    popup.destroy()
                except:
                    messagebox.showerror("Error", "Could not save feedback")
            else:
                messagebox.showwarning("Empty", "Please write something!")

        ttk.Button(popup, text="Submit", command=submit, style="Primary.TButton").pack(pady=20)

    def reset_app_data(self):
        if not messagebox.askyesno("⚠️ CRITICAL WARNING",
                                   "Are you sure you want to reset EVERYTHING?\n\nThis cannot be undone."): return
        self.task_manager.reset_data()
        self.tracker.reset_data()
        self.timer.reset_data()
        # Reset guest manager now too
        self.guest_manager.reset_data()
        self.refresh_guest_list()
        self.task_refresh_list()
        self.refresh_budget_display()
        self.timer_load()
        messagebox.showinfo("Reset Complete", "All application data has been wiped.")

    # ------------------------------
    # NAVBAR
    # ------------------------------
    def create_navbar(self):
        self.navbar = tk.Frame(self.root, bg=self.BG_CARD, height=60)
        style = {"fg": self.FG_TEXT, "bg": self.BG_CARD, "font": ("Arial", 11), "bd": 0,
                 "activebackground": self.HOVER, "activeforeground": self.FG_TEXT}

        home_btn = tk.Button(self.navbar, text="🏠\nHome",
                             command=lambda: self.switch("Event Manager Pro", self.page_home),
                             **style)
        home_btn.pack(side="left", expand=True, fill="both")
        self.add_hover(home_btn, self.BG_CARD, self.HOVER)

        set_btn = tk.Button(self.navbar, text="⚙️\nSettings",
                            command=lambda: self.switch("⚙️ Settings", self.page_settings), **style)
        set_btn.pack(side="left", expand=True, fill="both")
        self.add_hover(set_btn, self.BG_CARD, self.HOVER)


if __name__ == "__main__":
    root = tk.Tk()
    app = EventApp(root)
    root.mainloop()