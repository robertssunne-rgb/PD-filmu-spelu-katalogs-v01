# --- BIBLIOTĒKU IMPORTĒŠANA ---
import tkinter as tk  # Galvenā bibliotēka grafiskā loga (GUI) izveidei
from tkinter import messagebox  # Modulis uznirstošajiem paziņojumu un kļūdu logiem
import json  # Modulis datu saglabāšanai un nolasīšanai JSON formātā
import os  # Modulis darbam ar failu sistēmu (lai pārbaudītu, vai fails eksistē)
import random  # Modulis nejauša ieraksta izvēlei ("Ko skatīties / spēlēt?" funkcijai)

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

# 2. FUNKCIJA: Saraksta atjaunošana ekrānā (atbalsta gan pilno, gan filtrēto sarakstu)
def atjaunot_sarakstu(atteloamie_dati=None):
    # Ja funkcijai nav padots filtrēts saraksts, parāda pilno katalogu
    if atteloamie_dati is None:
        atteloamie_dati = katalogs

    # Izdzēš visus vecos ierakstus no ekrāna saraksta (no 0. pozīcijas līdz beigām)
    saraksta_logs.delete(0, tk.END)
    
    # Iet cauri katram ierakstam sarakstā un piešķir tam kārtas numuru, sākot no 1
    for nr, ieraksts in enumerate(atteloamie_dati, start=1):
        # Sastāda glītu teksta rindu attēlošanai
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
        )
        # Ievieto sagatavoto rindu ekrāna saraksta beigās
        saraksta_logs.insert(tk.END, teksts)

# 3. FUNKCIJA: "Ko skatīties / spēlēt šovakar?" (nejauša izvēle no plānotajiem)
def ko_skatities_spelet():
    # Izveido tukšu sarakstu un salasa tajā tikai ierakstus ar statusu "Plānots"
    planotie = []
    for ieraksts in katalogs:
        if ieraksts["statuss"] == "Plānots":
            planotie.append(ieraksts)

    # Pārbauda, vai plānoto saraksts nav tukšs (lai izvairītos no kļūdas)
    if len(planotie) == 0:
        messagebox.showinfo(
            "Nav plānoto ierakstu",
            "Tavā plānoto darbu sarakstā šobrīd nekā nav! Pievieno jaunu filmu vai spēli ar statusu 'Plānots'."
        )
        return

    # Ar random.choice() izvēlas vienu nejaušu ierakstu un parāda to uznirstošajā logā
    izvele = random.choice(planotie)
    messagebox.showinfo(
        "🎲 Vakara ieteikums",
        f"Šovakar iesakām:\n\n"
        f"🎬 Nosaukums: {izvele['nosaukums']}\n"
        f"📌 Tips: {izvele['tips']}\n"
        f"🏷️ Žanrs: {izvele['zanrs']}"
    )

# 4. FUNKCIJA: Meklēšana un filtrēšana pēc teksta un tipa
def meklet_ierakstus():
    # Nolasa meklējamo tekstu, noņem liekās atstarpes un pārvērš mazajos burtos
    meklejamais = ievade_meklesana.get().strip().lower()
    # Nolasa izvēlēto tipa filtru ("Visi", "Filma" vai "Spēle")
    filtra_tips = izvele_filtra_tips.get()

    atrastie = []
    for ieraksts in katalogs:
        # Pārbauda, vai ieraksta tips sakrīt ar izvēlēto filtru (vai ir izvēlēts "Visi")
        tips_atbilst = (filtra_tips == "Visi") or (ieraksts["tips"] == filtra_tips)

        # Pārbauda, vai meklējamais teksts ir atrodams nosaukumā VAI žanrā
        teksts_atbilst = (
            meklejamais in ieraksts["nosaukums"].lower()
            or meklejamais in ieraksts["zanrs"].lower()
        )

        # Ja abi nosacījumi izpildās, pievieno ierakstu atrasto sarakstam
        if tips_atbilst and teksts_atbilst:
            atrastie.append(ieraksts)

    # Ja nekas netika atrasts, parāda paziņojumu un atstāj pilno sarakstu neskartu
    if len(atrastie) == 0:
        messagebox.showinfo("Meklēšanas rezultāts", "Nekas netika atrasts")
        return

    # Parāda ekrānā tikai atrastos ierakstus
    atjaunot_sarakstu(atrastie)

