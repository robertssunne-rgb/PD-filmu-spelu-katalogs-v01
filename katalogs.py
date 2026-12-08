import tkinter as tk
from tkinter import messagebox
import json
import os

FAILA_NOSAUKUMS = "katalogs.json"

sakuma_dati = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# 1. FUNKCIJA: Datu ielāde un saglabāšana JSON failā
def ieladet_datus():
    if os.path.exists(FAILA_NOSAUKUMS):
        with open(FAILA_NOSAUKUMS, "r", encoding="utf-8") as f:
            return json.load(f)
    return sakuma_dati.copy()

def saglabat_datus():
    with open(FAILA_NOSAUKUMS, "w", encoding="utf-8") as f:
        json.dump(katalogs, f, ensure_ascii=False, indent=4)

katalogs = ieladet_datus()

# 2. FUNKCIJA: Saraksta atjaunošana ar kārtas numuru, žanru un statusu
def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for nr, ieraksts in enumerate(katalogs, start=1):
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
        )
        saraksta_logs.insert(tk.END, teksts)

# 3. FUNKCIJA: Jauna ieraksta pievienošana un validācija
def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = izvele_tips.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = izvele_statuss.get()

    if not n or not z:
        messagebox.showwarning("Kļūda", "Lūdzu, aizpildi gan nosaukumu, gan žanru!")
        return

    try:
        v = int(v_teksts)
        if v < 0 or v > 10:
            messagebox.showwarning("Kļūda", "Vērtējumam jābūt skaitlim no 0 līdz 10!")
            return
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējuma laukā jāievada vesels skaitlis!")
        return

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    saglabat_datus()
    atjaunot_sarakstu()

    # Notīra teksta laukus un atiestata izvēlnes
    ievade_nosaukums.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    izvele_tips.set("Filma")
    izvele_statuss.set("Plānots")

    messagebox.showinfo("Veiksmīgi", f"Ieraksts '{n}' veiksmīgi pievienots katalogam!")

# 4. FUNKCIJA: Izvēlētā ieraksta dzēšana
def dzest_ierakstu():
    izveletais = saraksta_logs.curselection()
    if not izveletais:
        messagebox.showinfo("Info", "Vispirms izvēlies ierakstu sarakstā, ko vēlies dzēst.")
        return

    indekss = izveletais[0]
    nosaukums = katalogs[indekss]["nosaukums"]

    if messagebox.askyesno("Apstiprināt", f"Vai tiešām dzēst '{nosaukums}'?"):
        katalogs.pop(indekss)
        saglabat_datus()
        atjaunot_sarakstu()
        messagebox.showinfo("Dzēsts", f"Ieraksts '{nosaukums}' tika izdzēsts.")

#GUI
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.2")
logs.geometry("560x520")
logs.configure(bg="#eef2f7")

# Galvenais virsraksts
virsraksts = tk.Label(
    logs,
    text="🎬 Mans filmu un spēļu katalogs 🎮",
    font=("Arial", 15, "bold"),
    bg="#2c3e50",
    fg="white",
    pady=10
)
virsraksts.pack(fill=tk.X)

# Saraksta bloks 
saraksta_ramis = tk.Frame(logs, bg="#eef2f7")
saraksta_ramis.pack(pady=10, padx=15, fill=tk.BOTH)

saraksta_logs = tk.Listbox(
    saraksta_ramis,
    width=68,
    height=10,
    font=("Consolas", 10),
    bg="white",
    fg="#2c3e50",
    selectbackground="#3498db"
)
saraksta_logs.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

ritjosla = tk.Scrollbar(saraksta_ramis, command=saraksta_logs.yview)
ritjosla.pack(side=tk.RIGHT, fill=tk.Y)
saraksta_logs.config(yscrollcommand=ritjosla.set)

# Dzēšanas poga
tk.Button(
    logs,
    text="🗑️ Dzēst izvēlēto ierakstu",
    command=dzest_ierakstu,
    bg="#e74c3c",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=10,
    pady=4
).pack(pady=5)

# Ievades formas bloks ar .grid() izkārtojumu
formas_ramis = tk.LabelFrame(
    logs,
    text=" Pievienot jaunu ierakstu ",
    font=("Arial", 11, "bold"),
    bg="#ffffff",
    fg="#2c3e50",
    padx=15,
    pady=12
)
formas_ramis.pack(pady=10, padx=15, fill=tk.X)

# 1. rinda: Nosaukums un Tips
tk.Label(formas_ramis, text="Nosaukums:", bg="#ffffff", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
ievade_nosaukums = tk.Entry(formas_ramis, width=24, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, padx=8, pady=5)

tk.Label(formas_ramis, text="Tips:", bg="#ffffff", font=("Arial", 10)).grid(row=0, column=2, sticky="w", pady=5)
izvele_tips = tk.StringVar(value="Filma")
izvelne_tips = tk.OptionMenu(formas_ramis, izvele_tips, "Filma", "Spēle", "Seriāls")
izvelne_tips.config(width=10, bg="#ecf0f1")
izvelne_tips.grid(row=0, column=3, padx=5, pady=5)

# 2. rinda: Žanrs un Statuss
tk.Label(formas_ramis, text="Žanrs:", bg="#ffffff", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=5)
ievade_zanrs = tk.Entry(formas_ramis, width=24, font=("Arial", 10))
ievade_zanrs.grid(row=1, column=1, padx=8, pady=5)

tk.Label(formas_ramis, text="Statuss:", bg="#ffffff", font=("Arial", 10)).grid(row=1, column=2, sticky="w", pady=5)
izvele_statuss = tk.StringVar(value="Plānots")
izvelne_statuss = tk.OptionMenu(formas_ramis, izvele_statuss, "Pabeigts", "Plānots", "Procesā")
izvelne_statuss.config(width=10, bg="#ecf0f1")
izvelne_statuss.grid(row=1, column=3, padx=5, pady=5)

# 3. rinda: Vērtējums un Pievienošanas poga
tk.Label(formas_ramis, text="Vērtējums (0-10):", bg="#ffffff", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=5)
ievade_vertejums = tk.Entry(formas_ramis, width=24, font=("Arial", 10))
ievade_vertejums.grid(row=2, column=1, padx=8, pady=5)

tk.Button(
    formas_ramis,
    text="➕ Pievienot",
    command=pievienot_ierakstu,
    bg="#27ae60",
    fg="white",
    font=("Arial", 10, "bold"),
    width=14,
    pady=3
).grid(row=2, column=2, columnspan=2, pady=8)

atjaunot_sarakstu()
logs.mainloop()
