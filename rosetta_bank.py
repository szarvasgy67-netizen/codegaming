# rosetta_bank.py - A Programozás 90%-a (12 Küldetés 4 Nyelven) (1/2 rész)

ROSETTA_MISSIONS = {
    "1. 🎯 SZŰRÉS (Csak a VIP tételek kellenek)": {
        "sztori": "A főnök csak a 100.000 Ft feletti tranzakciókat akarja látni.",
        "parancsok": {
            "🐍 Python (Pandas)": ("df[df['osszeg'] > 100000]", "Alany (`df`) + szögletes zárójeles feltétel-maszk."),
            "🗄️ SQL": ("SELECT * FROM tranzakciok WHERE osszeg > 100000", "Állítmány (`SELECT`) -> Tárgy (`*`) -> Honnan (`FROM`) -> Feltétel (`WHERE`)."),
            "☕ Java (Stream)": ("tranzakciok.stream().filter(t -> t.getOsszeg() > 100000)", "Alany (`tranzakciok`) -> Állítmány (`.filter`) -> Mellékmondat (`t -> ...`)."),
            "📊 Power BI (DAX)": ("VIP = CALCULATE(SUM(Tabla[osszeg]), Tabla[osszeg] > 100000)", "Új alany (`VIP =`) -> Állítmány (`CALCULATE`) -> Tárgy & Feltétel.")
        },
        "kirako_nyelv": "🗄️ SQL",
        "kirako_feladat": "Rakd helyes SQL szórendbe: *„Válaszd ki az összes oszlopot a tranzakciók táblából, ahol az összeg > 100000!”*",
        "kirako_elemek": ["SELECT * (Állítmány + Tárgy)", "FROM tranzakciok (Helyhatározó)", "WHERE osszeg > 100000 (Feltétel)"]
    },
    "2. 🎯 TÖBBSZÖRÖS SZŰRÉS (ÉS / VAGY feltételek)": {
        "sztori": "Csak azok a tételek kellenek, amelyek 'Sikeres' státuszúak ÉS 'Elektronika' kategóriájúak.",
        "parancsok": {
            "🐍 Python (Pandas)": ("df[(df['statusz'] == 'Sikeres') & (df['kat'] == 'Elektronika')]", "Zárójelek + `&` (ÉS) vagy `|` (VAGY) operátor."),
            "🗄️ SQL": ("SELECT * FROM t WHERE statusz = 'Sikeres' AND kat = 'Elektronika'", "A `WHERE` után `AND` vagy `OR` köti össze a feltételeket."),
            "☕ Java (Stream)": (".filter(t -> t.isSikeres() && t.getKat().equals(\"Elektronika\"))", "Java-ban a `&&` az ÉS, a `||` pedig a VAGY."),
            "📊 Power BI (DAX)": ("Szurt = CALCULATE(SUM(T[osszeg]), T[statusz]=\"Sikeres\", T[kat]=\"Elektronika\")", "A `CALCULATE` vesszővel elválasztva fogadja az ÉS feltételeket.")
        },
        "kirako_nyelv": "🗄️ SQL",
        "kirako_feladat": "Rakd össze a kétfeltételes SQL szűrést!",
        "kirako_elemek": ["SELECT * FROM t (Alap lekérdezés)", "WHERE statusz = 'Sikeres' (1. Feltétel)", "AND kat = 'Elektronika' (2. Feltétel)"]
    },
    "3. 🧮 ÖSSZESÍTÉS (Mennyi a bevétel kategóriánként?)": {
        "sztori": "Csoportosítsd az adatokat kategóriánként, és add össze a bevételt!",
        "parancsok": {
            "🐍 Python (Pandas)": ("df.groupby('kategoria')['osszeg'].sum()", "Alany (`df`) -> 1. Állítmány (`.groupby`) -> Tárgy -> 2. Állítmány (`.sum()`)."),
            "🗄️ SQL": ("SELECT kategoria, SUM(osszeg) FROM t GROUP BY kategoria", "Állítmány (`SELECT`) -> Tárgyak -> Honnan (`FROM`) -> Csoportosítás (`GROUP BY`)."),
            "☕ Java (Stream)": ("lista.stream().collect(groupingBy(T::getKat))", "Alany (`lista`) -> Állítmány (`.collect`) -> Csoportosító szabály."),
            "📊 Power BI (DAX)": ("Ossz = SUMMARIZE(Tabla, Tabla[kat], \"Bev\", SUM(Tabla[osszeg]))", "Új alany (`Ossz =`) -> Állítmány (`SUMMARIZE`) -> Tábla és oszlopok.")
        },
        "kirako_nyelv": "🐍 Python (Pandas)",
        "kirako_feladat": "Rakd helyes Python szórendbe: *„A táblázatot csoportosítsd kategória szerint, majd az összeget add össze!”*",
        "kirako_elemek": ["df (Alany)", ".groupby('kategoria') (1. Állítmány)", "['osszeg'] (Tárgy)", ".sum() (2. Állítmány)"]
    },
    "4. 🔎 ÖSSZESÍTÉS UTÁNI SZŰRÉS (Csak a 500e Ft feletti kategóriák)": {
        "sztori": "Már kiszámoltad a kategóriák bevételét, de csak a félmillió feletti kategóriákat tartod meg.",
        "parancsok": {
            "🐍 Python (Pandas)": ("df.groupby('kat')['osszeg'].sum().loc[lambda x: x > 500000]", "Előbb összesítünk, utána `.loc[lambda ...]` szűri az eredményt."),
            "🗄️ SQL": ("SELECT kat, SUM(osszeg) FROM t GROUP BY kat HAVING SUM(osszeg) > 500000", "A `GROUP BY` utáni összesített szűrésre a `HAVING` való!"),
            "☕ Java (Stream)": (".entrySet().stream().filter(e -> e.getValue() > 500000)", "A csoportosított Map-et újra streameljük és `.filter`-rel vágjuk."),
            "📊 Power BI (DAX)": ("NagyKat = FILTER(VALUES(T[kat]), [OsszBevetel] > 500000)", "A `FILTER` végigmegy a kategóriákon, és megtartja az 500e felettieket.")
        },
        "kirako_nyelv": "🗄️ SQL",
        "kirako_feladat": "Rakd össze a csoportosított SQL utószűrést!",
        "kirako_elemek": ["SELECT kat, SUM(osszeg) FROM t (Alap + Összeg)", "GROUP BY kat (Csoportosítás)", "HAVING SUM(osszeg) > 500000 (Utószűrő)"]
    },
    "5. ➕ ÚJ OSZLOP / SZÁMÍTÁS (Bruttó ár = Nettó * 1.27)": {
        "sztori": "Számold ki minden sorra az ÁFÁ-s árat egy új oszlopba!",
        "parancsok": {
            "🐍 Python (Pandas)": ("df['brutto'] = df['netto'] * 1.27", "Cél-doboz (`df['brutto']`) = Forrás-alany (`df['netto']`) * Állítmány."),
            "🗄️ SQL": ("SELECT netto * 1.27 AS brutto FROM termekek", "Állítmány (`SELECT`) -> Képlet -> Új név (`AS brutto`) -> Honnan (`FROM`)."),
            "☕ Java (Stream)": ("arak.stream().map(ar -> ar * 1.27)", "Alany (`arak`) -> Állítmány (`.map`) -> Átalakítás (`bemenet -> kimenet`)."),
            "📊 Power BI (DAX)": ("Brutto = Tabla[netto] * 1.27", "Új alany (`Brutto =`) -> Tábla[Oszlop] * Művelet.")
        },
        "kirako_nyelv": "☕ Java (Stream)",
        "kirako_feladat": "Rakd helyes Java Stream szórendbe: *„Az árak listáját tedd futószalagra, és minden árat szorozz meg 1.27-tel!”*",
        "kirako_elemek": ["arak (Alany)", ".stream() (1. Állítmány)", ".map(ar -> ar * 1.27) (2. Állítmány + Átalakítás)"]
    },
    "6. 🔗 ÖSSZEKAPCSOLÁS (Tranzakció + Ügyfél neve)": {
        "sztori": "A tranzakciók táblában csak az `ugyfel_id` van meg. Hozd át mellé az ügyfél nevét!",
        "parancsok": {
            "🐍 Python (Pandas)": ("pd.merge(tranz, ugyfel, on='ugyfel_id', how='left')", "Alany (`pd`) -> Állítmány (`.merge`) -> Tárgyak -> Hogyan (`on=..., how=...`)."),
            "🗄️ SQL": ("SELECT * FROM tranz t LEFT JOIN ugyfel u ON t.ugyfel_id = u.id", "Állítmány (`SELECT`) -> Fő tábla (`FROM`) -> Kapcsolás (`LEFT JOIN`) -> Kapocs (`ON`)."),
            "☕ Java": ("tranzakcio.getUgyfel().getNev()", "Alany (`tranzakcio`) -> 1. Lépés (`.getUgyfel()`) -> 2. Lépés (`.getNev()`)."),
            "📊 Power BI (DAX)": ("UgyfelNev = RELATED(Ugyfel[nev])", "Új alany (`UgyfelNev =`) -> Állítmány (`RELATED`) -> Tábla[Oszlop].")
        },
        "kirako_nyelv": "📊 Power BI (DAX)",
        "kirako_feladat": "Rakd helyes DAX szórendbe: *„Az új oszlop neve legyen UgyfelNev, ami áthozza az Ügyfél táblából a nevet!”*",
        "kirako_elemek": ["UgyfelNev = (Új definiált alany)", "RELATED( (Állítmány)", "Ugyfel[nev]) (Tárgy: Tábla[Oszlop])"]
    },

# rosetta_bank.py - 2/2 rész (7–12. küldetés + lezárás)

    "7. 🏆 RENDEZÉS & TOP LISTA (Ki a Top 3 vásárló?)": {
        "sztori": "Rendezd csökkenő sorrendbe a költéseket, és csak az első 3-at mutasd!",
        "parancsok": {
            "🐍 Python (Pandas)": ("df.sort_values('osszeg', ascending=False).head(3)", "Alany (`df`) -> 1. Állítmány (`.sort_values`) -> 2. Állítmány (`.head(3)`)."),
            "🗄️ SQL": ("SELECT * FROM t ORDER BY osszeg DESC LIMIT 3", "Állítmány (`SELECT`) -> Honnan (`FROM`) -> Rendezés (`ORDER BY ... DESC`) -> Korlát (`LIMIT 3`)."),
            "☕ Java (Stream)": ("lista.stream().sorted().limit(3)", "Alany (`lista`) -> Futószalag -> Rendezés (`.sorted`) -> Vágás (`.limit(3)`)."),
            "📊 Power BI (DAX)": ("Top3 = TOPN(3, Tabla, Tabla[osszeg], DESC)", "Új alany (`Top3 =`) -> Állítmány (`TOPN`) -> Hányat, Honnan, Mi szerint, Irány.")
        },
        "kirako_nyelv": "🗄️ SQL",
        "kirako_feladat": "Rakd helyes SQL szórendbe: *„Válaszd ki a tételeket a táblából, rendezd összeg szerint csökkenőbe, és csak 3-at mutass!”*",
        "kirako_elemek": ["SELECT * FROM tranzakciok (Állítmány + Tárgy + Honnan)", "ORDER BY osszeg DESC (Rendezés)", "LIMIT 3 (Mennyiségi korlát)"]
    },
    "8. 🛡️ ÜRES ÉRTÉK MENTÉSE (NULL / NaN bombák hatástalanítása)": {
        "sztori": "Ha egy mező üres (`NULL` / `None`), ne omoljon össze a matek, hanem legyen `0`!",
        "parancsok": {
            "🐍 Python (Pandas)": ("df['osszeg'] = df['osszeg'].fillna(0)", "Alany (`df['osszeg']`) -> Állítmány (`.fillna`) -> Tárgy (`0`)."),
            "🗄️ SQL": ("SELECT COALESCE(osszeg, 0) FROM tranzakciok", "Állítmány (`SELECT`) -> B-terv függvény (`COALESCE`) -> Honnan (`FROM`)."),
            "☕ Java": ("Optional.ofNullable(osszeg).orElse(0.0)", "Csomagoló (`Optional`) -> Ha üres, akkor (`.orElse(0.0)`)."),
            "📊 Power BI (DAX)": ("Osszeg = COALESCE(SUM(Tabla[osszeg]), 0)", "Új alany (`Osszeg =`) -> Állítmány (`COALESCE`) -> Érték és tartalék.")
        },
        "kirako_nyelv": "🐍 Python (Pandas)",
        "kirako_feladat": "Rakd össze a Python hiányzó-érték pótlást!",
        "kirako_elemek": ["df['osszeg'] = (Cél-doboz)", "df['osszeg'] (Forrás-alany)", ".fillna(0) (Állítmány + Tárgy)"]
    },
    "9. 🔀 DÖNTÉS / ELÁGAZÁS (VIP vagy Normál?)": {
        "sztori": "Ha az összeg > 200.000 Ft, legyen 'VIP', különben 'Normál'!",
        "parancsok": {
            "🐍 Python (NumPy)": ("np.where(df['osszeg'] > 200000, 'VIP', 'Normál')", "Állítmány (`np.where`) -> Feltétel -> Igaz ág -> Hamis ág."),
            "🗄️ SQL": ("SELECT CASE WHEN osszeg > 200000 THEN 'VIP' ELSE 'Normál' END FROM t", "Elágazás nyitás (`CASE WHEN`) -> `THEN` -> `ELSE` -> Zárás (`END`)."),
            "☕ Java": ("String szint = (osszeg > 200000) ? \"VIP\" : \"Normál\";", "Típus + Alany = (Feltétel) ? Igaz : Hamis;"),
            "📊 Power BI (DAX)": ("Szint = IF(Tabla[osszeg] > 200000, \"VIP\", \"Normál\")", "Új alany = `IF`(Feltétel, Igaz, Hamis).")
        },
        "kirako_nyelv": "🗄️ SQL",
        "kirako_feladat": "Rakd helyes sorrendbe az SQL feltételes elágazást!",
        "kirako_elemek": ["CASE WHEN osszeg > 200000 (Feltétel vizsgálat)", "THEN 'VIP' (Ha igaz)", "ELSE 'Normál' END (Ha hamis + lezárás)"]
    },
    "10. 🧹 DUPLIKÁCIÓ-IRTÁS (Egyedi értékek kinyerése)": {
        "sztori": "Szűrd ki a többször szereplő ügyfeleket vagy kategóriákat!",
        "parancsok": {
            "🐍 Python (Pandas)": ("df.drop_duplicates(subset=['ugyfel_id'])", "Alany (`df`) -> Állítmány (`.drop_duplicates`) -> Mi alapján (`subset`)."),
            "🗄️ SQL": ("SELECT DISTINCT kategoria FROM tranzakciok", "Állítmány (`SELECT`) -> Jelző (`DISTINCT`) -> Tárgy -> Honnan."),
            "☕ Java (Stream)": ("lista.stream().distinct().toList()", "Alany -> Futószalag -> Szűrő (`.distinct`) -> Gyűjtő (`.toList`)."),
            "📊 Power BI (DAX)": ("EgyediUgyfel = DISTINCTCOUNT(Tabla[ugyfel_id])", "Új alany = Egyedi darabszám (`DISTINCTCOUNT`).")
        },
        "kirako_nyelv": "🗄️ SQL",
        "kirako_feladat": "Kérdezd le az egyedi kategóriákat ismétlődés nélkül!",
        "kirako_elemek": ["SELECT DISTINCT (Állítmány + Egyediség jelző)", "kategoria (Tárgy)", "FROM tranzakciok (Helyhatározó)"]
    },
    "11. ✂️ SZÖVEG-DARABOLÁS & TISZTÍTÁS (Kisbetű, szóköz vágás)": {
        "sztori": "Az ügyfél e-mail címében felesleges szóközök és nagybetűk vannak. Tisztítsd meg!",
        "parancsok": {
            "🐍 Python (Pandas)": ("df['email'].str.strip().str.lower()", "Alany -> Szöveg-mód (`.str`) -> Vágás (`.strip`) -> Kisbetű (`.lower`)."),
            "🗄️ SQL": ("SELECT LOWER(TRIM(email)) FROM ugyfelek", "Beágyazott függvények: belülről kifelé (`TRIM` -> `LOWER`)."),
            "☕ Java": ("email.trim().toLowerCase()", "Alany (`email`) -> 1. Állítmány (`.trim`) -> 2. Állítmány (`.toLowerCase`)."),
            "📊 Power BI (DAX)": ("TisztaEmail = LOWER(TRIM(Ugyfel[email]))", "Ugyanaz a két függvény, mint az SQL-ben!")
        },
        "kirako_nyelv": "☕ Java",
        "kirako_feladat": "Tisztítsd meg a Java `email` szöveget (előbb szóközvágás, utána kisbetűsítés)!",
        "kirako_elemek": ["email (Alany)", ".trim() (1. Állítmány: szóközök le)", ".toLowerCase() (2. Állítmány: kisbetűsítés)"]
    },
    "12. 📅 DÁTUM-BONTÁS (Melyik évben és hónapban történt?)": {
        "sztori": "Szedd ki a tranzakció dátumából az évet, hogy éves riportot készíts!",
        "parancsok": {
            "🐍 Python (Pandas)": ("df['ev'] = pd.to_datetime(df['datum']).dt.year", "Dátummá alakítás (`to_datetime`) -> `.dt.year` tulajdonság."),
            "🗄️ SQL": ("SELECT EXTRACT(YEAR FROM datum) AS ev FROM tranzakciok", "Kivonás (`EXTRACT`) -> Mit (`YEAR`) -> Miből (`FROM datum`)."),
            "☕ Java": ("tranzakcio.getDatum().getYear()", "Alany -> Dátum lekérése -> Év lekérése (`.getYear()`)."),
            "📊 Power BI (DAX)": ("Ev = YEAR(Tranzakciok[datum])", "Új alany = `YEAR`(Tábla[DátumOszlop]).")
        },
        "kirako_nyelv": "📊 Power BI (DAX)",
        "kirako_feladat": "Hozd létre az `Ev` oszlopot a tranzakció dátumából DAX-ban!",
        "kirako_elemek": ["Ev = (Új alany)", "YEAR( (Állítmány)", "Tranzakciok[datum]) (Tárgy)"]
    }
}
