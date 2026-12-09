# --- BIBLIOTĒKU IMPORTĒŠANA ---
import tkinter as tk  # Galvenā bibliotēka grafiskā loga (GUI) izveidei
from tkinter import messagebox  # Modulis uznirstošajiem paziņojumu un kļūdu logiem
import json  # Modulis datu saglabāšanai un nolasīšanai JSON formātā
import os  # Modulis darbam ar failu sistēmu (lai pārbaudītu, vai fails eksistē)

# Faila nosaukums, kurā glabāsies visi kataloga ieraksti
FAILA_NOSAUKUMS = "katalogs.json"

# Sākotnējie parauga dati, ko izmanto, ja programma tiek palaista pirmo reizi un faila vēl nav
sakuma_dati = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]


# 1. FUNKCIJA: Datu ielāde un saglabāšana JSON failā
def ieladet_datus():
    # Pārbauda, vai fails 'katalogs.json' jau atrodas mapē
    if os.path.exists(FAILA_NOSAUKUMS):
        try:
            # Atver failu lasīšanas režīmā ("r") ar latviešu burtu atbalstu (utf-8)
            with open(FAILA_NOSAUKUMS, "r", encoding="utf-8") as f:
                return json.load(f)  # Pārvērš JSON tekstu atpakaļ par Python sarakstu
        except json.JSONDecodeError:
            # Ja fails ir sabojāts vai tukšs, parāda brīdinājumu un atgriež sākuma datu kopiju
            messagebox.showwarning("Brīdinājums", "Datu fails bija bojāts. Tika ielādēti sākuma dati.")
            return sakuma_dati.copy()
    # Ja fails vēl neeksistē, atgriež sākuma datu kopiju
    return sakuma_dati.copy()

def saglabat_datus():
    # Atver failu rakstīšanas režīmā ("w") un pārraksta tā saturu
    with open(FAILA_NOSAUKUMS, "w", encoding="utf-8") as f:
        # ensure_ascii=False saglabā latviešu burtus (ā, ē, ī...), indent=4 padara failu glīti lasāmu
        json.dump(katalogs, f, ensure_ascii=False, indent=4)

# Ielādē datus mainīgajā 'katalogs' uzreiz, kad programma sāk darbu
katalogs = ieladet_datus()


# 2. FUNKCIJA: Saraksta atjaunošana ekrānā
def atjaunot_sarakstu():
    # Izdzēš visus vecos ierakstus no ekrāna saraksta (no 0. pozīcijas līdz beigām)
    saraksta_logs.delete(0, tk.END)
    
    # Iet cauri katram ierakstam katalogā un piešķir tam kārtas numuru, sākot no 1
    for nr, ieraksts in enumerate(katalogs, start=1):
        # Sastāda glītu teksta rindu attēlošanai
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
        )
        # Ievieto sagatavoto rindu ekrāna saraksta beigās
        saraksta_logs.insert(tk.END, teksts)

# 3. FUNKCIJA: Jauna ieraksta pievienošana un ievades datu pārbaude (validācija)
def pievienot_ierakstu():
    # Nolasa lietotāja ievadītās vērtības; .strip() noņem liekās atstarpes sākumā un beigās
    n = ievade_nosaukums.get().strip()
    t = izvele_tips.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = izvele_statuss.get()

    # 1. PĀRBAUDE: Vai nosaukums un žanrs nav tukši
    if not n or not z:
        messagebox.showwarning("Kļūda", "Lūdzu, aizpildi gan nosaukumu, gan žanru!")
        return  # Aptur funkciju, lai nepievienotu tukšu ierakstu

    # 2. PĀRBAUDE: Vai vērtējums ir vesels skaitlis robežās no 0 līdz 10
    try:
        v = int(v_teksts)  # Mēģina pārvērst ievadīto tekstu par skaitli
        if v < 0 or v > 10:
            messagebox.showwarning("Kļūda", "Vērtējumam jābūt skaitlim no 0 līdz 10!")
            return
    except ValueError:
        # Ja lietotājs ierakstīja burtus vai atstāja lauku tukšu, programma neavarē, bet parāda kļūdu
        messagebox.showerror("Kļūda", "Vērtējuma laukā jāievada vesels skaitlis!")
        return

    # 3. PĀRBAUDE: Drošības pārbaude, vai tips un statuss atbilst atļautajām vērtībām
    if t not in ["Filma", "Spēle"] or s not in ["Pabeigts", "Plānots"]:
        messagebox.showerror("Kļūda", "Nederīga tipa vai statusa vērtība!")
        return

    # Pievieno jauno ierakstu kā vārdnīcu (dictionary) kopējam sarakstam
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    saglabat_datus()    # Saglabā atjaunoto sarakstu JSON failā
    atjaunot_sarakstu() # Pārzīmē sarakstu ekrānā, lai redzētu jauno ierakstu

    # Notīra ievades laukus nākamajam ierakstam un atiestata izvēlnes uz sākuma vērtībām
    ievade_nosaukums.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    izvele_tips.set("Filma")
    izvele_statuss.set("Plānots")

    # Paziņo lietotājam par veiksmīgu pievienošanu
    messagebox.showinfo("Veiksmīgi", f"Ieraksts '{n}' veiksmīgi pievienots katalogam!")


