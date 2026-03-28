import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
import os

# إعداد التسجيل
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- المحتوى الاحترافي العميق (Professional Deep Content) ---

MAIN_MENU_TEXT = """
🚀 **PROJET ABDELLAH — RAPPORT EXÉCUTIF**

Salut Abdellah 👋
J'ai transformé notre discussion en une **étude de faisabilité complète**.
Ce n'est pas juste une idée, c'est un projet structuré avec un cadre légal clair.

⚠️ **Avertissement important:**
Ce document est une base de travail solide. Cependant, la réglementation en Algérie est complexe. **L'étape finale obligatoire est la validation par un avocat spécialisé en droit commercial.**

👇 **Explore chaque section en détail:**
"""

SECTIONS = {
    "section_1": {
        "title": "1️⃣ Concept & Modèle Économique",
        "text": """
🎯 **L'Essence du Projet**

**Problème identifié:**
Le marché du e-commerce en Algérie souffre d'un fléau: les commandes fictives et les refus de livraison (COD). Cela coûte des milliards aux commerçants chaque année en logistique inutile.

**Notre Solution:**
Création d'une structure de **"Tier de Confiance Technique"** (Intermédiaire technique).

**Comment ça marche (Modèle adapté à l'Algérie):**
1. **Vérification OTP:** Le client confirme son numéro via SMS avant de commander.
2. **Frais d'engagement (Commitment Fee):** Le client paie une somme modique (ex: 200 DA) en ligne pour prouver sa sincérité.
3. **Validation:** Le commerçant reçoit une commande "Certifiée" et sait que le client est sérieux.

**Modèle de revenus:**
- Commission sur chaque transaction sécurisée.
- Abonnement mensuel pour les marchands.
- Services premium (analyse de données, scoring client).

✅ **Avantage concurrentiel:**
On ne se positionne pas comme une banque ou un portefeuille électronique (interdit sans licence), mais comme un **outil technique d'aide à la décision** pour les vendeurs.
"""
    },
    "section_2": {
        "title": "2️⃣ Cadre Juridique Algérien (Détaillé)",
        "text": """
⚖️ **Analyse Légale & Administrative**

**1. Forme Juridique Recommandée:**
✅ **SARL (Société à Responsabilité Limitée)**
- Capital social minimum: 100.000 DA (non bloqué, peut être utilisé).
- Nombre d'associés: 2 à 100.
- Protection du patrimoine personnel.
- Crédibilité auprès des banques et partenaires.

**2. Dénomination de l'Activité (CNRC):**
⚠️ **Point critique — à ne pas négliger:**
Il faut absolument éviter les termes: "Banque", "Finance", "Paiement", "Escrow", "Gestion de fonds".

✅ **Désignations acceptables:**
- *"Prestations de services numériques pour le commerce électronique"*
- *"Intermédiation technique et commerciale"*
- *"Conseil et assistance technique pour la gestion des ventes"*

**3. Organismes Clés:**
- **CNRC (Sidjilcom):** Immatriculation obligatoire.
- **CASNOS/CNAS:** Affiliation sociale (obligatoire).
- **Impôts (BNC/IS):** Régime d'imposition selon le chiffre d'affaires.

**4. La "Startup Label":**
Une fois la SARL créée, on peut postuler pour le label "Startup" via le Ministère de l'Économie de la Connaissance.
📊 **Avantages:** Exonération d'impôts (IRG/IS) pendant 4 ans, exemption des droits de timbre et d'enregistrement.
"""
    },
    "section_3": {
        "title": "3️⃣ Risques, Obstacles & Solutions",
        "text": """
🚧 **Analyse SWOT Réaliste**

**Risques Majeurs:**

1. **Barrière de la Confiance:**
Les commerçants sont sceptiques.
💡 *Solution:* Commencer avec un **MVP gratuit** pour 3-5 vendeurs pilotes. Laisser les résultats parler.

2. **Problème du COD (Cash on Delivery):**
90% des Algériens paient à la livraison.
💡 *Solution:* Intégrer **Baridi Mob** ou cartes CIB pour les frais d'engagement. Pas besoin de gérer le montant total, juste les frais de confirmation.

3. **Régulation Bancaire:**
Bank of Algeria surveille toute activité assimilée à de la "monnaie électronique".
💡 *Solution:* Ne jamais garder l'argent des clients. Les frais d'engagement sont des "frais de service technique", pas des dépôts.

4. **Concurrence (Jumia, Yassir):**
Ils ont les moyens mais ne s'occupent pas des petits vendeurs.
💡 *Solution:* Cibler les **vendeurs Facebook/Instagram** (micro-commerçants) qui souffrent le plus des faux numéros et commandes fantômes.

5. **Technique:**
Gestion des SMS OTP et sécurité des données.
💡 *Solution:* Utiliser des APIs éprouvées (Twilio pour l'international, fournisseurs locaux pour le national) et un hébergement cloud sécurisé.
"""
    },
    "section_4": {
        "title": "4️⃣ Plan d'Action 90 Jours",
        "text": """
🗺️ **Feuille de Route Complète**

**PHASE 1: Préparation (Jours 1-15)**
- [ ] Rencontre avec un **avocat en droit commercial** (Budget: ~20.000-30.000 DA pour consultation initiale).
- [ ] Rédaction des statuts de la SARL.
- [ ] Choix du nom commercial et vérification de disponibilité.

**PHASE 2: Création Légale (Jours 16-45)**
- [ ] Dépôt du dossier au **CNRC** (Sidjilcom).
- [ ] Obtention du Registre de Commerce (RC) et NIF.
- [ ] Publication de l'avis de création dans les annonces légales.
- [ ] Ouverture d'un **compte bancaire commercial**.

**PHASE 3: Développement Technique (Jours 46-70)**
- [ ] Développement du MVP (Bot + Dashboard simple).
- [ ] Intégration API SMS (OTP).
- [ ] Tests de sécurité.

**PHASE 4: Lancement Pilote (Jours 71-90)**
- [ ] Signature avec 3 vendeurs partenaires.
- [ ] Lancement en version Beta gratuite.
- [ ] Collecte des feedbacks et ajustements.

**Budget estimé pour le démarrage:**
💰 ~150.000 DA (Frais de constitution + hébergement + marketing initial).
"""
    },
    "section_5": {
        "title": "5️⃣ Automatisation & Outils (Gratuits)",
        "text": """
🤖 **Stack Technique Recommandée**

Pour minimiser les coûts au début, voici des solutions **gratuites ou quasi-gratuites**:

1. **Communication Client:**
- *Telegram Bot API:* Gratuit et illimité.
- *WhatsApp Business API:* Pour les notifications automatiques.

2. **Vérification (OTP):**
- *Firebase Authentication:* Gratuit jusqu'à 10.000 vérifications/mois.
- *Twilio:* Payant, mais fiable (backup).

3. **Base de Données:**
- *Supabase / PostgreSQL:* Alternative gratuite à Firebase.
- *Google Sheets API:* Pour un démarrage ultra-simple et gratuit.

4. **Hébergement (Hosting):**
- *Replit / Render / Railway:* Offres gratuites suffisantes pour un MVP.
- *Vercel:* Pour la partie Dashboard web.

5. **Paiement:**
- *Baridi Mob / CIB:* Intégration via passerelles existantes (Sati.dp, etc.).
- *Intouch:* Pour les paiements mobiles.

6. **Marketing Automatisé:**
- *Mailchimp:* Emails automatiques (gratuit jusqu'à 500 contacts).
- *Buffer:* Planification des posts réseaux sociaux.

✅ **Total coût mensuel initial:** 0 DA (sauf SMS et temps).
"""
    }
}

