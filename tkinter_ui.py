import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from pathlib import Path
import os


# ─── Theme Colors ──────────────────────────────────────────────────────────────
BG        = "#0d0f14"
BG2       = "#13151c"
BG3       = "#181b24"
BORDER    = "#1e2130"
ACCENT    = "#4f6ef7"
ACCENT2   = "#3d5ce6"
FG        = "#e8eaf0"
FG_MUTED  = "#8892a4"
SUCCESS   = "#4ade80"
ERROR     = "#f87171"
WARNING   = "#fbbf24"
FONT_MONO = ("Courier New", 10)
FONT_UI   = ("Segoe UI", 10)
FONT_H1   = ("Segoe UI", 18, "bold")
FONT_H2   = ("Segoe UI", 13, "bold")
FONT_SM   = ("Segoe UI", 9)


# ─── Helper ────────────────────────────────────────────────────────────────────
def get_all_items():
    return list(Path('.').rglob('*'))

def get_files():
    return [str(f) for f in get_all_items() if Path(f).is_file()]

def get_folders():
    return [str(f) for f in get_all_items() if Path(f).is_dir()]


# ─── Styled Widgets ────────────────────────────────────────────────────────────
def styled_button(parent, text, command, color=ACCENT, fg=FG, width=22):
    btn = tk.Button(
        parent, text=text, command=command,
        bg=color, fg=fg, activebackground=ACCENT2, activeforeground=FG,
        font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2",
        padx=12, pady=8, width=width, bd=0
    )
    btn.bind("<Enter>", lambda e: btn.config(bg=ACCENT2))
    btn.bind("<Leave>", lambda e: btn.config(bg=color))
    return btn

def styled_label(parent, text, font=FONT_UI, fg=FG, **kw):
    return tk.Label(parent, text=text, bg=BG2, fg=fg, font=font, **kw)

def styled_entry(parent, width=36):
    e = tk.Entry(
        parent, bg=BG3, fg=FG, insertbackground=FG,
        font=FONT_MONO, relief="flat", bd=0,
        highlightthickness=1, highlightbackground=BORDER,
        highlightcolor=ACCENT, width=width
    )
    return e

def styled_listbox(parent, height=14, width=38):
    lb = tk.Listbox(
        parent, bg=BG3, fg=FG_MUTED, selectbackground=ACCENT,
        selectforeground=FG, font=FONT_MONO, relief="flat", bd=0,
        highlightthickness=1, highlightbackground=BORDER,
        height=height, width=width, activestyle="none",
        selectmode=tk.SINGLE
    )
    return lb

def status_bar(parent, text="", color=FG_MUTED):
    lbl = tk.Label(parent, text=text, bg=BG, fg=color, font=FONT_SM,
                   anchor="w", padx=10)
    return lbl


