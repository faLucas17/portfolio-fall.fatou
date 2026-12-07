"""Al-Barakah est en ligne : lien, statut et description complète."""
from django.db import migrations

from portfolio.contenu import AL_BARAKAH


def appliquer(apps, schema_editor):
    Projet = apps.get_model("portfolio", "Projet")
    champs = {k: v for k, v in AL_BARAKAH.items() if k not in ("titre", "ordre", "icone", "logo")}
    Projet.objects.filter(titre="Al-Barakah").update(**champs)


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0008_bayt_al_ilm_nouveau_lien")]
    operations = [migrations.RunPython(appliquer, migrations.RunPython.noop)]
