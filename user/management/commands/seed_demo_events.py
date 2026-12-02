from datetime import date, time
from decimal import Decimal
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.db import transaction
from user.models import Event, Organizer, Seat


DEMO_ORGANIZERS = [
    {
        "username": "echolive_events",
        "email": "bookings@echolive.in",
        "first_name": "Rohan",
        "last_name": "Kapoor",
        "password": "DemoUser@2026",
        "organization_name": "EchoLive Entertainment",
        "logo": "organizer_profiles/echolive_logo.png",
        "website": "https://echolive.in",
        "phone": "+91 98204 51290",
        "city": "Mumbai",
        "state": "Maharashtra",
        "description": (
            "Mumbai-based live concert, acoustic sunset session, and cultural food festival "
            "curators producing unforgettable stadium and open-air experiences across India."
        ),
        "bank_name": "HDFC Bank",
        "bank_account_number": "50200048192034",
        "bank_ifsc_code": "HDFC0000240",
        "upi_id": "echolive@hdfcbank",
    },
    {
        "username": "nexustech_india",
        "email": "summits@nexustech.org.in",
        "first_name": "Ananya",
        "last_name": "Subramanian",
        "password": "DemoUser@2026",
        "organization_name": "Nexus Tech Collective",
        "logo": "organizer_profiles/nexustech_logo.png",
        "website": "https://nexustech.org.in",
        "phone": "+91 99012 78431",
        "city": "Bengaluru",
        "state": "Karnataka",
        "description": (
            "India's premier developer and engineering community hosting AI systems summits, "
            "24-hour cloud hackathons, and hands-on product design bootcamps."
        ),
        "bank_name": "ICICI Bank",
        "bank_account_number": "000205031847",
        "bank_ifsc_code": "ICIC0000002",
        "upi_id": "nexustech@icici",
    },
    {
        "username": "prana_heritage",
        "email": "hello@pranawellness.in",
        "first_name": "Kavya",
        "last_name": "Desai",
        "password": "DemoUser@2026",
        "organization_name": "Prana & Heritage Experiences",
        "logo": "organizer_profiles/prana_logo.png",
        "website": "https://pranawellness.in",
        "phone": "+91 97250 63918",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "description": (
            "Curators of sunrise riverfront marathons, contemporary art biennales, and holistic "
            "mindfulness retreats celebrating movement, heritage, and community wellbeing."
        ),
        "bank_name": "Axis Bank",
        "bank_account_number": "918020047192831",
        "bank_ifsc_code": "UTIB0000032",
        "upi_id": "pranaexperiences@okaxis",
    },
]


