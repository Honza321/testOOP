class pc:
    def __init__(self, znacka: str, rok_vyroby: int, model: str, barva: str, cena: float):
        self.znacka = str(znacka)
        self.rok_vyroby = int(rok_vyroby)
        self.model = str(model)
        self.barva = str(barva)
        self.cena = float(cena)

    def vypis(self):
        return f"Název pc: {self.znacka} \nRok výroby: {self.rok_vyroby} \nModel: {self.model} \nBarva: {self.barva} \n Cena včetně DPH: {self.cena} Kč,Cena bez DPH: {self.cena_bez_dph()}"
    
    def cena_bez_dph(self):
        return f" {self.cena * 0.79} kč"

class notebook(pc):
    def __init__(self, znacka: str, rok_vyroby: int, model: str, barva: str, cena: float, obrazovka_hz: int):
        super().__init__(znacka, rok_vyroby, model, barva, cena,)
        self.obrazovka_hz = int(obrazovka_hz)

class stolni_pc(pc):
    def __init__(self, znacka: str, rok_vyroby: int, model: str, barva: str, cena: float, velikost: int):
        super().__init__(znacka, rok_vyroby, model, barva, cena,)
        self.velikost = int(velikost)

    
    

    
hp = pc("HP", "2020", "Desktop M01", "Černá", "20000")
asus = pc("Asus", "2022", "Vivobook 15", "Bílá", "18000")

seznam_pc = [
    pc("HP", "2021", "Desktop M01", "Bílá", "22000"),
    pc("Asus", "2024", "Vivobook", "Bílá", "22500"),
    pc("Asus", "2023", "ProArt", "Modrá", "20000"),
    pc("Asus", "2019", "Zenbook", "Červená", "26000"),
    pc("Asus", "2024", "Chromebook", "Fialová", "22000"),
    pc("Acer", "2021", "AspireVero", "Modrá", "23000"),
    pc("Acer", "2021", "AspireGo", "Černá", "27000"),
    pc("HP", "2020", "OmniDesk", "červená", "20000"),
    pc("HP", "2021", "Z1", "Hnědá", "15000"),
    pc("HP", "2021", "Envy", "Modrá", "22000")

]

print("------------------------")
print(seznam_pc[0].znacka)
print("------------------------")

print(hp.rok_vyroby)
print(asus.model)
print(hp.vypis())
print(f"Cena auta bez DPH je: {hp.cena_bez_dph()}")
for auto in seznam_pc:
    print(pc.vypis())
    print("-" * 50) 