FAQS = {
    "faq_1": {
        "q": "Est-ce légal de prendre une commission ?",
        "a": """
✅ **Oui, totalement.**
Tant que vous vous positionnez comme un **intermédiaire commercial** et non comme une institution financière.

La commission est perçue comme une "rémunération de service technique" (vérification, sécurisation), ce qui est parfaitement légal pour une SARL commerciale en Algérie.

⚠️ **Attention:** Ne conservez jamais l'argent du client pour le compte d'un tiers (ce serait du transfert d'argent illégal). L'argent doit transiter instantanément ou être bloqué dans un compte séquestre légal (nécessite un agrément).
"""
    },
    "faq_2": {
        "q": "Comment intégrer le paiement en Algérie ?",
        "a": """
💳 **Les options disponibles:**

1. **Cartes Bancaires (CIB/Edahabia):**
Utiliser des passerelles agréées comme *Sati.dp* ou *Pospal*. Intégration technique via API.

2. **Baridi Mob:**
Solution de l'Algérie Poste. Nécessite un contrat professionnel.

3. **Portefeuilles Électroniques:**
Des acteurs comme *Intouch* ou *Barid Cash* offrent des APIs pour les professionnels.

📝 **Procédure:**
Il faut un compte bancaire professionnel et un Registre de Commerce valide pour souscrire à ces services.
"""
    },
    "faq_3": {
        "q": "Quel est le coût de création de la boîte ?",
        "a": """
💰 **Estimation globale: 50.000 - 150.000 DA**

Détails:
- Frais de dépôt RC (CNRC): ~5.000 - 10.000 DA.
- Frais de notaire (si apport en nature): Variable.
- Publication annonce légale: ~10.000 DA.
- Capital social (SARL): 100.000 DA (mais vous pouvez l'utiliser pour les dépenses de la société juste après la création).
- Comptable / Expert-comptable: ~15.000 - 30.000 DA/mois (externalisé).

💡 **Astuces:**
Le capital social n'est pas une dépense "perdue", c'est de la trésorerie pour votre entreprise.
"""
    },
    "faq_4": {
        "q": "Comment protéger l'idée ?",
        "a": """
🛡️ **Protection en Algérie:**

1. **La Marque:**
Déposer le nom et le logo à l'**INAPI** (Institut National Algérien de la Propriété Industrielle). Coût: ~15.000 - 30.000 DA.

2. **Le Logiciel:**
Le code source est protégé automatiquement par le droit d'auteur dès sa création (pas de démarche spécifique nécessaire en Algérie, mais vous pouvez le "dévelloper" et le dater).

3. **Le Savoir-faire:**
Les contrats de confidentialité (NDA) avec les partenaires et employés sont essentiels.

⚠️ **Réalité:**
Une idée ne se protège pas, c'est l'exécution qui compte. Vitesse et qualité d'exécution sont vos meilleures protections.
"""
    },
    "faq_5": {
        "q": "Quelle est la fiscalité applicable ?",
        "a": """
📊 **Régime Fiscal (SARL):**

1. **Impôt sur les Sociétés (IS):** 19% sur les bénéfices (si bénéfice > 10M DA, sinon taux progressif).
2. **TVA:** 19% sur les services facturés (récupérable sur les achats).
3. **IRG (Salaires):** Retenue à la source sur les salaires des employés.

🎁 **Avantage "Startup Label":**
Si vous obtenez le label, vous bénéficiez d'une **exonération totale de l'IS et de l'IRG pendant 4 ans**. C'est un avantage considérable pour réinvestir les bénéfices au début.
"""
    },
    "faq_6": {
        "q": "Quels sont les documents nécessaires pour créer la SARL ?",
        "a": """
📂 **Liste complète:**

1. **Demande de création** (formulaire CNRC).
2. **Statuts de la société** (légalisés et signés).
3. **Acte de propriété** ou **contrat de location** du siège social ( légalisé).
4. **Casier judiciaire** des associés et gérants.
5. **Copie de la carte d'identité** des associés.
6. **Certificat de résidence** du gérant.
7. **Attestation bancaire** de dépôt du capital social.

⏱️ **Délai estimé:** 2 à 4 semaines si le dossier est complet.
"""
    }
}

