# ===========================================================================================================================================================================================================
# This Code Is Used To Take Duplicate (Two Identical Photos) Photos From A Folder And Paste Them Into The Target Folder, That Not Looking At The Name, Size, Format, Type, Just Comparing Photos With Photos.
# ===========================================================================================================================================================================================================
# Required: "python -m pip install pillow"
# ===========================================================================================================================================================================================================

import os
from PIL import Image
import hashlib
import shutil
import tkinter as tk

def _apply_mantos_icon(win):
    try:
        import os, sys
        ico_path = ''
        for bd in (
            getattr(sys, '_MEIPASS', ''),
            os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else '',
            os.path.dirname(os.path.abspath(__file__)),
        ):
            if bd:
                cand = os.path.join(bd, 'assets', 'icons', 'my_icon.ico')
                if os.path.isfile(cand):
                    ico_path = cand
                    break
        if not ico_path:
            return
        try:
            if isinstance(win, tk.Tk):
                win.iconbitmap(default=ico_path)
            else:
                win.iconbitmap(ico_path)
        except Exception:
            try:
                win.iconbitmap(ico_path)
            except Exception:
                pass
        try:
            from PIL import Image, ImageTk
            ico = Image.open(ico_path)
            best = ico
            for frame in range(10):
                try:
                    ico.seek(frame)
                    if ico.size[0] > best.size[0]:
                        best = ico.copy()
                except EOFError:
                    break
            p_lg = ImageTk.PhotoImage(best.convert('RGBA').resize((256, 256), Image.LANCZOS))
            p_sm = ImageTk.PhotoImage(best.convert('RGBA').resize((32, 32), Image.LANCZOS))
            win._mantos_icons = (p_lg, p_sm)
            win.wm_iconphoto(isinstance(win, tk.Tk), p_lg, p_sm)
        except Exception:
            pass
    except Exception:
        pass

from tkinter import filedialog, messagebox
import webbrowser

def get_image_hash(image_path):
    """Generate a hash for an image file to quickly compare images."""
    try:
        with Image.open(image_path) as img:
            img = img.resize((8, 8))
            img = img.convert('L')
            pixels = list(img.getdata())
            image_hash = hashlib.md5(bytes(pixels)).hexdigest()
            return image_hash
    except Exception as e:
        print(f"Error Processing {image_path}: {e}")
        return None

def move_duplicates(source_folder, target_folder):
    """Find exact duplicates and move them from source to target folder."""
    files = [os.path.join(source_folder, f) for f in os.listdir(source_folder) if os.path.isfile(os.path.join(source_folder, f))]
    duplicates = []

    image_hashes = {}

    for file in files:
        image_hash = get_image_hash(file)
        if image_hash:
            if image_hash in image_hashes:
                duplicates.append(file)
            else:
                image_hashes[image_hash] = file

    if duplicates:
        os.makedirs(target_folder, exist_ok=True)
        for duplicate in duplicates:
            shutil.move(duplicate, os.path.join(target_folder, os.path.basename(duplicate)))

    return len(duplicates)

def browse_source_folder():
    folder_selected = filedialog.askdirectory(title="Select Source Folder")
    if folder_selected:
        source_entry.delete(0, tk.END)
        source_entry.insert(0, folder_selected)

def browse_target_folder():
    folder_selected = filedialog.askdirectory(title="Select Target Folder")
    if folder_selected:
        target_entry.delete(0, tk.END)
        target_entry.insert(0, folder_selected)

def start_processing():
    source_folder = source_entry.get()
    target_folder = target_entry.get()

    if os.path.isdir(source_folder) and os.path.isdir(target_folder):
        duplicates_moved = move_duplicates(source_folder, target_folder)
        messagebox.showinfo("Operation Completed", f"Total Duplicates Moved: {duplicates_moved}")
    else:
        messagebox.showerror("Error", "Please Select Valid Source And Target Folders.")

try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

try:
    import ctypes
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("MantOS.DupSort.1.0")
except Exception:
    pass
window = tk.Tk()
_apply_mantos_icon(window)
window.title("MantOS DupSort")
window.configure(bg="#0B1120")
window.resizable(True, True)
window.columnconfigure(0, weight=1)
window.rowconfigure(0, weight=1)

main_card = tk.Frame(window, bg="#111C33", highlightbackground="#1E293B", highlightthickness=1, padx=24, pady=20)
main_card.grid(row=0, column=0, sticky="nsew", padx=18, pady=(18, 10))
main_card.columnconfigure(1, weight=1)

