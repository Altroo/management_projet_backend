from django.db import migrations


def record_release(apps, schema_editor):
    entry, _ = apps.get_model("ws", "ChangelogEntry").objects.using(
        schema_editor.connection.alias
    ).get_or_create(
        date="2026-12-02",
        defaults={
            "version": "4.2.6",
            "title_fr": "Validation des formulaires au clic",
            "title_en": "Form validation on submit",
            "changes_fr": (
                "Les boutons d’ajout du budget réel et des échéances restent accessibles "
                "quand une ligne est incomplète. Les champs à corriger apparaissent en rouge "
                "après le clic, avec un récapitulatif et un retour en haut du formulaire.\n"
                "Le même comportement s’applique aux catégories, sous-catégories, "
                "au profil société et à la génération de rapports.\n"
                "Les valeurs saisies sont conservées en cas d’erreur ; les lignes invalides "
                "ne sont pas enregistrées."
            ),
            "changes_en": (
                "Real-budget and payment-schedule add buttons remain available when a row "
                "is incomplete. Fields to correct appear in red after clicking, with a "
                "summary and a return to the top of the form.\n"
                "The same behavior applies to categories, subcategories, the company "
                "profile and report generation.\n"
                "Entered values are preserved on errors; invalid rows are not saved."
            ),
            "is_published": False,
        },
    )
    if entry.version != "4.2.6":
        raise ValueError("Another changelog entry already exists for this release date")


class Migration(migrations.Migration):
    dependencies = [("ws", "0006_internal_model_fallback")]
    operations = [migrations.RunPython(record_release, migrations.RunPython.noop)]
