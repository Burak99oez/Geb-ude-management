import streamlit as st
import pandas as pd
from utils.analyse import (
    lade_excel,
    fehlende_gruppen,
    gruppen_je_gebaeude,
    gruppen_inhalt_und_luecken
)

st.set_page_config(page_title="🧠 Vollständigkeitsprüfung", layout="wide")

# 📁 Excel-Datei laden
excel_pfad = "data/[ai]works_Zuordnung_Fuzzy_Finalv1.xlsx"
df_kunde, df_gruppen = lade_excel(excel_pfad)
gruppenübersicht = gruppen_je_gebaeude(df_kunde)

# 📚 Alle Gruppen mit ihren Komponenten
gruppen_komponenten = df_gruppen.groupby("Neue Gruppe")["AKS-Bezeichnung"].apply(lambda x: sorted(set(x.dropna()))).to_dict()

# 🎛️ Menüleiste
st.sidebar.title("🔎 Navigation")
seite = st.sidebar.radio(
    "Wähle Ansicht:",
    ["🏢 Einzelgebäude prüfen", "📋 Gesamtübersicht", "📚 Gruppeninformationen"]
)

# 👇 Inhalte pro Seite
if seite == "🏢 Einzelgebäude prüfen":
    st.title("🏢 Einzelgebäude prüfen")
    selected = st.selectbox("Wähle Gebäude-ID (WirtEinh)", list(gruppenübersicht.keys()))

    if selected:
        ist = gruppenübersicht[selected]
        soll = set(df_gruppen["Neue Gruppe"].dropna().unique())
        fehlend = soll - ist

        st.write(f"✅ Vorhandene Gruppen: {len(ist)} / {len(soll)}")
        st.progress(len(ist) / len(soll))

        if fehlend:
            st.warning("❌ Fehlende Gruppen:")
            st.write(sorted(list(fehlend)))
        else:
            st.success("🎉 Alle typischen Gruppen vorhanden!")

        st.subheader("📦 Detailübersicht")
        df_details = gruppen_inhalt_und_luecken(df_kunde, df_gruppen, selected)
        st.dataframe(df_details, use_container_width=True)

elif seite == "📋 Gesamtübersicht":
    st.title("📋 Gesamtübersicht aller Gebäude")
    fehlende_map = fehlende_gruppen(df_kunde, df_gruppen)
    fehlende_df = pd.DataFrame([
        {"WirtEinh": k, "Fehlende Gruppen": ", ".join(v), "Anzahl fehlend": len(v)}
        for k, v in fehlende_map.items()
    ])
    st.dataframe(fehlende_df, use_container_width=True)

elif seite == "📚 Gruppeninformationen":
    st.title("📚 Übersicht aller Gruppen und zugehöriger Komponenten")

    for gruppe, komponenten in sorted(gruppen_komponenten.items()):
        with st.expander(f"🔹 {gruppe} ({len(komponenten)} Komponenten)"):
            st.write(", ".join(komponenten))
