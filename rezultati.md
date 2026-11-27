# Rezultāti

## Datu izcelsme

Izmantoju CSDD automobiļu reģistra momentuzņēmumu par 2025. gada 24. februāri. Latvijas Atvērto datu portāla CSV eksportā ir automobiļu marka, modelis, veids, degviela, krāsa, izlaiduma gads un masas dati. Saite, lejupielādes datums un licence ir norādīti failā `dati/AVOTS.txt`.

## Datu tīrīšana

Portāla eksportā pirmā automobiļa vērtības bija nonākušas kolonnu virsrakstos. Tīrīšanas skripts nolasa šo rindu kā automobiļa ierakstu un piešķir laukiem aprakstošus nosaukumus. Kopā ar atgūto rindu sākumā bija 894 299 ieraksti.

| Solis | Izņemtās rindas |
| --- | ---: |
| CSDD transportlīdzekļa veids atšķiras no izvēlētā `Vieglais pasažieru` | 750 967 |
| Degviela ārpus četrām izvēlētajām klasēm | 8 519 |
| Trūkst markas vai modeļa | 9 |
| Nederīgs vai trūkstošs izlaiduma gads | 0 |
| Nederīga vai trūkstoša pašmasa | 2 |

Markas un modeļa tekstam noņēmu atstarpes no sākuma un beigām, lai atstarpju dēļ neveidotos atsevišķas kategorijas. Failā `tirs.csv` palika 134 802 ieraksti. Atlasīju četras degvielas klases ar pietiekamu pārstāvību testā. Šajā momentuzņēmumā nebija atsevišķas ūdeņraža degvielas etiķetes.

## Modeļa precizitāte

Lēmumu koks pēc markas, modeļa, izlaiduma gada un pašmasas prognozē benzīnu, dīzeļdegvielu, elektrību vai elektrību kopā ar benzīnu. Treniņam izmantoju 107 841 rindu, bet testam 26 961 rindu. Bāzes līnija visām testa rindām prognozēja treniņa datos biežāko klasi, dīzeļdegvielu.

| Prognozētājs | Precizitāte testa datos |
| --- | ---: |
| Lēmumu koks | 88,16% |
| Biežākās klases bāzes līnija | 57,24% |

Starpība ir **30,92 procentpunkti**, kas šajā testā ir ievērojams uzlabojums. Klases ir nevienāda lieluma, tāpēc pārbaudīju pareizās prognozes arī pa klasēm.

| Faktiskā degviela | Pareizās prognozes |
| --- | ---: |
| Benzīns | 9 398 no 11 090 |
| Dīzeļdegviela | 13 944 no 15 432 |
| Elektrība | 377 no 384 |
| Elektrība un benzīns | 49 no 55 |

## Svarīgākās kolonnas

Pārjaucot testa datos vienas kolonnas vērtības, lielākais vidējais precizitātes kritums bija pašmasai (**30,66 procentpunkti**) un izlaiduma gadam (**20,10 procentpunkti**). Tas ir ticami, jo dažādām piedziņām ir atšķirīgas masas un elektriskās piedziņas reģistrā var būt vairāk pārstāvētas jaunāku modeļu vidū. Šie skaitļi raksturo modeļa atkarību no kolonnām konkrētajā testā.

## Viena kļūdaina prognoze

Faila `tirs.csv` 35. datu rindā ir 1990. gada **Audi 90** ar **1338 kg** pašmasu. Reģistrā tam norādīta dīzeļdegviela, bet modelis prognozēja benzīnu. Iespējams, kokam bija grūti atšķirt dzinēju variantus ar dotajām pazīmēm, jo tīrajos datos pat 1990. gada Audi 90 ar vienādu 1280 kg pašmasu ir sastopams abās degvielas klasēs.

## Lietojuma ierobežojums

Šo modeli nedrīkst izmantot, lai izvēlētos degvielu, ko iepildīt konkrētā automobilī. Vienam un tam pašam modelim var būt dažādi dzinēju varianti, un kļūdains minējums var sabojāt automobili. Šādam lēmumam degvielas veids jāpārbauda automobiļa dokumentācijā.

## Pašvērtējums

Izdevās atgūt pirmo ierakstu un izveidot modeli, kas testa datos pārspēja bāzes līniju. Modelim neizdevās pareizi atšķirt daļu vienas markas un modeļa dzinēju variantu. Nākamreiz vienas markas un modeļa automobiļus liktu kopā vienā datu daļā, lai izmērītu precizitāti uz iepriekš neredzētiem modeļiem.
