<<<<<<< HEAD

# Filmu un spēļu katalogs v0.2 (B variants - Tkinter)

=======
# Filmu un spēļu katalogs v0.2 (B variants - Tkinter)
>>>>>>> ab9cb43c63900b90403f0d492205eefec2a6aa23
import tkinter as tk
from tkinter import messagebox, ttk

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]


<<<<<<< HEAD
# Ievades datu pārbaude
def parbaudit_ievadi(nosaukums, tips, zanrs, vertejums, statuss):
    nosaukums = nosaukums.strip()
    zanrs = zanrs.strip()

    if nosaukums == "":
        raise ValueError("Nosaukums nedrīkst būt tukšs!")

    if zanrs == "":
        raise ValueError("Žanrs nedrīkst būt tukšs!")

    try:
        vertejums = int(vertejums)
    except ValueError:
        raise ValueError("Vērtējumam jābūt veselam skaitlim!")

    if not 0 <= vertejums <= 10:
        raise ValueError("Vērtējumam jābūt no 0 līdz 10!")

    if tips not in ["Filma", "Spēle"]:
        raise ValueError("Nepareizs ieraksta tips!")

    if statuss not in ["Pabeigts", "Plānots"]:
        raise ValueError("Nepareizs statuss!")

    return {
        "nosaukums": nosaukums,
        "tips": tips,
        "zanrs": zanrs,
        "vertejums": vertejums,
        "statuss": statuss
    }


# Kataloga tabulas atjaunošana
def atjaunot_sarakstu():
    for rinda in saraksta_logs.get_children():
        saraksta_logs.delete(rinda)

    for nr, ieraksts in enumerate(katalogs, start=1):
        saraksta_logs.insert(
            "", tk.END,
            values=(
                nr,
                ieraksts["nosaukums"],
                ieraksts["tips"],
                ieraksts["zanrs"],
                f"{ieraksts['vertejums']}/10",
                ieraksts["statuss"]
            ),
            tags=(ieraksts["statuss"],)
        )


