"""
Textes du portfolio partagés entre la commande charger_contenu (base vide)
et les migrations de données (base déjà remplie sur Render).
"""

ACCROCHE = (
    "Je transforme une idée en application qui tourne vraiment, "
    "du premier écran jusqu'à la mise en ligne."
)

A_PROPOS = (
    "Je suis développeuse Full Stack, et j'adore ça. Mais ce qui rend mon profil un peu différent, "
    "c'est que je termine en parallèle un deuxième Master en Sciences des Données. Résultat : je sais coder "
    "une application de A à Z, et je sais aussi analyser les données qu'elle produit.\n\n"
    "Ce qui me motive au quotidien, c'est de transformer une idée en une vraie application que les gens "
    "utilisent. Pendant 6 mois chez Bakeli, je l'ai fait sur des produits bien réels : un chatbot de support, "
    "une appli mobile, et un système d'authentification unique.\n\n"
    "Et le fameux « ça marche sur ma machine » ? Très peu pour moi. Mon truc, c'est d'aller jusqu'au bout : "
    "je déploie, je configure la base de données, les e-mails, et je vérifie que l'utilisateur final n'a aucun "
    "souci. J'aime aussi rendre mes applications concrètes et utiles au quotidien, en intégrant des solutions "
    "de paiement mobile (Wave, Orange Money) par exemple.\n\n"
    "Et la Data dans tout ça ? C'est mon atout en plus. Quand une application génère des chiffres, je suis "
    "capable de les transformer en tableaux de bord clairs et en réponses concrètes. En gros, je code votre "
    "produit, et je vous aide aussi à comprendre ce qu'il raconte.\n\n"
    "Ma devise ? Faire simple, faire utile, et faire en sorte que ça tourne en prod."
)

GLOWLUXE = dict(
    sous_titre="Boutique de mode en ligne, co-fondée avec une amie, développée seule",
    description=(
        "Boutique de mode (prêt-à-porter, crochet fait main, accessoires) que nous avons lancée "
        "à deux avec une amie. J'ai conçu et développé toute l'application seule : une seule base "
        "de code pour iPhone, Android et le web, du catalogue jusqu'à la livraison suivie en direct."
    ),
    points_cles=(
        "Panier sans compte, fusionné automatiquement à la connexion\n"
        "Paiement Wave, Orange Money et carte, avec acompte selon le montant\n"
        "Attribution automatique des livreurs (disponibilité, charge, distance) et suivi en direct\n"
        "Espace livreur dans l'appli : disponibilité, GPS, encaissement\n"
        "E-mails Brevo : confirmation, paiement reçu, livreur désigné, promotions\n"
        "Version web en production sur Cloudflare Pages"
    ),
    technologies="Expo, React Native, Django, PostgreSQL, Cloudflare, Brevo",
    categorie="perso",
    statut="en_ligne",
    lien_demo="https://glowluxe-99q.pages.dev/",
)

BAYT_AL_ILM = dict(
    titre="Bayt Al-Ilm CATK",
    sous_titre="Bibliothèque numérique, projet client",
    description=(
        "Bibliothèque numérique avec une API Django et une interface React, réalisée pour un client. "
        "Déploiements automatiques à chaque mise à jour du code."
    ),
    categorie="client",
    lien_demo="https://baytalilm-catk.netlify.app/",
)

AL_BARAKAH = dict(
    titre="Al-Barakah",
    sous_titre="Plateforme de collecte et de redistribution de la Zakat",
    description=(
        "Plateforme pour calculer sa Zakat, faire un don en ligne et suivre où va l'argent. "
        "Le projet est parti d'un cahier des charges et d'un document technique que j'ai rédigés en LaTeX."
    ),
    points_cles=(
        "Calculateur de Zakat (épargne, or, marchandises, dettes), nissab mis à jour selon le cours de l'or\n"
        "Dons de Zakat al-Mal, Zakat al-Fitr, Sadaqa et Waqf par Wave, Orange Money, Free Money ou carte\n"
        "Campagnes de collecte avec barre de progression\n"
        "Pages Bénéficiaires et Transparence sur la répartition des fonds\n"
        "Formulaire de demande d'aide, espace membre, installable sur téléphone"
    ),
    technologies="Laravel, Docker, Render",
    categorie="perso",
    statut="en_ligne",
    lien_demo="https://al-barakah-366t.onrender.com",
    logo="img/projets/al-barakah.png",
    icone="shield-check",
    ordre=6,
)


# Logos des projets (fichiers dans static/img/projets/), appliqués après création
LOGOS = {
    "Lexora": "img/projets/lexora.png",
    "KSJI, Kébé Services Juridiques Islamiques": "img/projets/ksji.png",
    "Bayt Al-Ilm CATK": "img/projets/bayt-al-ilm.png",
    "GlowLuxe By Sofa": "img/projets/glowluxe.png",
    "Al-Barakah": "img/projets/al-barakah.png",
    "Teranga Voyages": "img/projets/teranga-voyages.png",
}