# 4. FUNKCIJA: Izvēlētā ieraksta dzēšana
def dzest_ierakstu():
    # Noskaidro, kura rinda sarakstā ir iezīmēta ar peli
    izveletais = saraksta_logs.curselection()
    
    # Ja nekas nav iezīmēts, parāda paziņojumu un pārtrauc funkciju
    if not izveletais:
        messagebox.showinfo("Info", "Vispirms izvēlies ierakstu sarakstā, ko vēlies dzēst.")
        return

    indekss = izveletais[0]  # Iegūst iezīmētā ieraksta kārtas numuru (indeksu)
    nosaukums = katalogs[indekss]["nosaukums"]  # Atrod ieraksta nosaukumu paziņojumam

    # Prasa lietotājam apstiprinājumu (Jā / Nē)
    if messagebox.askyesno("Apstiprināt", f"Vai tiešām dzēst '{nosaukums}'?"):
        katalogs.pop(indekss) # Izņem ierakstu no saraksta
        saglabat_datus()      # Saglabā izmaiņas failā
        atjaunot_sarakstu()   # Atjauno sarakstu ekrānā
        messagebox.showinfo("Dzēsts", f"Ieraksts '{nosaukums}' tika izdzēsts.")


# 5. GRAFISKĀ SASKARNE (GUI) - Loga un elementu izkārtojums
logs = tk.Tk()  # Izveido galveno programmas logu
logs.title("Filmu un spēļu katalogs v0.2")  # Loga virsraksts
logs.geometry("560x520")  # Loga izmērs pikseļos (platums x augstums)
logs.configure(bg="#eef2f7")  # Loga fona krāsa

# Galvenais virsraksts loga augšpusē
virsraksts = tk.Label(
    logs,
    text="🎬 Mans filmu un spēļu katalogs 🎮",
    font=("Arial", 15, "bold"),
    bg="#2c3e50",
    fg="white",
    pady=10
)
virsraksts.pack(fill=tk.X)  # Izstiepj virsrakstu pa visu loga platumu

# Rāmis, kurā atradīsies saraksts un ritjosla
saraksta_ramis = tk.Frame(logs, bg="#eef2f7")
saraksta_ramis.pack(pady=10, padx=15, fill=tk.BOTH)

# Saraksta logs (Listbox), kurā redzami visi ieraksti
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

# Vertikālā ritjosla (Scrollbar) saraksta ritināšanai
ritjosla = tk.Scrollbar(saraksta_ramis, command=saraksta_logs.yview)
ritjosla.pack(side=tk.RIGHT, fill=tk.Y)
saraksta_logs.config(yscrollcommand=ritjosla.set)  # Sasaista ritjoslu ar sarakstu

# Poga izvēlētā ieraksta dzēšanai
tk.Button(
    logs,
    text="🗑️ Dzēst izvēlēto ierakstu",
    command=dzest_ierakstu,  # Nospiežot pogu, izsauc funkciju dzest_ierakstu
    bg="#e74c3c",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=10,
    pady=4
).pack(pady=5)

# Rāmis jauna ieraksta ievades formai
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

# --- 1. rinda formā: Nosaukums un Tips (izkārtots tabulas veidā ar .grid) ---
tk.Label(formas_ramis, text="Nosaukums:", bg="#ffffff", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
ievade_nosaukums = tk.Entry(formas_ramis, width=24, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, padx=8, pady=5)

tk.Label(formas_ramis, text="Tips:", bg="#ffffff", font=("Arial", 10)).grid(row=0, column=2, sticky="w", pady=5)
izvele_tips = tk.StringVar(value="Filma")  # Mainīgais, kas glabā izvēlēto tipu (noklusējumā "Filma")
izvelne_tips = tk.OptionMenu(formas_ramis, izvele_tips, "Filma", "Spēle")  # Nolaižamā izvēlne
izvelne_tips.config(width=10, bg="#ecf0f1")
izvelne_tips.grid(row=0, column=3, padx=5, pady=5)

# --- 2. rinda formā: Žanrs un Statuss ---
tk.Label(formas_ramis, text="Žanrs:", bg="#ffffff", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=5)
ievade_zanrs = tk.Entry(formas_ramis, width=24, font=("Arial", 10))
ievade_zanrs.grid(row=1, column=1, padx=8, pady=5)

tk.Label(formas_ramis, text="Statuss:", bg="#ffffff", font=("Arial", 10)).grid(row=1, column=2, sticky="w", pady=5)
izvele_statuss = tk.StringVar(value="Plānots")  # Mainīgais, kas glabā izvēlēto statusu
izvelne_statuss = tk.OptionMenu(formas_ramis, izvele_statuss, "Pabeigts", "Plānots")
izvelne_statuss.config(width=10, bg="#ecf0f1")
izvelne_statuss.grid(row=1, column=3, padx=5, pady=5)

# --- 3. rinda formā: Vērtējums un Pievienošanas poga ---
tk.Label(formas_ramis, text="Vērtējums (0-10):", bg="#ffffff", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=5)
ievade_vertejums = tk.Entry(formas_ramis, width=24, font=("Arial", 10))
ievade_vertejums.grid(row=2, column=1, padx=8, pady=5)

tk.Button(
    formas_ramis,
    text="➕ Pievienot",
    command=pievienot_ierakstu,  # Nospiežot pogu, izsauc funkciju pievienot_ierakstu
    bg="#27ae60",
    fg="white",
    font=("Arial", 10, "bold"),
    width=14,
    pady=3
).grid(row=2, column=2, columnspan=2, pady=8)  # columnspan=2 apvieno 2 kolonnas pogai


# 6. PROGRAMMAS PALAIŠANA
atjaunot_sarakstu()  # Ielādē sākotnējo sarakstu ekrānā pirms loga parādīšanas
logs.mainloop()      # Palaiž galveno ciklu, kas uztur logu atvērtu un gaida lietotāja darbības