DEMO_EVENTS = [
    # --- Organizer 1: EchoLive Entertainment ---
    {
        "organizer_username": "echolive_events",
        "title": "Sufi & Indie Sunset Live",
        "category": "music",
        "host": "Kabir Cafe & Nooran Collective",
        "date": date(2026, 12, 20),
        "time": time(18, 0),
        "end_time": time(22, 0),
        "registration_deadline": date(2026, 12, 19),
        "location": "Jio World Garden, BKC, Mumbai",
        "latitude": Decimal("19.065300"),
        "longitude": Decimal("72.868600"),
        "capacity": 300,
        "price": Decimal("1499.00"),
        "banner": "event_banners/sufi_indie_sunset.jpg",
        "special_attractions": "Acoustic sunset opening set, artisanal chai lounge, live Sufi fusion finale",
        "description": (
            "Experience an intimate open-air evening under the Mumbai sky as Sufi folk melodies meet "
            "contemporary indie acoustics at Jio World Garden.\n\n"
            "Schedule Highlights:\n"
            "• 6:00 PM – Doors open & acoustic courtyard warm-up\n"
            "• 7:00 PM – Indie singer-songwriter showcase\n"
            "• 8:30 PM – Headlining Sufi Fusion Ensemble live set\n\n"
            "Includes curated craft beverage stalls, comfortable lawn seating zones, and digital QR entry."
        ),
        "terms_and_conditions": "Gates open 45 minutes prior to showtime. Outside food/beverages not permitted. Carry a valid photo ID alongside your EventHub QR pass.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Bombay Artisanal Food & Craft Festival",
        "category": "food",
        "host": "Chef Ranveer Brar & 40+ Independent Kitchens",
        "date": date(2027, 1, 10),
        "time": time(12, 0),
        "end_time": time(22, 0),
        "registration_deadline": date(2027, 1, 9),
        "location": "Mahalaxmi Racecourse Lawns, Mumbai",
        "latitude": Decimal("18.982200"),
        "longitude": Decimal("72.819000"),
        "capacity": 400,
        "price": Decimal("499.00"),
        "banner": "event_banners/artisanal_food_fest.jpg",
        "special_attractions": "40+ gourmet pop-ups, live wood-fire culinary masterclasses, twilight acoustic stage",
        "description": (
            "A full-day culinary celebration bringing together India's finest independent chefs, craft "
            "coffee roasters, sourdough bakeries, and regional street-food revivalists.\n\n"
            "What Your Pass Includes:\n"
            "• Full-day festival entry across all tasting pavilions\n"
            "• Access to 4 live chef masterclasses and fermentation workshops\n"
            "• Evening vinyl DJ and indie acoustic lawn sessions\n\n"
            "Family and pet-friendly outdoor lawns with shaded picnic cabanas."
        ),
        "terms_and_conditions": "Entry ticket covers festival access and workshops; food & beverage tasting tokens are available at stalls. Re-entry allowed with wristband.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Echoes Midnight Electronic Tour",
        "category": "music",
        "host": "KSHMR, Ritviz & Anyasa",
        "date": date(2027, 1, 24),
        "time": time(19, 30),
        "end_time": time(23, 45),
        "registration_deadline": date(2027, 1, 23),
        "location": "Dome SVP Stadium, Worli, Mumbai",
        "latitude": Decimal("18.994200"),
        "longitude": Decimal("72.815200"),
        "capacity": 500,
        "price": Decimal("2499.00"),
        "banner": "event_banners/electronic_arena_tour.jpg",
        "special_attractions": "360-degree kinetic LED rig, Dolby Atmos arena sound, synchronized laser show",
        "description": (
            "Mumbai's biggest indoor electronic showcase returns with custom visual architecture, "
            "melodic techno headliners, and high-energy live synth performances.\n\n"
            "Arena Lineup:\n"
            "• 7:30 PM – Deep House & Melodic Techno opening act\n"
            "• 9:00 PM – Live AV performance with custom visuals\n"
            "• 10:30 PM – Headliner mainstage arena finale\n\n"
            "Strict age 18+ entry for arena floor sections."
        ),
        "terms_and_conditions": "18+ event; government photo ID mandatory at gate. Professional cameras and flash photography prohibited.",
    },

    # --- Organizer 2: Nexus Tech Collective ---
    {
        "organizer_username": "nexustech_india",
        "title": "India AI & LLM Systems Summit 2026",
        "category": "tech",
        "host": "Nexus Engineering Guild & AI Founders Forum",
        "date": date(2026, 12, 18),
        "time": time(9, 30),
        "end_time": time(18, 0),
        "registration_deadline": date(2026, 12, 16),
        "location": "BIEC Convention Centre, Tumkur Road, Bengaluru",
        "latitude": Decimal("13.062600"),
        "longitude": Decimal("77.475400"),
        "capacity": 250,
        "price": Decimal("1299.00"),
        "banner": "event_banners/ai_systems_summit.jpg",
        "special_attractions": "24 technical talks, agentic workflows deep-dive, startup demo alley, networking lunch",
        "description": (
            "Join 250+ ML engineers, systems architects, and AI founders for a pragmatic full-day "
            "conference focused on production LLM inference, evaluation pipelines, and multi-agent architectures.\n\n"
            "Tracks Covered:\n"
            "• Low-Latency Inference & Quantization at Scale\n"
            "• Production RAG, Retrieval & Eval Harnesses\n"
            "• Autonomous Tool-Using Agents in Enterprise\n\n"
            "Ticket includes conference badge, gourmet buffet lunch, barista coffee bar, and session recordings."
        ),
        "terms_and_conditions": "Conference badge must be worn at all times inside BIEC halls. Tickets are transferable up to 24 hours before the summit.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "BuildWithCloud Developer Hackathon",
        "category": "tech",
        "host": "Bengaluru Cloud Native & Open Source Chapter",
        "date": date(2027, 1, 16),
        "time": time(9, 0),
        "end_time": time(21, 0),
        "registration_deadline": date(2027, 1, 14),
        "location": "91springboard, Koramangala 8th Block, Bengaluru",
        "latitude": Decimal("12.935200"),
        "longitude": Decimal("77.624500"),
        "capacity": 150,
        "price": Decimal("0.00"),
        "banner": "event_banners/cloud_hackathon.jpg",
        "special_attractions": "₹3,00,000 prize pool, free cloud credits, midnight pizza & mentoring hours",
        "description": (
            "A high-energy developer sprint challenging engineers, designers, and indie builders to ship "
            "working AI-native web products in a single day.\n\n"
            "Event Format:\n"
            "• 9:00 AM – Problem statements & team formation\n"
            "• 10:30 AM – Hacking sprint + 1:1 mentor office hours\n"
            "• 6:30 PM – Live 4-minute product demos & jury awards\n\n"
            "Free registration for verified developers—bring your laptop and charger!"
        ),
        "terms_and_conditions": "All submitted code must be built during the event window using open-source frameworks. Maximum 4 members per team.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "Full-Stack & Product Design Bootcamp",
        "category": "education",
        "host": "Siddharth Mehta (Staff Engineer) & Rhea Nair (Design Lead)",
        "date": date(2027, 2, 6),
        "time": time(10, 0),
        "end_time": time(17, 0),
        "registration_deadline": date(2027, 2, 4),
        "location": "WeWork Galaxy, Residency Road, Bengaluru",
        "latitude": Decimal("12.971800"),
        "longitude": Decimal("77.600400"),
        "capacity": 120,
        "price": Decimal("799.00"),
        "banner": "event_banners/product_design_bootcamp.jpg",
        "special_attractions": "Hands-on Figma-to-Production lab, portfolio critique, completion certificate",
        "description": (
            "Bridge the gap between clean UI systems and scalable backend architecture in this intensive "
            "weekend workshop designed for aspiring product engineers and designers.\n\n"
            "Curriculum:\n"
            "• Design Tokens, Typography Scales & Responsive Grids\n"
            "• Building Fast APIs with Django & Postgres Indexing\n"
            "• Live Portfolio & Architecture Review\n\n"
            "Includes printed workbook, high-speed Wi-Fi, lunch, and verified digital certificate."
        ),
        "terms_and_conditions": "Participants must bring their own laptop with Git and Python/Node pre-installed.",
    },

    # --- Organizer 3: Prana & Heritage Experiences ---
    {
        "organizer_username": "prana_heritage",
        "title": "Sabarmati Sunrise Half Marathon 2026",
        "category": "sports",
        "host": "Gujarat Runners Club & Prana Athletics",
        "date": date(2026, 12, 27),
        "time": time(5, 30),
        "end_time": time(10, 30),
        "registration_deadline": date(2026, 12, 24),
        "location": "Sabarmati Riverfront Event Centre, Ahmedabad",
        "latitude": Decimal("23.012400"),
        "longitude": Decimal("72.578900"),
        "capacity": 350,
        "price": Decimal("599.00"),
        "banner": "event_banners/sunrise_half_marathon.jpg",
        "special_attractions": "RFID timing chip bib, finisher medal, hydration stations every 2km, post-run breakfast",
        "description": (
            "Lace up for Ahmedabad's most scenic morning run along the Sabarmati Riverfront promenade "
            "as dawn breaks over Atal Pedestrian Bridge.\n\n"
            "Race Categories (All Included in Pass):\n"
            "• 21.1 KM Half Marathon (Timed Flag-off: 5:45 AM)\n"
            "• 10 KM Riverfront Run (Timed Flag-off: 6:15 AM)\n"
            "• 5 KM Community Fun Run (Flag-off: 6:45 AM)\n\n"
            "Includes dry-fit race tee, timing bib, on-course medical/physio support, and hot breakfast."
        ),
        "terms_and_conditions": "Runners must collect race bibs 1 day prior or 45 mins before flag-off. Medical fitness self-declaration mandatory.",
    },
    {
        "organizer_username": "prana_heritage",
        "title": "Modern Canvas & Sculpture Biennale",
        "category": "art",
        "host": "Curated by Tara Parekh & West India Art Guild",
        "date": date(2027, 1, 18),
        "time": time(10, 30),
        "end_time": time(19, 30),
        "registration_deadline": date(2027, 1, 17),
        "location": "Amdavad ni Gufa & Kanoria Centre, Ahmedabad",
        "latitude": Decimal("23.037200"),
        "longitude": Decimal("72.548400"),
        "capacity": 180,
        "price": Decimal("299.00"),
        "banner": "event_banners/modern_art_biennale.jpg",
        "special_attractions": "65+ contemporary artworks, live ceramic wheel demo, guided curator walk at 4 PM",
        "description": (
            "Explore bold contemporary oil canvases, kinetic metal sculptures, and mixed-media textile "
            "installations by 30 emerging and established South Asian artists.\n\n"
            "Exhibition Highlights:\n"
            "• Interactive outdoor courtyard sculpture trail\n"
            "• Guided curatorial walkthroughs at 11:30 AM & 4:00 PM\n"
            "• Printmaking & watercolour sketching corner for visitors\n\n"
            "Ideal for art collectors, design students, and weekend explorers."
        ),
        "terms_and_conditions": "Do not touch exhibited sculptures or unframed canvases. Flash photography is disabled inside gallery chambers.",
    },
    {
        "organizer_username": "prana_heritage",
        "title": "Himalayan Sound Bath & Vinyasa Retreat",
        "category": "health",
        "host": "Acharya Devendra & Prana Mindfulness Studio",
        "date": date(2027, 2, 14),
        "time": time(6, 30),
        "end_time": time(11, 0),
        "registration_deadline": date(2027, 2, 12),
        "location": "Sundarvan Nature Sanctuary Lawn, Ahmedabad",
        "latitude": Decimal("23.025800"),
        "longitude": Decimal("72.517500"),
        "capacity": 100,
        "price": Decimal("699.00"),
        "banner": "event_banners/sound_bath_yoga_retreat.jpg",
        "special_attractions": "Live Tibetan singing bowl healing, breathwork session, organic sattvic brunch",
        "description": (
            "Unplug from screens and reset your nervous system amidst lush morning greenery with guided "
            "Hatha-Vinyasa flow, pranayama breathwork, and resonant Himalayan sound bath healing.\n\n"
            "Morning Flow:\n"
            "• 6:30 AM – Herbal infusion welcome & grounding circle\n"
            "• 7:00 AM – Energizing sunrise Vinyasa yoga session\n"
            "• 8:30 AM – Deep restorative Tibetan singing bowl sound bath\n"
            "• 9:45 AM – Wholesome organic brunch under the banyan canopy\n\n"
            "Yoga mats and bolsters are provided for all registered attendees."
        ),
        "terms_and_conditions": "Wear comfortable breathable clothing. Arrive 15 minutes early for quiet mat setup.",
    },
]