def notirit_meklesanu():
    # Iztīra meklēšanas lauku, atiestata filtru uz "Visi" un parāda pilno katalogu
    ievade_meklesana.delete(0, tk.END)
    izvele_filtra_tips.set("Visi")
    atjaunot_sarakstu()

# 5. FUNKCIJA: Jauna ieraksta pievienošana un ievades datu pārbaude (validācija)
def pievienot_ierakstu():
    # Nolasa lietotāja ievadītās vērtības; .strip() noņem liekās atstarpes sākumā un beigās
    n = ievade_nosaukums.get().strip()
    t = izvele_tips.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = izvele_statuss.get()

    # 1. pārbaude: Vai nosaukums un žanrs nav tukši
    if not n or not z:
        messagebox.showwarning("Kļūda", "Lūdzu, aizpildi gan nosaukumu, gan žanru!")
        return  # Aptur funkciju, lai nepievienotu tukšu ierakstu

    # 2. pārbaude: Vai vērtējums ir vesels skaitlis robežās no 0 līdz 10
    try:
        v = int(v_teksts)  # Mēģina pārvērst ievadīto tekstu par skaitli
        if v < 0 or v > 10:
            messagebox.showwarning("Kļūda", "Vērtējumam jābūt skaitlim no 0 līdz 10!")
            return
    except ValueError:
        # Ja lietotājs ierakstīja burtus vai atstāja lauku tukšu, programma neavarē, bet parāda kļūdu
        messagebox.showerror("Kļūda", "Vērtējuma laukā jāievada vesels skaitlis!")
        return

    # 3. pārbaude: Drošības pārbaude, vai tips un statuss atbilst atļautajām vērtībām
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

    saglabat_datus()     # Saglabā atjaunoto sarakstu JSON failā
    notirit_meklesanu()  # Atjauno pilno sarakstu ekrānā

    # Notīra ievades laukus nākamajam ierakstam un atiestata izvēlnes uz sākuma vērtībām
    ievade_nosaukums.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    izvele_tips.set("Filma")
    izvele_statuss.set("Plānots")

    # Paziņo lietotājam par veiksmīgu pievienošanu
    messagebox.showinfo("Veiksmīgi", f"Ieraksts '{n}' veiksmīgi pievienots katalogam!")

# 6. FUNKCIJA: Izvēlētā ieraksta dzēšana
def dzest_ierakstu():
    # Noskaidro, kura rinda sarakstā ir iezīmēta ar peli
    izveletais = saraksta_logs.curselection()
    
    # Ja nekas nav iezīmēts, parāda paziņojumu un pārtrauc funkciju
    if not izveletais:
        messagebox.showinfo("Info", "Vispirms izvēlies ierakstu sarakstā, ko vēlies dzēst.")
        return

    # Nolasa iezīmētās rindas tekstu un izgūst no tā ieraksta nosaukumu (starp ". " un " (")
    izveletais_teksts = saraksta_logs.get(izveletais[0])
    nosaukums = izveletais_teksts.split(". ", 1)[1].split(" (")[0]

    # Prasa lietotājam apstiprinājumu (Jā / Nē)
    if messagebox.askyesno("Apstiprināt", f"Vai tiešām dzēst '{nosaukums}'?"):
        # Atrod īsto ierakstu kopējā katalogā pēc nosaukuma un izdzēš to (strādā arī pēc meklēšanas)
        for i, ieraksts in enumerate(katalogs):
            if ieraksts["nosaukums"] == nosaukums:
                katalogs.pop(i)
                break
        saglabat_datus()     # Saglabā izmaiņas failā
        notirit_meklesanu()  # Atjauno sarakstu ekrānā
        messagebox.showinfo("Dzēsts", f"Ieraksts '{nosaukums}' tika izdzēsts.")

# 7. GRAFISKĀ SASKARNE (GUI) - Loga un elementu izkārtojums
logs = tk.Tk()  # Izveido galveno programmas logu
logs.title("Filmu un spēļu katalogs v1.0")  # Loga virsraksts
logs.geometry("580x610")  # Loga izmērs pikseļos (platums x augstums)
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

# Meklēšanas un filtrēšanas josla
meklesanas_ramis = tk.Frame(logs, bg="#eef2f7")
meklesanas_ramis.pack(pady=(10, 4), padx=15, fill=tk.X)