hdr = tk.Frame(main_card, bg="#111C33")
hdr.grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0, 14))
hdr.columnconfigure(0, weight=1)
tk.Label(hdr, text="MantOS DupSort", font=("Segoe UI", 16, "bold"), bg="#111C33", fg="#F8FAFC", anchor="w").grid(row=0, column=0, sticky="w")
tk.Label(hdr, text="Visual-hash duplicate photo detector & mover", font=("Segoe UI", 9), bg="#111C33", fg="#94A3B8", anchor="w").grid(row=1, column=0, sticky="w", pady=(2, 0))
tk.Label(hdr, text="MantOS", font=("Segoe UI", 9, "bold"), bg="#1E3A8A", fg="#93C5FD", padx=10, pady=3).grid(row=0, column=1, rowspan=2, sticky="e")

tk.Frame(main_card, bg="#1E293B", height=1).grid(row=1, column=0, columnspan=3, sticky="ew", pady=(0, 14))
tk.Label(main_card, text="Source Folder", font=("Segoe UI", 10, "bold"), bg="#111C33", fg="#CBD5E1", anchor="w").grid(row=2, column=0, sticky="w", padx=(0, 12), pady=6)
source_entry = tk.Entry(main_card, font=("Segoe UI", 11), bg="#0F172A", fg="#F8FAFC", insertbackground="#60A5FA", relief="flat", highlightbackground="#334155", highlightcolor="#3B82F6", highlightthickness=1)
source_entry.grid(row=2, column=1, sticky="ew", pady=6, ipady=6)
tk.Button(main_card, text="Browse", command=browse_source_folder, font=("Segoe UI", 10, "bold"), bg="#1E293B", fg="#E2E8F0", activebackground="#334155", activeforeground="#FFFFFF", relief="flat", padx=14, pady=5, cursor="hand2").grid(row=2, column=2, sticky="e", padx=(10, 0), pady=6)
tk.Label(main_card, text="Target Folder", font=("Segoe UI", 10, "bold"), bg="#111C33", fg="#CBD5E1", anchor="w").grid(row=3, column=0, sticky="w", padx=(0, 12), pady=6)
target_entry = tk.Entry(main_card, font=("Segoe UI", 11), bg="#0F172A", fg="#F8FAFC", insertbackground="#60A5FA", relief="flat", highlightbackground="#334155", highlightcolor="#3B82F6", highlightthickness=1)
target_entry.grid(row=3, column=1, sticky="ew", pady=6, ipady=6)
tk.Button(main_card, text="Browse", command=browse_target_folder, font=("Segoe UI", 10, "bold"), bg="#1E293B", fg="#E2E8F0", activebackground="#334155", activeforeground="#FFFFFF", relief="flat", padx=14, pady=5, cursor="hand2").grid(row=3, column=2, sticky="e", padx=(10, 0), pady=6)
def open_help_window():
    help_win = tk.Toplevel(window)
    _apply_mantos_icon(help_win)
    help_win.title("How to Use - MantOS DupSort")
    help_win.configure(bg="#0B1120")
    help_win.resizable(True, True)
    help_win.columnconfigure(0, weight=1)
    help_win.rowconfigure(0, weight=1)
    help_win.transient(window)
    hcard = tk.Frame(help_win, bg="#111C33", highlightbackground="#1E293B", highlightthickness=1, padx=22, pady=18)
    hcard.grid(row=0, column=0, sticky="nsew", padx=16, pady=16)
    hcard.columnconfigure(0, weight=1)
    hcard.rowconfigure(2, weight=1)
    hhdr = tk.Frame(hcard, bg="#111C33")
    hhdr.grid(row=0, column=0, sticky="ew", pady=(0, 12))
    hhdr.columnconfigure(0, weight=1)
    tk.Label(hhdr, text="How to Use - MantOS DupSort", font=("Segoe UI", 14, "bold"), bg="#111C33", fg="#F8FAFC", anchor="w").grid(row=0, column=0, sticky="w")
    tk.Label(hhdr, text="MantOS", font=("Segoe UI", 9, "bold"), bg="#1E3A8A", fg="#93C5FD", padx=10, pady=3).grid(row=0, column=1, sticky="e")
    tk.Frame(hcard, bg="#1E293B", height=1).grid(row=1, column=0, sticky="ew", pady=(0, 12))
    tframe = tk.Frame(hcard, bg="#0F172A", highlightbackground="#334155", highlightthickness=1)
    tframe.grid(row=2, column=0, sticky="nsew")
    tframe.columnconfigure(0, weight=1)
    tframe.rowconfigure(0, weight=1)
    hsb = tk.Scrollbar(tframe, orient="vertical")
    hsb.grid(row=0, column=1, sticky="ns")
    hbox = tk.Text(tframe, wrap="word", font=("Segoe UI", 10), bg="#0F172A", fg="#E2E8F0", relief="flat", padx=14, pady=12, borderwidth=0, highlightthickness=0, yscrollcommand=hsb.set, height=11, width=54)
    hbox.grid(row=0, column=0, sticky="nsew")
    hsb.config(command=hbox.yview)
    hbox.insert("1.0", 'MantOS DupSort - How to Use\n\n1. Select Source Folder containing photos to inspect.\n2. Select a separate Target Folder where duplicate copies should be moved.\n3. Click Move Duplicates.\n\nHow it works:\n- Compares visual grayscale hashes (regardless of filename), keeps the first image, and moves duplicates safely.')
    hbox.config(state="disabled")
    tk.Button(hcard, text="Close", command=help_win.destroy, font=("Segoe UI", 10, "bold"), bg="#2563EB", fg="#FFFFFF", activebackground="#3B82F6", activeforeground="#FFFFFF", relief="flat", padx=20, pady=8, cursor="hand2").grid(row=3, column=0, sticky="ew", pady=(14, 0))
    help_win.update_idletasks()
    _psw = help_win.winfo_screenwidth()
    _psh = help_win.winfo_screenheight()
    _hw = max(500, min(help_win.winfo_reqwidth() + 20, _psw - 80))
    _hh = max(320, min(help_win.winfo_reqheight() + 20, _psh - 80))
    help_win.minsize(440, 280)
    help_win.geometry(f"{_hw}x{_hh}+{(_psw - _hw)//2}+{(_psh - _hh)//2}")

