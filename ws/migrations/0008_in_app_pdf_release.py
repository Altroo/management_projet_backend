from django.db import migrations


def record_release(apps, schema_editor):
    entries = apps.get_model("ws", "ChangelogEntry").objects.using(
        schema_editor.connection.alias
    )
    entry, _ = entries.get_or_create(
        date="2026-12-18",
        defaults={
            "version": "4.2.9",
            "title_fr": "Aperçu et impression des rapports financiers",
            "title_en": "Financial report preview and printing",
            "changes_fr": (
                "Les rapports financiers, y compris ceux ouverts depuis un projet, s’affichent "
                "dans la fenêtre active du navigateur ou de l’application installée.\n"
                "Imprimez ou téléchargez le PDF depuis l’aperçu."
            ),
            "changes_en": (
                "Financial reports, including reports opened from a project, appear in the "
                "current browser or installed app window.\n"
                "Print or download the PDF from its preview."
            ),
            "is_published": False,
        },
    )
    if entry.version != "4.2.9":
        raise ValueError("Another changelog entry already exists for this release date")


class Migration(migrations.Migration):
    dependencies = [("ws", "0007_form_validation_release")]
    operations = [migrations.RunPython(record_release, migrations.RunPython.noop)]
