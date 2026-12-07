"""Logo de Teranga Voyages sur sa carte projet."""
from django.db import migrations


def appliquer(apps, schema_editor):
    apps.get_model("portfolio", "Projet").objects.filter(titre="Teranga Voyages").update(logo="img/projets/teranga-voyages.png")


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0012_logos_projets")]
    operations = [migrations.RunPython(appliquer, migrations.RunPython.noop)]
