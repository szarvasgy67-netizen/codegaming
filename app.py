import random
import pandas as pd
import streamlit as st

from tasks import (
    ARCHITECTURE_GUIDE,
    CEO_CRISES,
    LEGO_PILLARS,
    MYSTERY_CASES,
    SABOTAGE_SCENARIOS,
)

# --- 1. MEMÓRIA (SESSION STATE) ---
if "xp" not in st.session_state:
    st.session_state.xp = 0
if "ceo_budget" not in st.session_state:
    st.session_state.ceo_budget = 100000
if "ceo_reputation" not in st.session_state:
    st.session_state.ceo_reputation = 100
if "mystery_idx" not in st.session_state:
    st.session_state.mystery_idx = 0
if "crisis_idx" not in st.session_state:
    st.session_state.crisis_idx = 0


def add_xp(points: int) -> None:
    st.session_state.xp += points


# --- 2. GÉPEZETEK (ADATBETÖLTÉS) ---
@st.cache_data
def get_base_data():
    tranzakciok = pd.DataFrame({
        "tranzakcio_id": list(range(101, 107)),
        "ugyfel_id": list((1, 2, 1, 3, 4, 2)),
        "kategoria": ["Elektronika", "Könyv", "Elektronika", "Utalás", "Divat", "Utalás"],
        "osszeg_huf": [150000, 8500, 320000, 500000, 25000, None],
        "statusz": ["Sikeres", "Sikeres", "Sikeres", "Függőben", "Sikeres", "Hibás"],
    })
    ugyfelek = pd.DataFrame({
        "ugyfel_id": list(range(1, 5)),
        "nev": ["Kovács Anna", "Nagy Péter", "Tóth Gábor", "Kiss Mária"],
        "szint": ["VIP", "Normál", "VIP", "Normál"],
    })
    return tranzakciok, ugyfelek


# --- 3. KIRAKAT (OLDAL ÉS HUD) ---
st.set_page_config(
    page_title="Fintech & Webshop Masterclass",
    page_icon="🏦",
    layout="wide",
)

df_tranzakciok, df_ugyfelek = get_base_data()

st.title("🏦 Fintech & Webshop: A Programozás 90%-a")
st.caption("Moduláris motor (`app.py`) + Adatbank (`tasks.py`) • Java • SQL • Python • Power BI")

c1, c2, c3, c4 = st.columns(4)
c1.metric("⭐ XP", f"{st.session_state.xp}")
c2.metric("💰 CEO Tőke", f"${st.session_state.ceo_budget:,}")
c3.metric("🛡️ Hírnév", f"{st.session_state.ceo_reputation}%")
xray_mode = c4.toggle("🩻 Röntgen-mód", value=True)

st.divider()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🧱 1. City Lego (6 Alapelv)",
    "🔍 2. Nyomozás",
    "💥 3. Káosz-mérnök",
    "💼 4. CEO Szimulátor",
    "🏗️ 5. Kód-Röntgen (30 mp)",
])

# --- 1. FÜL: CITY LEGO ---
with tab1:
    st.header("🧱 City Lego: A programozás 6 építőköve")
    pillar_name = st.selectbox("Válassz építőkövet:", list(LEGO_PILLARS.keys()))
    pillar = LEGO_PILLARS[pillar_name]

    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("☕ Java")
        st.code(pillar["java"], language="java")
        st.subheader("🗄️ SQL")
        st.code(pillar["sql"], language="sql")
    with col_b:
        st.subheader("🐍 Python")
        st.code(pillar["python"], language="python")
        st.subheader("📊 Power BI (DAX)")
        st.code(pillar["dax"], language="dax")

    if xray_mode:
        st.info(f"🩻 **Miért így működik?** {pillar['xray']}")

    if st.button("✅ Rögzítettem (+15 XP)"):
        add_xp(15)
        st.toast("+15 XP jóváírva!")

# --- 2. FÜL: NYOMOZÁS ---
with tab2:
    st.header("🔍 Nyomozás a cégben")
    top_l, top_r = st.columns([3, 1])
    with top_r:
        if st.button("🎲 Véletlen ügy"):
            st.session_state.mystery_idx = random.randrange(len(MYSTERY_CASES))
            st.rerun()

    case = MYSTERY_CASES[st.session_state.mystery_idx]
    st.subheader(case["cim"])
    st.write(case["leiras"])

    chosen_m = st.radio("Válaszd ki a megoldást:", case["opciok"], key=f"m_{st.session_state.mystery_idx}")
    if st.button("🔎 Nyom ellenőrzése"):
        if chosen_m.startswith(case["helyes"]):
            st.success(f"🎯 **Találat! (+25 XP)** {case['magyarazat']}")
            add_xp(25)
        else:
            st.error("❌ Nem ez a hiba oka. Próbálj egy másik opciót!")

