from django.core.management import call_command
from django.db import migrations


def create_cache_table(apps, schema_editor):
    # The database cache (see CACHES) backs django-tripwire's strikes and bans.
    call_command("createcachetable", database=schema_editor.connection.alias)


class Migration(migrations.Migration):
    dependencies = [("content", "0003_alter_suspendedlist_is_suspended")]

    operations = [migrations.RunPython(create_cache_table, migrations.RunPython.noop)]
