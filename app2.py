import streamlit as st
import time
import smtplib
from email.mime.text import MIMEText

# ===========================
# Fonction pour envoyer email
# ===========================
def envoyer_email(subject, message):
    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = "lalle.florentin.sambiani@gmail.com"  # ton email
    msg['To'] = "lalle.florentin.sambiani@gmail.com"    # où recevoir les réponses

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login("lalle.florentin.sambiani@gmail.com", "nszd apha sdga nkyz")  # mot de passe d'application
        server.send_message(msg)

# ===========================
# Configuration Streamlit
# ===========================
st.set_page_config(page_title="Invitation spéciale 🎼", page_icon="🎼", layout="centered")

st.markdown("""
<style>
.stApp { background-color: #1a1a1a; color: white; font-family: 'Georgia', serif; display:flex; justify-content:center; align-items:center; min-height:100vh; flex-direction:column; }
div.stButton > button { font-size: 24px; padding: 20px 60px; border-radius: 12px; background-color: #b5651d; color:white; width:250px; margin: 10px;}
.stSelectbox > div { width: 300px; margin: 0 auto; }
.stColumns > div { display:flex; justify-content:center; }
input { font-size:20px; }
</style>
""", unsafe_allow_html=True)

# ===========================
# Session initialization
# ===========================
if "step" not in st.session_state:
    st.session_state.step = 0
if "reponses" not in st.session_state:
    st.session_state.reponses = {}

total_steps = 8
st.progress(int((st.session_state.step / total_steps) * 100))

# ===========================
# STEP 0 — Infos
# ===========================
if st.session_state.step == 0:
    st.markdown("<h2 style='font-size:40px; color: gold;'>Afin de bien vous identifier</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:24px; color: white;'>Saisissez votre nom, prénom, prénom de votre mec et votre 06 😏</p>", unsafe_allow_html=True)
    nom = st.text_input("Votre nom")
    prenom = st.text_input("Votre prénom")
    prenom_mec = st.text_input("Prénom de votre mec")
    numero = st.text_input("Votre 06")

    if st.button("Valider mes infos"):
        if nom and prenom and prenom_mec and numero:
            st.session_state.reponses['Nom'] = nom
            st.session_state.reponses['Prénom'] = prenom
            st.session_state.reponses['Prénom du mec'] = prenom_mec
            st.session_state.reponses['06'] = numero
            st.session_state.step = 1
            st.rerun()
        else:
            st.warning("Merci de remplir tous les champs !")

# ===========================
# STEP 1 — Accueil
# ===========================
elif st.session_state.step == 1:
    st.markdown("<h1 style='font-size:50px; color: gold;'>Invitation spéciale</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:24px; color: white;'>Invitation pour 1 personne…</p>", unsafe_allow_html=True)
    if st.button("Commencer"):
        st.session_state.step = 2
        st.rerun()

# ===========================
# STEP 2 — Oui / Non
# ===========================
elif st.session_state.step == 2:
    st.markdown("<h2 style='font-size:40px; color: gold;'>Accepterais-tu une sortie avec moi ? Moi, Florentin</h2>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Oui"):
            st.session_state.reponses['Sortie'] = "Oui"
            st.success("Excellente décision !")
            st.balloons()
            st.session_state.step = 3
            st.rerun()
    with col2:
        if st.button("Non"):
            st.session_state.reponses['Sortie'] = "Non"
            st.warning("Mdr, tu n'a pas le choix Anaïs Marie Essermeant 🤨")

# ===========================
# STEP 3 — Choix de la date
# ===========================
elif st.session_state.step == 3:
    st.markdown("<h2 style='font-size:40px; color: gold;'>Choisis une date 📅</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:24px; color: white;'>Je te conseille le 27 😌</p>", unsafe_allow_html=True)
    st.image("https://media.giphy.com/media/l0MYt5jPR6QX5pnqM/giphy.gif", width=300)

    date = st.selectbox("", ["Vendredi 27 février", "Samedi 28 février"])
    if st.button("Valider la date"):
        st.session_state.reponses['Date choisie'] = date
        st.session_state.step = 4
        st.rerun()

# ===========================
# STEP 4 — Teasing activité
# ===========================
elif st.session_state.step == 4:
    st.markdown("<h2 style='font-size:40px; color: gold;'>Choix de l'activité 🎶</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:24px; color: white;'>Désolé! Aucun choix ne s'offre à vous. L'activité est imposée et secrète </p>", unsafe_allow_html=True)
    st.image("https://media.giphy.com/media/3oEjI6SIIHBdRxXI40/giphy.gif", width=300)
    if st.button("Continuer"):
        st.session_state.step = 5
        st.rerun()