# --- 3. FÜL: KÁOSZ-MÉRNÖK ---
with tab3:
    st.header("💥 Káosz-mérnök")
    scenario_names = [s["nev"] for s in SABOTAGE_SCENARIOS]
    picked_name = st.selectbox("Válassz forgatókönyvet:", scenario_names)
    sc = next(s for s in SABOTAGE_SCENARIOS if s["nev"] == picked_name)

    if sc["szint"] == "ok":
        st.success(f"✅ {sc['hiba']}")
        st.dataframe(df_tranzakciok, use_container_width=True)
    elif sc["szint"] == "warning":
        st.warning(f"⚠️ {sc['hiba']}")
        st.write(sc["leiras"])
    else:
        st.error(f"💥 {sc['hiba']}")
        st.write(sc["leiras"])

    st.code(sc["kod"], language=sc["nyelv"])

# --- 4. FÜL: CEO SZIMULÁTOR ---
with tab4:
    st.header("💼 CEO Szimulátor")
    if st.button("🎲 Véletlen krízis"):
        st.session_state.crisis_idx = random.randrange(len(CEO_CRISES))
        st.rerun()

    crisis = CEO_CRISES[st.session_state.crisis_idx]
    st.subheader(crisis["cim"])
    st.write(crisis["leiras"])

    chosen_c = st.radio("Döntésed:", crisis["opciok"], key=f"c_{st.session_state.crisis_idx}")
    if st.button("🚀 Döntés élesítése"):
        if chosen_c.startswith(crisis["helyes"]):
            st.balloons()
            st.success(f"🏆 **Helyes döntés! (+50 XP)** {crisis['siker_uzenet']}")
            add_xp(50)
        else:
            st.session_state.ceo_budget -= crisis["koltseg"]
            st.session_state.ceo_reputation = max(0, st.session_state.ceo_reputation - crisis["hirnev_buko"])
            st.error(
                f"💸 **(-${crisis['koltseg']:,} | -{crisis['hirnev_buko']}% Hírnév)** {crisis['hiba_uzenet']}"
            )
            st.rerun()

# --- 5. FÜL: KÓD-RÖNTGEN (30 MP) ---
with tab5:
    st.header("🏗️ Interaktív Kód-Röntgen: Mi micsoda a komplex kódban?")
    st.write("Válassz egy éles, több rétegű kódot, kattints végig a röntgen-zónákon, majd oldd meg a mini-kihívást!")

    guide_key = st.selectbox("Válassz technológiát:", list(ARCHITECTURE_GUIDE.keys()))
    guide = ARCHITECTURE_GUIDE[guide_key]

    st.info(f"💡 **Alapelv:** {guide['leiras']}")

    lang = "python"
    if "Java" in guide_key:
        lang = "java"
    elif "SQL" in guide_key:
        lang = "sql"
    elif "Power BI" in guide_key:
        lang = "dax"

    col_code, col_xray = st.columns([3, 2])

    with col_code:
        st.subheader("📄 Éles kódrészlet")
        st.code(guide["pelda"], language=lang, line_numbers=True)

    with col_xray:
        st.subheader("🩻 Réteg-szkenner (Mi micsoda?)")
        zona = st.radio(
            "Válassz egy építőelemet a kód boncolásához:",
            list(guide["terkep"].keys()),
            key=f"xray_zone_{guide_key}"
        )
        st.success(guide["terkep"][zona])

    st.divider()
    st.subheader("🎯 Röntgen-teszt (+30 XP)")
    st.write(f"**Kérdés:** {guide['kviz_kerdes']}")
    valasz = st.radio("Válaszd ki a helyes választ:", guide["kviz_opciok"], key=f"xray_q_{guide_key}")

    if st.button("🧪 Diagnózis ellenőrzése", key=f"xray_btn_{guide_key}"):
        if valasz.startswith(guide["kviz_helyes"]):
            st.success(f"✅ **Telitalálat! (+30 XP)** {guide['kviz_magyarazat']}")
            add_xp(30)
        else:
            st.error("❌ Nem egészen. Nézd meg újra a jobb oldali réteg-szkennert!")

