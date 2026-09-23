# Generated for the BAHIS-desk Dashboard module feature.
#
# BAHIS-desk (chameleon-workstation)'s `MenuItemTypes` enum hardcodes numeric
# module_type values it expects over the API: form=1, list=2, module=3,
# iframe=4, submitted=5, dashboard=6. The first four match this app's existing
# ModuleType rows (Form=1, List=2, Container=3, URL=4) by coincidence of
# creation order; `submitted` (5) was never given a matching ModuleType here
# and has no bahis-desk route wired to it (dead placeholder). This migration
# seeds "Dashboard" at an explicit pk of 6 to line up with bahis-desk's
# already-shipped enum value, rather than 5 (the next value Postgres would
# otherwise auto-assign), and re-syncs the id sequence afterwards so future
# ModuleType rows created without an explicit pk (e.g. via Django admin)
# continue from 7 instead of colliding with this row.
#
# It also backfills a Dashboard module for every List module that already
# exists, mirroring what Module.save() now does automatically for new/edited
# List modules going forward (see nexus/desk/models.py). Access to a module
# is granted purely by its `form` field matching a Kobo asset the user can
# view (nexus.desk.utils.get_modules_for_user) - not by module_type - so once
# this sibling row exists, Dashboard access matches List access automatically.
from django.db import migrations


def add_dashboard_module_type(apps, schema_editor):
    ModuleType = apps.get_model("desk", "ModuleType")
    Module = apps.get_model("desk", "Module")

    dashboard_type, _ = ModuleType.objects.get_or_create(id=6, defaults={"title": "Dashboard"})

    with schema_editor.connection.cursor() as cursor:
        cursor.execute(
            "SELECT setval(pg_get_serial_sequence('desk_moduletype', 'id'), " "(SELECT MAX(id) FROM desk_moduletype))"
        )

    existing_dashboard_forms = set(Module.objects.filter(module_type=dashboard_type).values_list("form", flat=True))
    for list_module in Module.objects.filter(module_type__title="List").exclude(form__isnull=True).exclude(form=""):
        if list_module.form in existing_dashboard_forms:
            continue
        title = list_module.title[:-5] if list_module.title.endswith(" List") else list_module.title
        Module.objects.create(
            title=f"{title} Dashboard",
            icon=list_module.icon,
            form=list_module.form,
            module_type=dashboard_type,
            parent_module=list_module.parent_module,
            sort_order=list_module.sort_order + 1,
            is_active=list_module.is_active,
        )
        existing_dashboard_forms.add(list_module.form)


def remove_dashboard_module_type(apps, schema_editor):
    ModuleType = apps.get_model("desk", "ModuleType")
    Module = apps.get_model("desk", "Module")

    Module.objects.filter(module_type__title="Dashboard").delete()
    ModuleType.objects.filter(id=6, title="Dashboard").delete()

    with schema_editor.connection.cursor() as cursor:
        cursor.execute(
            "SELECT setval(pg_get_serial_sequence('desk_moduletype', 'id'), "
            "(SELECT COALESCE(MAX(id), 1) FROM desk_moduletype))"
        )


class Migration(migrations.Migration):

    dependencies = [
        ("desk", "0003_alter_module_icon"),
    ]

    operations = [
        migrations.RunPython(add_dashboard_module_type, remove_dashboard_module_type),
    ]