# ─── Main App ──────────────────────────────────────────────────────────────────
class FileManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Manager — CRUD")
        self.root.geometry("980x660")
        self.root.configure(bg=BG)
        self.root.resizable(True, True)

        self._build_layout()
        self._build_sidebar()
        self._build_main_panel()
        self._build_status()
        self.refresh_explorer()
        self.show_panel("Dashboard")

    # ── Layout skeleton ──────────────────────────────────────────────────────
    def _build_layout(self):
        self.sidebar  = tk.Frame(self.root, bg=BG2, width=190, bd=0)
        self.content  = tk.Frame(self.root, bg=BG,  bd=0)
        self.explorer = tk.Frame(self.root, bg=BG2, width=240, bd=0)

        self.sidebar.pack(side="left",  fill="y")
        self.explorer.pack(side="right", fill="y")
        self.content.pack(side="left",  fill="both", expand=True)

        self.sidebar.pack_propagate(False)
        self.explorer.pack_propagate(False)

    # ── Sidebar ──────────────────────────────────────────────────────────────
    def _build_sidebar(self):
        tk.Label(self.sidebar, text="🗂  File Manager", bg=BG2, fg=FG,
                 font=("Segoe UI", 13, "bold"), pady=18).pack(fill="x", padx=12)

        sep = tk.Frame(self.sidebar, bg=BORDER, height=1)
        sep.pack(fill="x", padx=10, pady=4)

        self.nav_buttons = {}
        nav_items = [
            ("📊", "Dashboard"),
            ("📄", "Create File"),
            ("👁", "Read File"),
            ("✏️", "Update File"),
            ("🗑", "Delete File"),
            ("🔤", "Rename File"),
            ("📁", "Create Folder"),
            ("❌", "Delete Folder"),
        ]

        for icon, label in nav_items:
            btn = tk.Button(
                self.sidebar, text=f"  {icon}  {label}",
                bg=BG2, fg=FG_MUTED, activebackground=BG3, activeforeground=FG,
                font=("Segoe UI", 10), relief="flat", cursor="hand2",
                anchor="w", padx=8, pady=10, bd=0,
                command=lambda l=label: self.show_panel(l)
            )
            btn.pack(fill="x", padx=8, pady=1)
            self.nav_buttons[label] = btn

    def _highlight_nav(self, active):
        for label, btn in self.nav_buttons.items():
            if label == active:
                btn.config(bg=ACCENT, fg=FG, font=("Segoe UI", 10, "bold"))
            else:
                btn.config(bg=BG2, fg=FG_MUTED, font=("Segoe UI", 10))

    # ── Explorer ─────────────────────────────────────────────────────────────
    def _build_main_panel(self):
        self.panels = {}
        for name in ["Dashboard","Create File","Read File","Update File",
                     "Delete File","Rename File","Create Folder","Delete Folder"]:
            frame = tk.Frame(self.content, bg=BG, padx=30, pady=24)
            self.panels[name] = frame

        self._panel_dashboard()
        self._panel_create_file()
        self._panel_read_file()
        self._panel_update_file()
        self._panel_delete_file()
        self._panel_rename_file()
        self._panel_create_folder()
        self._panel_delete_folder()

    def _build_explorer_panel(self):
        tk.Label(self.explorer, text="CURRENT DIR", bg=BG2, fg=ACCENT,
                 font=("Courier New", 8, "bold"), anchor="w",
                 pady=10).pack(fill="x", padx=10)

        sep = tk.Frame(self.explorer, bg=BORDER, height=1)
        sep.pack(fill="x", padx=8)

        self.explorer_lb = styled_listbox(self.explorer, height=34, width=28)
        self.explorer_lb.pack(padx=8, pady=8, fill="both", expand=True)

        sb = tk.Scrollbar(self.explorer, orient="vertical",
                          command=self.explorer_lb.yview, bg=BG2)
        self.explorer_lb.config(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")

        refresh_btn = styled_button(self.explorer, "↺  Refresh",
                                    self.refresh_explorer, width=20)
        refresh_btn.pack(padx=8, pady=8, fill="x")

    # ── Status ───────────────────────────────────────────────────────────────
    def _build_status(self):
        self.status_var = tk.StringVar(value="Ready")
        self.status_color = tk.StringVar(value=FG_MUTED)

        self.status_lbl = tk.Label(
            self.root, textvariable=self.status_var,
            bg=BG, fg=FG_MUTED, font=FONT_SM, anchor="w", padx=14, pady=5
        )
        self.status_lbl.pack(side="bottom", fill="x")

    def set_status(self, msg, kind="info"):
        colors = {"info": FG_MUTED, "success": SUCCESS, "error": ERROR, "warn": WARNING}
        self.status_var.set(msg)
        self.status_lbl.config(fg=colors.get(kind, FG_MUTED))

    # ── Panel switcher ───────────────────────────────────────────────────────
    def show_panel(self, name):
        for panel in self.panels.values():
            panel.pack_forget()
        self.panels[name].pack(fill="both", expand=True)
        self._highlight_nav(name)
        self.refresh_explorer()

    def refresh_explorer(self):
        if not hasattr(self, 'explorer_lb'):
            # Build explorer panel on first call
            self._build_explorer_panel()

        self.explorer_lb.delete(0, tk.END)
        items = get_all_items()
        for item in items:
            icon = "📄 " if item.is_file() else "📁 "
            self.explorer_lb.insert(tk.END, f"{icon}{item}")

        # Refresh dropdowns in panels
        for attr in ['read_combo','upd_combo','del_combo','ren_combo','delf_combo']:
            if hasattr(self, attr):
                combo = getattr(self, attr)
                lst = get_files() if attr != 'delf_combo' else get_folders()
                combo['values'] = lst

    # ─────────────────────────── PANELS ──────────────────────────────────────

    def _panel_header(self, panel, title, badge=""):
        tk.Label(panel, text=title, bg=BG, fg=FG, font=FONT_H1,
                 anchor="w").pack(anchor="w")
        if badge:
            tk.Label(panel, text=badge, bg=ACCENT, fg=FG,
                     font=("Courier New", 8, "bold"), padx=8, pady=3,
                     relief="flat").pack(anchor="w", pady=(4, 14))
        else:
            tk.Frame(panel, bg=BG, height=14).pack()

    def _sep(self, panel):
        tk.Frame(panel, bg=BORDER, height=1).pack(fill="x", pady=10)

    # Dashboard ---------------------------------------------------------------
    def _panel_dashboard(self):
        p = self.panels["Dashboard"]
        self._panel_header(p, "File Manager", "CRUD OPERATIONS")

        items   = get_all_items()
        files   = [i for i in items if i.is_file()]
        folders = [i for i in items if i.is_dir()]

        stats = tk.Frame(p, bg=BG)
        stats.pack(anchor="w")

        for val, lbl in [(len(items), "Total"), (len(files), "Files"), (len(folders), "Folders")]:
            card = tk.Frame(stats, bg=BG2, padx=20, pady=14, relief="flat")
            card.pack(side="left", padx=(0, 12))
            tk.Label(card, text=str(val), bg=BG2, fg=ACCENT,
                     font=("Segoe UI", 26, "bold")).pack()
            tk.Label(card, text=lbl, bg=BG2, fg=FG_MUTED,
                     font=("Segoe UI", 9)).pack()

        self._sep(p)
        tk.Label(p, text="Quick Guide", bg=BG, fg=FG, font=FONT_H2).pack(anchor="w")

        guide = [
            ("📄 Create File",   "Create a new text file with custom content"),
            ("👁  Read File",    "View the contents of any existing file"),
            ("✏️  Update File",  "Overwrite or append content to a file"),
            ("🗑  Delete File",  "Permanently remove a file"),
            ("🔤 Rename File",   "Rename a file to a new name"),
            ("📁 Create Folder", "Make a new directory"),
            ("❌ Delete Folder", "Remove an empty directory"),
        ]
        for op, desc in guide:
            row = tk.Frame(p, bg=BG)
            row.pack(anchor="w", pady=2)
            tk.Label(row, text=op,   bg=BG, fg=FG,       font=("Segoe UI", 10, "bold"),
                     width=18, anchor="w").pack(side="left")
            tk.Label(row, text="—  "+desc, bg=BG, fg=FG_MUTED, font=FONT_SM,
                     anchor="w").pack(side="left")

    # Create File -------------------------------------------------------------
    def _panel_create_file(self):
        p = self.panels["Create File"]
        self._panel_header(p, "Create File", "NEW")

        styled_label(p, "File name", bg=BG).pack(anchor="w")
        self.cf_name = styled_entry(p)
        self.cf_name.pack(anchor="w", pady=(4, 14))

        styled_label(p, "Content", bg=BG).pack(anchor="w")
        self.cf_content = scrolledtext.ScrolledText(
            p, bg=BG3, fg=FG, insertbackground=FG,
            font=FONT_MONO, relief="flat", bd=0,
            highlightthickness=1, highlightbackground=BORDER,
            width=52, height=10
        )
        self.cf_content.pack(anchor="w", pady=(4, 16))

        styled_button(p, "Create File", self._do_create_file).pack(anchor="w")

    def _do_create_file(self):
        name    = self.cf_name.get().strip()
        content = self.cf_content.get("1.0", tk.END)
        if not name:
            messagebox.showwarning("Input required", "Please enter a file name.")
            return
        p = Path(name)
        if p.exists():
            messagebox.showwarning("Exists", f"'{name}' already exists!")
            return
        try:
            with open(name, 'w') as f:
                f.write(content)
            self.set_status(f"✅ '{name}' created", "success")
            self.cf_name.delete(0, tk.END)
            self.cf_content.delete("1.0", tk.END)
            self.refresh_explorer()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Read File ---------------------------------------------------------------
    def _panel_read_file(self):
        p = self.panels["Read File"]
        self._panel_header(p, "Read File", "VIEW")

        styled_label(p, "Select file", bg=BG).pack(anchor="w")
        self.read_combo = ttk.Combobox(p, values=get_files(), width=42,
                                       font=FONT_MONO, state="readonly")
        self.read_combo.pack(anchor="w", pady=(4, 14))

        styled_button(p, "Read File", self._do_read_file).pack(anchor="w", pady=(0, 10))

        self.read_output = scrolledtext.ScrolledText(
            p, bg=BG3, fg=SUCCESS, insertbackground=FG,
            font=FONT_MONO, relief="flat", bd=0,
            highlightthickness=1, highlightbackground=BORDER,
            width=52, height=14, state="disabled"
        )
        self.read_output.pack(anchor="w", pady=(4, 0))

    def _do_read_file(self):
        name = self.read_combo.get()
        if not name:
            messagebox.showwarning("Select a file", "Please select a file.")
            return
        try:
            with open(name, 'r') as f:
                data = f.read()
            self.read_output.config(state="normal")
            self.read_output.delete("1.0", tk.END)
            self.read_output.insert(tk.END, data)
            self.read_output.config(state="disabled")
            self.set_status(f"Reading '{name}'", "info")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Update File -------------------------------------------------------------
    def _panel_update_file(self):
        p = self.panels["Update File"]
        self._panel_header(p, "Update File", "EDIT")

        styled_label(p, "Select file", bg=BG).pack(anchor="w")
        self.upd_combo = ttk.Combobox(p, values=get_files(), width=42,
                                      font=FONT_MONO, state="readonly")
        self.upd_combo.pack(anchor="w", pady=(4, 14))

        styled_label(p, "Mode", bg=BG).pack(anchor="w")
        self.upd_mode = tk.StringVar(value="Overwrite")
        row = tk.Frame(p, bg=BG); row.pack(anchor="w", pady=(4, 14))
        for m in ("Overwrite", "Append"):
            tk.Radiobutton(row, text=m, variable=self.upd_mode, value=m,
                           bg=BG, fg=FG, selectcolor=BG3, activebackground=BG,
                           activeforeground=FG, font=FONT_UI).pack(side="left", padx=(0,16))

        styled_label(p, "New content", bg=BG).pack(anchor="w")
        self.upd_content = scrolledtext.ScrolledText(
            p, bg=BG3, fg=FG, insertbackground=FG,
            font=FONT_MONO, relief="flat", bd=0,
            highlightthickness=1, highlightbackground=BORDER,
            width=52, height=10
        )
        self.upd_content.pack(anchor="w", pady=(4, 16))

        styled_button(p, "Update File", self._do_update_file).pack(anchor="w")

    def _do_update_file(self):
        name    = self.upd_combo.get()
        mode    = self.upd_mode.get()
        content = self.upd_content.get("1.0", tk.END)
        if not name:
            messagebox.showwarning("Select a file", "Please select a file.")
            return
        try:
            flag = 'w' if mode == "Overwrite" else 'a'
            with open(name, flag) as f:
                f.write(content)
            self.set_status(f"✅ '{name}' updated ({mode})", "success")
            self.upd_content.delete("1.0", tk.END)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Delete File -------------------------------------------------------------
    def _panel_delete_file(self):
        p = self.panels["Delete File"]
        self._panel_header(p, "Delete File", "DANGER")

        styled_label(p, "Select file", bg=BG).pack(anchor="w")
        self.del_combo = ttk.Combobox(p, values=get_files(), width=42,
                                      font=FONT_MONO, state="readonly")
        self.del_combo.pack(anchor="w", pady=(4, 20))

        styled_button(p, "Delete File", self._do_delete_file,
                      color="#7f1d1d").pack(anchor="w")

    def _do_delete_file(self):
        name = self.del_combo.get()
        if not name:
            messagebox.showwarning("Select a file", "Please select a file.")
            return
        if not messagebox.askyesno("Confirm Delete", f"Delete '{name}'? This cannot be undone."):
            return
        try:
            os.remove(name)
            self.set_status(f"🗑 '{name}' deleted", "warn")
            self.del_combo.set("")
            self.refresh_explorer()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Rename File -------------------------------------------------------------
    def _panel_rename_file(self):
        p = self.panels["Rename File"]
        self._panel_header(p, "Rename File", "RENAME")

        styled_label(p, "Select file", bg=BG).pack(anchor="w")
        self.ren_combo = ttk.Combobox(p, values=get_files(), width=42,
                                      font=FONT_MONO, state="readonly")
        self.ren_combo.pack(anchor="w", pady=(4, 14))

        styled_label(p, "New name", bg=BG).pack(anchor="w")
        self.ren_new = styled_entry(p)
        self.ren_new.pack(anchor="w", pady=(4, 16))

        styled_button(p, "Rename File", self._do_rename_file).pack(anchor="w")

    def _do_rename_file(self):
        name     = self.ren_combo.get()
        new_name = self.ren_new.get().strip()
        if not name:
            messagebox.showwarning("Select a file", "Please select a file.")
            return
        if not new_name:
            messagebox.showwarning("Input required", "Please enter a new name.")
            return
        try:
            Path(name).rename(new_name)
            self.set_status(f"✅ Renamed to '{new_name}'", "success")
            self.ren_combo.set("")
            self.ren_new.delete(0, tk.END)
            self.refresh_explorer()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Create Folder -----------------------------------------------------------
    def _panel_create_folder(self):
        p = self.panels["Create Folder"]
        self._panel_header(p, "Create Folder", "DIRECTORY")

        styled_label(p, "Folder name", bg=BG).pack(anchor="w")
        self.folder_name = styled_entry(p)
        self.folder_name.pack(anchor="w", pady=(4, 16))

        styled_button(p, "Create Folder", self._do_create_folder).pack(anchor="w")

    def _do_create_folder(self):
        name = self.folder_name.get().strip()
        if not name:
            messagebox.showwarning("Input required", "Please enter a folder name.")
            return
        p = Path(name)
        if p.exists():
            messagebox.showwarning("Exists", f"'{name}' already exists!")
            return
        try:
            p.mkdir()
            self.set_status(f"✅ Folder '{name}' created", "success")
            self.folder_name.delete(0, tk.END)
            self.refresh_explorer()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Delete Folder -----------------------------------------------------------
    def _panel_delete_folder(self):
        p = self.panels["Delete Folder"]
        self._panel_header(p, "Delete Folder", "DANGER")

        styled_label(p, "Select folder", bg=BG).pack(anchor="w")
        self.delf_combo = ttk.Combobox(p, values=get_folders(), width=42,
                                       font=FONT_MONO, state="readonly")
        self.delf_combo.pack(anchor="w", pady=(4, 20))

        styled_label(p, "⚠  Folder must be empty to delete.", bg=BG,
                     fg=WARNING, font=FONT_SM).pack(anchor="w", pady=(0, 14))

        styled_button(p, "Delete Folder", self._do_delete_folder,
                      color="#7f1d1d").pack(anchor="w")

    def _do_delete_folder(self):
        name = self.delf_combo.get()
        if not name:
            messagebox.showwarning("Select a folder", "Please select a folder.")
            return
        if not messagebox.askyesno("Confirm Delete", f"Delete folder '{name}'?"):
            return
        try:
            Path(name).rmdir()
            self.set_status(f"✅ Folder '{name}' deleted", "warn")
            self.delf_combo.set("")
            self.refresh_explorer()
        except OSError:
            messagebox.showerror("Error", "Folder must be empty before deleting.")
        except Exception as e:
            messagebox.showerror("Error", str(e))


# ─── Run ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Style ttk Combobox
    root = tk.Tk()
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TCombobox",
                    fieldbackground=BG3,
                    background=BG3,
                    foreground=FG,
                    selectbackground=ACCENT,
                    selectforeground=FG,
                    bordercolor=BORDER,
                    arrowcolor=FG_MUTED,
                    lightcolor=BG3,
                    darkcolor=BG3)
    style.map("TCombobox",
              fieldbackground=[("readonly", BG3)],
              background=[("readonly", BG3)],
              foreground=[("readonly", FG)])

    app = FileManagerApp(root)
    root.mainloop()