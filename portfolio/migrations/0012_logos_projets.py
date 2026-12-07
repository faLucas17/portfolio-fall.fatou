"""Logos de Lexora, KSJI, Bayt Al-Ilm CATK et GlowLuxe sur leurs cartes projet."""
from django.db import migrations

LOGOS = {
    "Lexora": "img/projets/lexora.png",
    "KSJI, Kébé Services Juridiques Islamiques": "img/projets/ksji.png",
    "Bayt Al-Ilm CATK": "img/projets/bayt-al-ilm.png",
    "GlowLuxe By Sofa": "img/projets/glowluxe.png",
}


def appliquer(apps, schema_editor):
    Projet = apps.get_model("portfolio", "Projet")
    for titre, logo in LOGOS.items():
        Projet.objects.filter(titre=titre).update(logo=logo)


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0011_logo_al_barakah")]
    operations = [migrations.RunPython(appliquer, migrations.RunPython.noop)]
