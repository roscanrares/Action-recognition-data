import tkinter as tk
from tkinter import messagebox
import json
import os

# --- SETĂRI ---
NUME_STUDENT = "rares_roscan" # Pune numele tău aici (ex: "rares_popescu")
FISIER_JSONL = "annotations.jsonl"

SCENE = ["ACS_outdoor_city", "ACS_outdoor_nature", "ACS_indoor", "ACS_stealth_area", "ACS_horse_travel"]
ACTIONS = ["MOVE", "STEALTH", "ASSASSINATE", "MELEE", "RANGED_ATTACK", "TAKE_COVER", "HORSE_TRAVEL", "PARKOUR"]

def get_next_index():
    if not os.path.exists(FISIER_JSONL):
        return 0
    try:
        with open(FISIER_JSONL, 'r') as f:
            return len(f.readlines())
    except:
        return 0

def update_word_count(event=None):
    text = query_text.get("1.0", tk.END).strip()
    words = len(text.split())
    count_label.config(text=f"Cuvinte: {words} (Min: 8)", fg="green" if words >= 8 else "red")

def save_entry():
    raw_input = url_entry.get().strip()
    t_start = start_entry.get().strip()
    t_end = end_entry.get().strip()
    scene = scene_var.get()
    action = action_var.get()
    query = query_text.get("1.0", tk.END).strip()
    
    if not raw_input or not t_start or not t_end or not query:
        messagebox.showerror("Eroare", "Toate câmpurile sunt obligatorii!")
        return
        
    # --- MAGIA CONCATENĂRII ---
    # Dacă utilizatorul bagă link complet, îl lăsăm așa. Dacă bagă doar ID-ul, îi lipim baza.
    if raw_input.startswith("http"):
        url = raw_input
    else:
        # Scoatem ".mp4" în caz că ai copiat cu tot cu extensia fișierului
        clean_id = raw_input.replace(".mp4", "").replace(".webm", "")
        url = f"https://www.youtube.com/watch?v={clean_id}"
        
    try:
        t_start, t_end = int(t_start), int(t_end)
    except ValueError:
        messagebox.showerror("Eroare", "Timpii trebuie să fie numere!")
        return
        
    if len(query.split()) < 8 or not query[0].isupper() or not query.endswith('.'):
        messagebox.showwarning("Atenție", "Query-ul trebuie să aibă min 8 cuvinte, literă mare și punct!")
        return

    index = get_next_index()
    entry = {
        "qid": f"{NUME_STUDENT}_{index}",
        "youtube_url": url,
        "t_start": t_start,
        "t_end": t_end,
        "scene": scene,
        "action": action,
        "query": query
    }
    
    with open(FISIER_JSONL, 'a') as f:
        f.write(json.dumps(entry) + '\n')
        
    start_entry.delete(0, tk.END)
    end_entry.delete(0, tk.END)
    query_text.delete("1.0", tk.END)
    update_word_count()
    index_label.config(text=f"Următorul ID: {NUME_STUDENT}_{get_next_index()}")
    messagebox.showinfo("Succes", f"Salvat: linia {index}")

# --- INTERFAȚĂ ---
root = tk.Tk()
root.title("ACS Logger")
root.geometry("450x550")
root.config(padx=15, pady=15)

index_label = tk.Label(root, text=f"Următorul ID: {NUME_STUDENT}_{get_next_index()}", font=("Arial", 10, "bold"))
index_label.pack(pady=10)

tk.Label(root, text="YouTube ID (ex: GZcTCH_oDkk) sau Link:").pack(anchor="w")
url_entry = tk.Entry(root, width=50)
url_entry.pack(pady=5)

frame_times = tk.Frame(root)
frame_times.pack(fill="x", pady=5)
tk.Label(frame_times, text="Start (s):").pack(side="left")
start_entry = tk.Entry(frame_times, width=10)
start_entry.pack(side="left", padx=5)
tk.Label(frame_times, text="End (s):").pack(side="left", padx=20)
end_entry = tk.Entry(frame_times, width=10)
end_entry.pack(side="left", padx=5)

tk.Label(root, text="Scene:").pack(anchor="w", pady=10)
scene_var = tk.StringVar(value=SCENE[0])
tk.OptionMenu(root, scene_var, *SCENE).pack(anchor="w")

tk.Label(root, text="Action:").pack(anchor="w", pady=10)
action_var = tk.StringVar(value=ACTIONS[0])
tk.OptionMenu(root, action_var, *ACTIONS).pack(anchor="w")

tk.Label(root, text="Query (Propoziție engleză):").pack(anchor="w", pady=10)
query_text = tk.Text(root, width=50, height=4)
query_text.pack(pady=5)
query_text.bind("<KeyRelease>", update_word_count)

count_label = tk.Label(root, text="Cuvinte: 0 (Min: 8)", fg="red")
count_label.pack(anchor="e")

tk.Button(root, text="SALVEAZĂ", bg="green", command=save_entry).pack(pady=20, fill="x")
root.mainloop()