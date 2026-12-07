"""Logo d'Al-Barakah sur sa carte projet."""
from django.db import migrations


def appliquer(apps, schema_editor):
    apps.get_model("portfolio", "Projet").objects.filter(titre="Al-Barakah").update(logo="img/projets/al-barakah.png")


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0010_projet_logo")]
    operations = [migrations.RunPython(appliquer, migrations.RunPython.noop)]