CONTACT_TEXT = """
📞 **Contact & Prochaines Étapes**

Abdellah, ce rapport est une base solide pour démarrer.

**Pour avancer concrètement:**

1.  **Lis bien chaque section** ci-dessus.
2.  **Note tes questions** ou points de désaccord.
3.  **Contacte-moi directement** pour qu'on fixe un rendez-vous avec un avocat ou un expert-comptable.

📱 **Mon WhatsApp:**
+213 776 206 336

🤖 **Mon Telegram:**
@TonUsername (Remplace ceci par ton vrai username)

💪 **On est ensemble sur ce projet.**
"""

# --- لوحة المفاتيح (Keyboards) ---

def main_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("1️⃣ Concept & Modèle Économique", callback_data="section_1")],
        [InlineKeyboardButton("2️⃣ Cadre Juridique (Détails)", callback_data="section_2")],
        [InlineKeyboardButton("3️⃣ Risques & Solutions", callback_data="section_3")],
        [InlineKeyboardButton("4️⃣ Plan d'Action 90 Jours", callback_data="section_4")],
        [InlineKeyboardButton("5️⃣ Outils & Automatisation", callback_data="section_5")],
        [InlineKeyboardButton("❓ Questions Fréquentes (FAQ)", callback_data="show_faqs")],
        [InlineKeyboardButton("📞 Contacter le Partenaire", callback_data="contact")]
    ]
    return InlineKeyboardMarkup(keyboard)

