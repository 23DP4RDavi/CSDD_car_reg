from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent
RAW_PATH = ROOT / "dati" / "96ca9430-f4df-4d2a-b17b-ba865d8a5b54.csv"
CLEAN_PATH = ROOT / "tirs.csv"
RAW_COLUMNS = [
    "portala_id",
    "marka",
    "modelis",
    "veids",
    "degviela",
    "krasa",
    "izlaiduma_gads",
    "pilna_masa",
    "pasmasa",
]
FUELS = ["Dīzeļdegviela", "Benzīns", "Elektrība", "Elektrība un benzīns"]
MODEL_COLUMNS = ["marka", "modelis", "izlaiduma_gads", "pasmasa", "degviela"]


def main():
    # Portāls pirmajai auto rindai piešķīra kolonnu virsrakstu lomu, tāpēc to lasām kā datus un norādām kolonnu nosaukumus paši.
    cars = pd.read_csv(
        RAW_PATH, header=None, names=RAW_COLUMNS, dtype=str, keep_default_na=False
    )
    print(f"Sākumā: {len(cars):,} automobiļu ieraksti (ieskaitot atgūto pirmo rindu)")

    # Atlasām CSDD kategoriju “Vieglais pasažieru”, lai modelī nemācītos no kravas auto, autobusiem un citām kategorijām.
    passenger = cars["veids"].eq("Vieglais pasažieru")
    print(f"Ārpus izvēlētās auto kategorijas: {(~passenger).sum():,}")
    cars = cars.loc[passenger]

    # Atstājam četras izvēlētās degvielas klases, lai jauktās gāzes etiķetes un nezināmas klases nejauktu salīdzinājumu.
    selected_fuel = cars["degviela"].isin(FUELS)
    print(f"Degviela ārpus četrām izvēlētajām klasēm: {(~selected_fuel).sum():,}")
    cars = cars.loc[selected_fuel, MODEL_COLUMNS].copy()

    # Noņemam atstarpes markas un modeļa vērtībām, lai atšķirīgs pieraksts neradītu mākslīgas kategorijas.
    for column in ["marka", "modelis"]:
        cars[column] = cars[column].str.strip()

    # Atmetam ierakstus bez markas vai modeļa, jo šie lauki ir modeļa ievades dati.
    missing_name = cars[["marka", "modelis"]].eq("").any(axis=1)
    print(f"Trūkst markas vai modeļa: {missing_name.sum():,}")
    cars = cars.loc[~missing_name].copy()

    # Pārveidojam izlaiduma gadu par skaitli un atmetam gadus ārpus vēsturiskā diapazona līdz 2025. gada momentuzņēmumam.
    cars["izlaiduma_gads"] = pd.to_numeric(cars["izlaiduma_gads"], errors="coerce")
    invalid_year = ~cars["izlaiduma_gads"].between(1886, 2025)
    print(f"Nederīgs vai trūkstošs izlaiduma gads: {invalid_year.sum():,}")
    cars = cars.loc[~invalid_year].copy()

    # Pārveidojam pašmasu par skaitli un izmetam nulles, negatīvas vai trūkstošas vērtības, jo auto pašmasai jābūt pozitīvai.
    cars["pasmasa"] = pd.to_numeric(cars["pasmasa"], errors="coerce")
    invalid_mass = ~(cars["pasmasa"] > 0)
    print(f"Nederīga vai trūkstoša pašmasa: {invalid_mass.sum():,}")
    cars = cars.loc[~invalid_mass]

    # Saglabājam atlasītos laukus atsevišķā failā un paturam vienādas specifikācijas, jo dažādiem auto tās var sakrist.
    cars.to_csv(CLEAN_PATH, index=False)
    print(f"Beigās: {len(cars):,} ieraksti")
    print(cars["degviela"].value_counts().to_string())


if __name__ == "__main__":
    main()