# Ievades lauku notīrīšana
=======
def parbaudit_ievadi(nosaukums, tips, zanrs, vertejums, statuss):
    nosaukums = nosaukums.strip()
    zanrs = zanrs.strip()
    if not nosaukums or not zanrs:
        raise ValueError("Nosaukums un žanrs nedrīkst būt tukši!")
    try:
        vertejums = int(vertejums)
    except ValueError:
        raise ValueError("Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
    if not 0 <= vertejums <= 10:
        raise ValueError("Vērtējumam jābūt robežās no 0 līdz 10!")
    if tips not in ["Filma", "Spēle"]:
        raise ValueError("Izvēlies tipu: Filma vai Spēle!")
    if statuss not in ["Pabeigts", "Plānots"]:
        raise ValueError("Izvēlies statusu: Pabeigts vai Plānots!")
    return {"nosaukums": nosaukums, "tips": tips, "zanrs": zanrs,
            "vertejums": vertejums, "statuss": statuss}


def atjaunot_sarakstu():
    for rinda in saraksta_logs.get_children():
        saraksta_logs.delete(rinda)
    for nr, ieraksts in enumerate(katalogs, start=1):
        saraksta_logs.insert("", tk.END, values=(
            nr, ieraksts["nosaukums"], ieraksts["tips"],
            ieraksts["zanrs"], f"{ieraksts['vertejums']}/10",
            ieraksts["statuss"]), tags=(ieraksts["statuss"],))


>>>>>>> ab9cb43c63900b90403f0d492205eefec2a6aa23
def notirit_laukus():
    ievade_nosaukums.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
<<<<<<< HEAD

    tips_var.set("Filma")
    statuss_var.set("Plānots")

    ievade_nosaukums.focus_set()


# Jauna ieraksta pievienošana
def pievienot_ierakstu():
    try:
        ieraksts = parbaudit_ievadi(
            ievade_nosaukums.get(),
            tips_var.get(),
            ievade_zanrs.get(),
            ievade_vertejums.get(),
            statuss_var.get()
        )

    except ValueError as kluda:
        messagebox.showerror("Ievades kļūda", str(kluda))
        return

    katalogs.append(ieraksts)

    atjaunot_sarakstu()
    notirit_laukus()

    messagebox.showinfo(
        "Veiksmīgi",
        "Ieraksts veiksmīgi pievienots katalogam!"
    )


# Lietotāja saskarnes izveidošana
def izveidot_saskarni():
    global logs, saraksta_logs
    global ievade_nosaukums, ievade_zanrs
    global ievade_vertejums, tips_var, statuss_var

    logs = tk.Tk()
    logs.title("Filmu un spēļu katalogs v0.2")
    logs.geometry("850x530")
    logs.minsize(720, 480)
    logs.configure(bg="#edf2f7")

    logs.columnconfigure(0, weight=1)
    logs.rowconfigure(1, weight=1)

    # Programmas virsraksts
    tk.Label(
        logs,
        text="Mans filmu un spēļu katalogs",
        font=("Arial", 20, "bold"),
        bg="#20354d",
        fg="white",
        pady=15
    ).grid(row=0, column=0, sticky="ew")

    # Tabulas bloks
    tabulas_bloks = tk.Frame(logs, bg="#edf2f7")
    tabulas_bloks.grid(
        row=1, column=0,
        padx=20, pady=15,
        sticky="nsew"
    )

    tabulas_bloks.columnconfigure(0, weight=1)
    tabulas_bloks.rowconfigure(0, weight=1)

    # Tabulas kolonnas
    kolonnas = (
        "nr", "nosaukums", "tips",
        "zanrs", "vertejums", "statuss"
    )

    saraksta_logs = ttk.Treeview(
        tabulas_bloks,
        columns=kolonnas,
        show="headings",
        height=8
    )

    virsraksti = (
        "Nr.", "Nosaukums", "Tips",
        "Žanrs", "Vērtējums", "Statuss"
    )

    platumi = (45, 205, 85, 110, 100, 110)

    for kolonna, virsraksts, platums in zip(
        kolonnas, virsraksti, platumi
    ):
        saraksta_logs.heading(kolonna, text=virsraksts)
        saraksta_logs.column(
            kolonna,
            width=platums,
            minwidth=40,
            anchor="center",
            stretch=(kolonna == "nosaukums")
        )

    # Statusu krāsas
    saraksta_logs.tag_configure(
        "Pabeigts", foreground="#16713c"
    )

    saraksta_logs.tag_configure(
        "Plānots", foreground="#856100"
    )

    saraksta_logs.grid(
        row=0, column=0, sticky="nsew"
    )

    # Ritināšanas josla
    ritjosla = ttk.Scrollbar(
        tabulas_bloks,
        orient="vertical",
        command=saraksta_logs.yview
    )

    ritjosla.grid(row=0, column=1, sticky="ns")
    saraksta_logs.configure(yscrollcommand=ritjosla.set)

    # Ievades lauku bloks
    forma = tk.LabelFrame(
        logs,
        text="Jauns ieraksts",
        bg="white",
        fg="#20354d",
        font=("Arial", 12, "bold"),
        padx=15,
        pady=10
    )

    forma.grid(
        row=2, column=0,
        padx=20, pady=(0, 15),
        sticky="ew"
    )

    forma.columnconfigure(1, weight=1)
    forma.columnconfigure(3, weight=1)

    # Nosaukuma ievade
    tk.Label(
        forma, text="Nosaukums:", bg="white"
    ).grid(row=0, column=0, padx=5, pady=6, sticky="w")

    ievade_nosaukums = tk.Entry(forma)
    ievade_nosaukums.grid(
        row=0, column=1, padx=5, pady=6, sticky="ew"
    )

    # Žanra ievade
    tk.Label(
        forma, text="Žanrs:", bg="white"
    ).grid(row=0, column=2, padx=5, pady=6, sticky="w")

    ievade_zanrs = tk.Entry(forma)
    ievade_zanrs.grid(
        row=0, column=3, padx=5, pady=6, sticky="ew"
    )

    # Tipa izvēlne
    tk.Label(
        forma, text="Tips:", bg="white"
    ).grid(row=1, column=0, padx=5, pady=6, sticky="w")

    tips_var = tk.StringVar(value="Filma")

    tk.OptionMenu(
        forma, tips_var, "Filma", "Spēle"
    ).grid(row=1, column=1, padx=5, sticky="ew")

    # Statusa izvēlne
    tk.Label(
        forma, text="Statuss:", bg="white"
    ).grid(row=1, column=2, padx=5, pady=6, sticky="w")

    statuss_var = tk.StringVar(value="Plānots")

    tk.OptionMenu(
        forma, statuss_var, "Pabeigts", "Plānots"
    ).grid(row=1, column=3, padx=5, sticky="ew")

    # Vērtējuma ievade
    tk.Label(
        forma, text="Vērtējums (0-10):", bg="white"
    ).grid(row=2, column=0, padx=5, pady=6, sticky="w")

    ievade_vertejums = tk.Entry(forma)
    ievade_vertejums.grid(
        row=2, column=1, padx=5, pady=6, sticky="ew"
    )

    # Ieraksta pievienošanas poga
    tk.Button(
        forma,
        text="Pievienot ierakstu",
        command=pievienot_ierakstu,
        bg="#2466aa",
        fg="white",
        activebackground="#1c548c",
        activeforeground="white",
        font=("Arial", 11, "bold"),
        padx=12,
        pady=5
    ).grid(
        row=2, column=2,
        columnspan=2,
        padx=5, pady=6,
        sticky="ew"
    )

=======
    tips_var.set("Filma")
    statuss_var.set("Plānots")
    ievade_nosaukums.focus_set()


def pievienot_ierakstu():
    try:
        ieraksts = parbaudit_ievadi(ievade_nosaukums.get(), tips_var.get(),
                                    ievade_zanrs.get(), ievade_vertejums.get(),
                                    statuss_var.get())
    except ValueError as kluda:
        messagebox.showerror("Ievades kļūda", str(kluda), parent=logs)
        return
    katalogs.append(ieraksts)
    atjaunot_sarakstu()
    notirit_laukus()
    messagebox.showinfo("Veiksmīgi", "Ieraksts pievienots katalogam!", parent=logs)


def izveidot_saskarni():
    global logs, saraksta_logs, ievade_nosaukums, ievade_zanrs
    global ievade_vertejums, tips_var, statuss_var

    logs = tk.Tk()
    logs.title("Filmu un spēļu katalogs v0.2")
    logs.geometry("850x530")
    logs.minsize(720, 480)
    logs.configure(bg="#edf2f7")
    logs.columnconfigure(0, weight=1)
    logs.rowconfigure(1, weight=1)

    tk.Label(logs, text="Mans filmu un spēļu katalogs", font=("Arial", 20, "bold"),
             bg="#20354d", fg="white", pady=15).grid(row=0, column=0, sticky="ew")

    tabulas_bloks = tk.Frame(logs, bg="#edf2f7")
    tabulas_bloks.grid(row=1, column=0, padx=20, pady=15, sticky="nsew")
    tabulas_bloks.columnconfigure(0, weight=1)
    tabulas_bloks.rowconfigure(0, weight=1)

    kolonnas = ("nr", "nosaukums", "tips", "zanrs", "vertejums", "statuss")
    saraksta_logs = ttk.Treeview(tabulas_bloks, columns=kolonnas, show="headings", height=8)
    virsraksti = ("Nr.", "Nosaukums", "Tips", "Žanrs", "Vērtējums", "Statuss")
    platumi = (45, 205, 85, 110, 100, 110)
    for kolonna, virsraksts, platums in zip(kolonnas, virsraksti, platumi):
        saraksta_logs.heading(kolonna, text=virsraksts)
        saraksta_logs.column(kolonna, width=platums, minwidth=40, anchor="center",
                             stretch=(kolonna == "nosaukums"))
    saraksta_logs.tag_configure("Pabeigts", foreground="#16713c")
    saraksta_logs.tag_configure("Plānots", foreground="#856100")
    saraksta_logs.grid(row=0, column=0, sticky="nsew")
    ritjosla = ttk.Scrollbar(tabulas_bloks, orient="vertical", command=saraksta_logs.yview)
    ritjosla.grid(row=0, column=1, sticky="ns")
    saraksta_logs.configure(yscrollcommand=ritjosla.set)

    forma = tk.LabelFrame(logs, text="Jauns ieraksts", bg="white", fg="#20354d",
                          font=("Arial", 12, "bold"), padx=15, pady=10)
    forma.grid(row=2, column=0, padx=20, pady=(0, 15), sticky="ew")
    forma.columnconfigure(1, weight=1)
    forma.columnconfigure(3, weight=1)

    tk.Label(forma, text="Nosaukums:", bg="white").grid(row=0, column=0, padx=5, pady=6, sticky="w")
    ievade_nosaukums = tk.Entry(forma)
    ievade_nosaukums.grid(row=0, column=1, padx=5, pady=6, sticky="ew")
    tk.Label(forma, text="Žanrs:", bg="white").grid(row=0, column=2, padx=5, pady=6, sticky="w")
    ievade_zanrs = tk.Entry(forma)
    ievade_zanrs.grid(row=0, column=3, padx=5, pady=6, sticky="ew")

    tk.Label(forma, text="Tips:", bg="white").grid(row=1, column=0, padx=5, pady=6, sticky="w")
    tips_var = tk.StringVar(value="Filma")
    tk.OptionMenu(forma, tips_var, "Filma", "Spēle").grid(row=1, column=1, padx=5, sticky="ew")
    tk.Label(forma, text="Statuss:", bg="white").grid(row=1, column=2, padx=5, pady=6, sticky="w")
    statuss_var = tk.StringVar(value="Plānots")
    tk.OptionMenu(forma, statuss_var, "Pabeigts", "Plānots").grid(row=1, column=3, padx=5, sticky="ew")

    tk.Label(forma, text="Vērtējums (0–10):", bg="white").grid(row=2, column=0, padx=5, pady=6, sticky="w")
    ievade_vertejums = tk.Entry(forma)
    ievade_vertejums.grid(row=2, column=1, padx=5, pady=6, sticky="ew")
    tk.Button(forma, text="Pievienot ierakstu", command=pievienot_ierakstu,
              bg="#2466aa", fg="white", activebackground="#1c548c", activeforeground="white",
              font=("Arial", 11, "bold"), padx=12, pady=5).grid(row=2, column=2, columnspan=2, padx=5, pady=6, sticky="ew")
>>>>>>> ab9cb43c63900b90403f0d492205eefec2a6aa23
    atjaunot_sarakstu()
    ievade_nosaukums.focus_set()


<<<<<<< HEAD
# Programmas palaišana
=======
>>>>>>> ab9cb43c63900b90403f0d492205eefec2a6aa23
if __name__ == "__main__":
    izveidot_saskarni()
    logs.mainloop()
