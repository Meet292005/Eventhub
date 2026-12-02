from django.db import migrations
from user.migrations import __name__ as migrations_pkg  # noqa: F401
import importlib

seed_0003 = importlib.import_module("user.migrations.0003_seed_demo_events")


class Migration(migrations.Migration):

    dependencies = [
        ("user", "0003_seed_demo_events"),
    ]

    operations = [
        migrations.RunPython(
            seed_0003.seed_demo_data,
            reverse_code=seed_0003.noop_reverse,
        ),
    ]