btn_frame = tk.Frame(main_card, bg="#111C33")
btn_frame.grid(row=4, column=0, columnspan=3, sticky="ew", pady=(14, 2))
btn_frame.columnconfigure(0, weight=2)
btn_frame.columnconfigure(1, weight=1)
btn_frame.columnconfigure(2, weight=1)
tk.Button(btn_frame, text="Move Duplicates", command=start_processing, font=("Segoe UI", 10, "bold"), bg="#2563EB", fg="#FFFFFF", activebackground="#3B82F6", activeforeground="#FFFFFF", relief="flat", padx=16, pady=9, cursor="hand2").grid(row=0, column=0, sticky="ew", padx=(0, 8))
tk.Button(btn_frame, text="Help", command=open_help_window, font=("Segoe UI", 10, "bold"), bg="#1E3A8A", fg="#E2E8F0", activebackground="#2563EB", activeforeground="#FFFFFF", relief="flat", padx=16, pady=9, cursor="hand2").grid(row=0, column=1, sticky="ew", padx=(4, 4))
tk.Button(btn_frame, text="Exit", command=window.quit, font=("Segoe UI", 10, "bold"), bg="#1E293B", fg="#CBD5E1", activebackground="#334155", activeforeground="#FFFFFF", relief="flat", padx=16, pady=9, cursor="hand2").grid(row=0, column=2, sticky="ew", padx=(8, 0))

def open_instagram(event):
    webbrowser.open("https://github.com/mantrariziya")

def open_telegram(event):
    webbrowser.open("https://mantos.in/")

footer_frame = tk.Frame(window, bg="#0B1120")
footer_frame.grid(row=1, column=0, sticky="ew", padx=18, pady=(0, 12))
footer_frame.columnconfigure(0, weight=1)
footer_frame.columnconfigure(1, weight=1)
left_footer = tk.Label(footer_frame, text="© 2026 | A product by MantOS", font=("Segoe UI", 9), fg="#60A5FA", bg="#0B1120", anchor="w", cursor="hand2")
left_footer.grid(row=0, column=0, sticky="w")
left_footer.bind("<Button-1>", open_telegram)
right_footer = tk.Label(footer_frame, text="Developed By - Mantra Riziya", font=("Segoe UI", 9, "bold"), fg="#94A3B8", bg="#0B1120", anchor="e", cursor="hand2")
right_footer.grid(row=0, column=1, sticky="e")
right_footer.bind("<Button-1>", open_instagram)

window.update_idletasks()
_sw = window.winfo_screenwidth()
_sh = window.winfo_screenheight()
_rw = max(580, min(window.winfo_reqwidth() + 24, _sw - 80))
_rh = max(230, min(window.winfo_reqheight() + 16, _sh - 80))
window.minsize(min(480, _rw), _rh)
window.geometry(f"{_rw}x{_rh}+{(_sw - _rw)//2}+{(_sh - _rh)//2}")
window.mainloop()