class Command(BaseCommand):
    help = "Seeds realistic demo events with 3 distinct organizers, banners, and seat inventories."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Remove previous legacy test/past demo events before seeding fresh ones.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        if options.get("reset"):
            deleted_count, _ = Event.objects.filter(title__iexact="test").delete()
            if deleted_count:
                self.stdout.write(self.style.WARNING(f"Removed {deleted_count} test event(s)."))

        organizers_map = {}

        for org_data in DEMO_ORGANIZERS:
            user, created = User.objects.get_or_create(
                username=org_data["username"],
                defaults={
                    "email": org_data["email"],
                    "first_name": org_data["first_name"],
                    "last_name": org_data["last_name"],
                },
            )
            if created:
                user.set_password(org_data["password"])
                user.save()

            profile = user.profile
            if profile.role != "organizer":
                profile.role = "organizer"
                profile.save()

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
            self.stdout.write(
                self.style.SUCCESS(f"Organizer ready: {organizer.organization_name} ({organizer.city})")
            )

        created_events = 0
        updated_events = 0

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

            existing_seats = event.seats.count()
            if existing_seats < event.capacity:
                existing_nos = set(event.seats.values_list("seat_no", flat=True))
                seats_to_create = [
                    Seat(event=event, seat_no=seat_no)
                    for seat_no in range(1, event.capacity + 1)
                    if seat_no not in existing_nos
                ]
                Seat.objects.bulk_create(seats_to_create, ignore_conflicts=True)

            if created:
                created_events += 1
            else:
                updated_events += 1

            self.stdout.write(
                f"  -> [{event.category.upper()}] {event.title} | {organizer.organization_name} | Rs.{event.price} | {event.seats.count()} seats"
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"\nDone! Organizers: {len(organizers_map)}, Events created: {created_events}, updated: {updated_events}."
            )
        )
