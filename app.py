import streamlit as st
import random
from stable_roommates import generate_preferences, stable_roommates, is_stable

st.set_page_config(page_title="Affectation de colocataires", layout="wide")
st.title("🧑‍🤝‍🧑 Problème des colocataires - Stable Roommates")
st.markdown("Implémentation de l'algorithme d'Irving pour l'affectation de 50 étudiants en résidence universitaire.")

# Paramètres
n = 50
if "prefs" not in st.session_state:
    # Génération initiale
    st.session_state.prefs = generate_preferences(n, seed=42)  # graine fixe pour reproductibilité
    st.session_state.result = None

if st.button("🔄 Générer de nouvelles préférences"):
    st.session_state.prefs = generate_preferences(n, seed=random.randint(0, 10000))
    st.session_state.result = None

if st.button("🔍 Trouver un appariement stable"):
    with st.spinner("Calcul en cours..."):
        pairs = stable_roommates(st.session_state.prefs)
        if pairs is None:
            st.error("❌ Aucune solution stable n'existe pour cette instance.")
            st.session_state.result = None
        else:
            # Vérification
            stable = is_stable(pairs, st.session_state.prefs)
            st.session_state.result = (pairs, stable)

# Affichage des résultats
if st.session_state.result is not None:
    pairs, stable = st.session_state.result
    if stable:
        st.success("✅ Appariement stable trouvé !")
    else:
        st.warning("⚠️ L'appariement retourné n'est pas stable (erreur d'algorithme).")

    # Afficher les paires
    st.subheader("Liste des colocataires")
    # Trier par ordre alphabétique (numéros)
    sorted_pairs = sorted(pairs, key=lambda x: x[0])
    cols = st.columns(4)
    for idx, (a, b) in enumerate(sorted_pairs):
        with cols[idx % 4]:
            st.write(f"Étudiant {a} ↔ Étudiant {b}")

    # Option: exporter en CSV
    csv = "Étudiant A,Étudiant B\n" + "\n".join(f"{a},{b}" for a,b in sorted_pairs)
    st.download_button("📥 Télécharger les paires (CSV)", csv, "paires.csv", "text/csv")

# Affichage des préférences (optionnel, limité)
if st.checkbox("Afficher les préférences des 10 premiers étudiants"):
    for i in range(min(10, n)):
        prefs_str = ", ".join(map(str, st.session_state.prefs[i][:10])) + "..."
        st.write(f"**Étudiant {i}** : {prefs_str}")

st.markdown("---")
st.caption("L'algorithme utilisé est celui d'Irving (1985). Pour 50 étudiants, le calcul est instantané.")