def back_keyboard():
    keyboard = [
        [InlineKeyboardButton("🏠 Retour au Menu Principal", callback_data="main_menu")]
    ]
    return InlineKeyboardMarkup(keyboard)

def faq_menu_keyboard():
    keyboard = []
    # ترتيب الأسئلة
    ordered_keys = ["faq_1", "faq_2", "faq_3", "faq_4", "faq_5", "faq_6"]
    for key in ordered_keys:
        if key in FAQS:
            keyboard.append([InlineKeyboardButton(FAQS[key]['q'], callback_data=key)])
    keyboard.append([InlineKeyboardButton("🏠 Retour au Menu Principal", callback_data="main_menu")])
    return InlineKeyboardMarkup(keyboard)

# --- المعالجات (Handlers) ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    logger.info(f"User {user.first_name} started the bot.")
    await update.message.reply_text(
        MAIN_MENU_TEXT,
        reply_markup=main_menu_keyboard(),
        parse_mode='Markdown'
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "main_menu":
        await query.edit_message_text(text=MAIN_MENU_TEXT, reply_markup=main_menu_keyboard(), parse_mode='Markdown')

    elif data == "contact":
        await query.edit_message_text(text=CONTACT_TEXT, reply_markup=back_keyboard(), parse_mode='Markdown')

    elif data == "show_faqs":
        await query.edit_message_text(text="❓ **Choisis une question:**", reply_markup=faq_menu_keyboard(), parse_mode='Markdown')

    elif data in SECTIONS:
        section = SECTIONS[data]
        # استخدام الاسم كعنوان داخل النص
        full_text = f"**{section['title']}**\n{section['text']}"
        await query.edit_message_text(text=full_text, reply_markup=back_keyboard(), parse_mode='Markdown')

    elif data in FAQS:
        faq = FAQS[data]
        full_text = f"**❓ Question: {faq['q']}**\n{faq['a']}"
        await query.edit_message_text(text=full_text, reply_markup=back_keyboard(), parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Utilise /start pour voir le rapport complet.")

# --- التشغيل الرئيسي ---

def main():
    TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "YOUR_TOKEN_HERE")

    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button))

    logger.info("✅ Bot démarré — Version Professionnelle Complète.")
    application.run_polling()

if __name__ == "__main__":
    main()
