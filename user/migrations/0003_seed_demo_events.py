from django.contrib.auth.hashers import make_password
from django.db import migrations
from user.management.commands.seed_demo_events import DEMO_EVENTS, DEMO_ORGANIZERS


def seed_demo_data(apps, schema_editor):
    User = apps.get_model("auth", "User")
    Profile = apps.get_model("user", "Profile")
    Organizer = apps.get_model("user", "Organizer")
    Event = apps.get_model("user", "Event")
    Seat = apps.get_model("user", "Seat")
    SiteNotification = apps.get_model("user", "SiteNotification")

    # Clean up placeholder test event if present
    Event.objects.filter(title__iexact="test").delete()

    organizers_map = {}
    for org_data in DEMO_ORGANIZERS:
        user, created = User.objects.get_or_create(
            username=org_data["username"],
            defaults={
                "email": org_data["email"],
                "first_name": org_data["first_name"],
                "last_name": org_data["last_name"],
                "password": make_password(org_data["password"]),
            },
        )
        profile, _ = Profile.objects.get_or_create(
            user=user,
            defaults={"role": "organizer"},
        )
        if profile.role != "organizer":
            profile.role = "organizer"
            profile.save(update_fields=["role"])

        organizer, _ = Organizer.objects.update_or_create(
            user=user,
            defaults={
                "organization_name": org_data["organization_name"],
                "logo": org_data["logo"],
                "website": org_data["website"],
                "phone": org_data["phone"],
                "city": org_data["city"],
                "state": org_data["state"],
                "description": org_data["description"],
                "bank_name": org_data["bank_name"],
                "bank_account_number": org_data["bank_account_number"],
                "bank_ifsc_code": org_data["bank_ifsc_code"],
                "upi_id": org_data["upi_id"],
            },
        )
        organizers_map[org_data["username"]] = organizer

    for ev_data in DEMO_EVENTS:
        organizer = organizers_map[ev_data["organizer_username"]]
        event_fields = {
            "organizer": organizer,
            "description": ev_data["description"],
            "host": ev_data["host"],
            "special_attractions": ev_data["special_attractions"],
            "date": ev_data["date"],
            "time": ev_data["time"],
            "end_time": ev_data["end_time"],
            "location": ev_data["location"],
            "latitude": ev_data["latitude"],
            "longitude": ev_data["longitude"],
            "banner": ev_data["banner"],
            "capacity": ev_data["capacity"],
            "category": ev_data["category"],
            "price": ev_data["price"],
            "terms_and_conditions": ev_data["terms_and_conditions"],
            "registration_deadline": ev_data["registration_deadline"],
        }

        event, created = Event.objects.update_or_create(
            title=ev_data["title"],
            defaults=event_fields,
        )

        existing_count = Seat.objects.filter(event=event).count()
        if existing_count < event.capacity:
            existing_nos = set(
                Seat.objects.filter(event=event).values_list("seat_no", flat=True)
            )
            seats_to_create = [
                Seat(event=event, seat_no=seat_no)
                for seat_no in range(1, event.capacity + 1)
                if seat_no not in existing_nos
            ]
            Seat.objects.bulk_create(seats_to_create, ignore_conflicts=True)

        if created:
            SiteNotification.objects.get_or_create(
                event=event,
                notification_type="new_event",
                defaults={
                    "title": "🎉 New Event Live",
                    "message": f"{event.title} is now open for registration.",
                },
            )


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("user", "0002_booking_order_id"),
    ]

    operations = [
        migrations.RunPython(seed_demo_data, reverse_code=noop_reverse),
    ]
