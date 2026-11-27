# Vai pēc auto parametriem var noteikt degvielas veidu?

Lēmumu koks pēc auto markas, modeļa, izlaiduma gada un pašmasas mēģina noteikt, kāds degvielas veids tam norādīts CSDD reģistrā. Modelis izvēlas vienu no četrām klasēm: benzīns, dīzeļdegviela, elektrība vai elektrība kopā ar benzīnu.

## Palaišana Windows vidē

Vajadzīgs Python 3.12 un bibliotēkas `pandas` un `scikit-learn`. Pirmajā palaišanas reizē atver PowerShell repozitorija mapē, izveido virtuālo vidi `.venv` un instalē bibliotēkas.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pandas==3.1.1 scikit-learn==1.9.1
```

Ja PowerShell neatpazīst komandu `python`, izmanto `python3.12` vai pilnu ceļu uz instalēto Python izpildfailu. Ja `.venv` ar bibliotēkām jau ir sagatavota, vari uzreiz palaist abus skriptus.

```powershell
.\.venv\Scripts\python.exe 01_tirisana.py
.\.venv\Scripts\python.exe 02_modelis.py
```

Lai palaistu skriptus ar VS Code pogu **Run**, komandu paletē izvēlies **Python: Select Interpreter** un norādi `.venv\Scripts\python.exe`.

## Dati un modeļa darbība

Projektā izmantots CSDD automobiļu reģistra momentuzņēmums no 2025. gada 24. februāra. Sākotnējā resursa lejupielāde atgrieza HTTP 403, tāpēc mapē `dati/` ir nemainīts oficiālais portāla CSV eksports. Avota saite, licence, lejupielādes datums un faila kontrolsumma ir norādīti [AVOTS.txt](dati/AVOTS.txt). [CSDD datu resurss](https://data.gov.lv/dati/dataset/transportlidzeklu-registracijas/resource/96ca9430-f4df-4d2a-b17b-ba865d8a5b54)

1. [`01_tirisana.py`](01_tirisana.py) atgūst pirmo auto ierakstu no eksporta galvenes, atlasa kategoriju `Vieglais pasažieru` un pārbauda modeļa ievades laukus. Skripts izvada katra tīrīšanas soļa rindu skaitu un saglabā **134 802** ierakstus failā [`tirs.csv`](tirs.csv).
2. [`02_modelis.py`](02_modelis.py) izmanto aptuveni 80% rindu treniņam un 20% testam, saglabājot degvielas klašu proporcijas. Pēc treniņa skripts salīdzina lēmumu koku ar bāzes līniju, kas katrai testa rindai prognozē treniņā biežāko klasi. Tas arī izvada divas svarīgākās ievades kolonnas un vienu kļūdainu prognozi.

## Rezultāti

| Prognozētājs | Precizitāte testa datos |
| --- | ---: |
| Lēmumu koks | **88,16%** |
| Bāzes līnija (vienmēr dīzeļdegviela) | 57,24% |

Lēmumu koks pārspēja bāzes līniju par **30,92 procentpunktiem**. Svarīgākās ievades kolonnas bija **pašmasa** un **izlaiduma gads**. Modelis var kļūdīties, ja vienam auto modelim ir vairāki dzinēju varianti ar līdzīgām specifikācijām. Konkrēta auto uzpildei degvielas veids jāpārbauda tā dokumentācijā.

Detalizēti tīrīšanas skaitļi, rezultāti katrai degvielas klasei un kļūdainais Audi 90 piemērs ir failā [`rezultati.md`](rezultati.md).