# ===========================
# STEP 5 — Curiosité
# ===========================
elif st.session_state.step == 5:
    st.markdown("<h2 style='font-size:40px; color: gold;'>Découvrir quand même l'activité</h2>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.write("Clique si tu es trop curieuse 😏")
        if st.button("#déconseillé"):
            st.session_state.reponses['Curiosité'] = "Clique déconseillé"
            st.warning("Qu'est-ce que tu n'a pas compris dans DÉCONSEILLÉ ?")
            if st.button("Désolé 🥹"):
                st.info("Tout est pardonné 😌")
    with col2:
        if st.button("Non merci, j'attends de découvrir le jour J 😌"):
            st.session_state.reponses['Curiosité'] = "Attente jour J"
            st.success("👏🏾")
            st.session_state.step = 6
            st.rerun()


# ===========================
# STEP 6 — Jeu Indice Aznavour
# ===========================
elif st.session_state.step == 6:

    st.markdown("<h2 style='font-size:40px; color: gold;'>Tu as quand même droit à un indice petit coeur 😌</h2>", unsafe_allow_html=True)

    st.markdown("""
    <p style='font-size:24px;'>
    Je suis un chanteur français emblématique.<br><br>
    Je chante l'amour, le temps, et la nostalgie.<br><br>
    On me connaît notamment pour une chanson parlant de <i> nostalgie</i>.
    </p>
    """, unsafe_allow_html=True)

    if "tentatives" not in st.session_state:
        st.session_state.tentatives = 0

    reponse = st.text_input("Quel est mon nom ?")

    if st.button("Valider"):

        if reponse.lower() == "aznavour":

            st.success("Bien joué petit coeur 😌")

            st.balloons()

            st.session_state.reponses['Jeu Aznavour'] = "Félicitations, si tu as vraiment trouvé je vais pleurer"

            time.sleep(1.5)

            st.session_state.step = 7
            st.rerun()

        else:

            st.session_state.tentatives += 1

            if st.session_state.tentatives == 1:

                st.warning("Raté… mais tu as encore une chance.")

            else:

                st.error("Bon… pas grave, Je décide quand même de t'accorder l'accès")

                st.session_state.reponses['Jeu Aznavour'] = "Échoué"

                time.sleep(2)

                st.info("Je décide quand même de t'accorder l'accès.")

                time.sleep(2)

                st.session_state.step = 7
                st.rerun()

# ===========================
# STEP 7 — Résultat final
# ===========================
elif st.session_state.step == 7:
    st.markdown("<h1 style='font-size:50px; color: gold;'>Parfait 😍</h1>", unsafe_allow_html=True)
    st.success(f"VOTRE RENDEZ-VOUS POUR LE {st.session_state.reponses.get('Date choisie','?')} EST CONFIRMÉ ; TENUE CORRECTE EXIGÉE❤️ ")
    st.balloons()

    text = "J'espère que tu as hâte."
    placeholder = st.empty()
    message = ""
    for char in text:
        message += char
        placeholder.markdown(f"<p style='font-size:24px; color: white;'>{message}</p>", unsafe_allow_html=True)
        time.sleep(0.05)

    if st.button("Continuer"):
        st.session_state.step = 8
        st.rerun()

# ===========================
# STEP 8 — Participation / Prank
# ===========================
elif st.session_state.step == 8:
    st.markdown("<h2 style='font-size:40px; color: gold;'>Régler votre participation 💰</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:24px; color: white;'>Cliquez sur Continuer pour régler votre participation…</p>", unsafe_allow_html=True)

    if st.button("Continuer"):
        st.session_state.reponses['Participation'] = "Cliqué Continuer"
        # --- ENVOI EMAIL FINAL ---
        message = "Réponses complètes de l'invitation :\n\n"
        for k, v in st.session_state.reponses.items():
            message += f"{k} : {v}\n"
        envoyer_email("Réponses Invitation Complètes", message)

        st.success("Eh non c'est un prank 😏 Tout est pris en charge ! 🎉")
        st.balloons()
        st.markdown("<p style='font-size:20px; color: white;'>Merci et amuse-toi bien 😎</p>", unsafe_allow_html=True)

        if st.button("Recommencer"):
            st.session_state.step = 0
            st.session_state.reponses = {}
            st.rerun()