tk.Label(meklesanas_ramis, text="Meklēt:", bg="#eef2f7", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
ievade_meklesana = tk.Entry(meklesanas_ramis, width=20, font=("Arial", 10))
ievade_meklesana.pack(side=tk.LEFT, padx=5)

izvele_filtra_tips = tk.StringVar(value="Visi")  # Mainīgais filtra izvēlnei (noklusējumā "Visi")
izvelne_filtra_tips = tk.OptionMenu(meklesanas_ramis, izvele_filtra_tips, "Visi", "Filma", "Spēle")
izvelne_filtra_tips.config(width=7, bg="#ffffff", font=("Arial", 9))
izvelne_filtra_tips.pack(side=tk.LEFT, padx=3)

# Poga meklēšanas uzsākšanai
tk.Button(
    meklesanas_ramis,
    text="🔍 Meklēt",
    command=meklet_ierakstus,
    bg="#3498db",
    fg="white",
    font=("Arial", 9, "bold"),
    padx=8
).pack(side=tk.LEFT, padx=3)

# Poga meklēšanas filtra notīrīšanai
tk.Button(
    meklesanas_ramis,
    text="✖ Visi",
    command=notirit_meklesanu,
    bg="#7f8c8d",
    fg="white",
    font=("Arial", 9, "bold"),
    padx=6
).pack(side=tk.LEFT, padx=2)

# Rāmis, kurā atradīsies saraksts un ritjosla
saraksta_ramis = tk.Frame(logs, bg="#eef2f7")
saraksta_ramis.pack(pady=6, padx=15, fill=tk.BOTH)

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

# Darbību pogu josla (nejaušā izvēle un dzēšana)
pogu_ramis = tk.Frame(logs, bg="#eef2f7")
pogu_ramis.pack(pady=5)

# Poga nejauša ieteikuma saņemšanai no plānotajiem darbiem
tk.Button(
    pogu_ramis,
    text="🎲 Ko skatīties / spēlēt šovakar?",
    command=ko_skatities_spelet,
    bg="#8e44ad",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=10,
    pady=4
).pack(side=tk.LEFT, padx=6)

# Poga izvēlētā ieraksta dzēšanai
tk.Button(
    pogu_ramis,
    text="🗑️ Dzēst izvēlēto ierakstu",
    command=dzest_ierakstu,
    bg="#e74c3c",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=10,
    pady=4
).pack(side=tk.LEFT, padx=6)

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

# 1. rinda formā: Nosaukums un Tips (izkārtots tabulas veidā ar .grid)
tk.Label(formas_ramis, text="Nosaukums:", bg="#ffffff", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
ievade_nosaukums = tk.Entry(formas_ramis, width=24, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, padx=8, pady=5)

tk.Label(formas_ramis, text="Tips:", bg="#ffffff", font=("Arial", 10)).grid(row=0, column=2, sticky="w", pady=5)
izvele_tips = tk.StringVar(value="Filma")  # Mainīgais, kas glabā izvēlēto tipu (noklusējumā "Filma")
izvelne_tips = tk.OptionMenu(formas_ramis, izvele_tips, "Filma", "Spēle")  # Nolaižamā izvēlne
izvelne_tips.config(width=10, bg="#ecf0f1")
izvelne_tips.grid(row=0, column=3, padx=5, pady=5)

# 2. rinda formā: Žanrs un Statuss
tk.Label(formas_ramis, text="Žanrs:", bg="#ffffff", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=5)
ievade_zanrs = tk.Entry(formas_ramis, width=24, font=("Arial", 10))
ievade_zanrs.grid(row=1, column=1, padx=8, pady=5)

tk.Label(formas_ramis, text="Statuss:", bg="#ffffff", font=("Arial", 10)).grid(row=1, column=2, sticky="w", pady=5)
izvele_statuss = tk.StringVar(value="Plānots")  # Mainīgais, kas glabā izvēlēto statusu
izvelne_statuss = tk.OptionMenu(formas_ramis, izvele_statuss, "Pabeigts", "Plānots")
izvelne_statuss.config(width=10, bg="#ecf0f1")
izvelne_statuss.grid(row=1, column=3, padx=5, pady=5)

# 3. rinda formā: Vērtējums un Pievienošanas poga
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
).grid(row=2, column=2, columnspan=2, pady=8)  # columnspan=2 apvieno 2 kolonnas pogai

# 8. PROGRAMMAS PALAIŠANA
atjaunot_sarakstu()  # Ielādē sākotnējo sarakstu ekrānā pirms loga parādīšanas
logs.mainloop()      # Palaiž galveno ciklu, kas uztur logu atvērtu un gaida lietotāja darbības
