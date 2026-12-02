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
    # =========================================================
    # PAGE 1 (Dec 2026 – Feb 2027)
    # =========================================================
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
            "Race Categories:\n"
            "• 21.1 KM Half Marathon (Timed Flag-off: 5:45 AM)\n"
            "• 10 KM Riverfront Run (Timed Flag-off: 6:15 AM)\n"
            "• 5 KM Community Fun Run (Flag-off: 6:45 AM)\n\n"
            "Includes dry-fit race tee, timing bib, on-course medical/physio support, and hot breakfast."
        ),
        "terms_and_conditions": "Runners must collect race bibs 1 day prior or 45 mins before flag-off. Medical fitness self-declaration mandatory.",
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
            "• Evening vinyl DJ and indie acoustic lawn sessions"
        ),
        "terms_and_conditions": "Entry ticket covers festival access and workshops; food tasting tokens available at stalls. Re-entry allowed with wristband.",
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
            "• 6:30 PM – Live 4-minute product demos & jury awards"
        ),
        "terms_and_conditions": "All submitted code must be built during the event window using open-source frameworks. Maximum 4 members per team.",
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
            "• Printmaking & watercolour sketching corner for visitors"
        ),
        "terms_and_conditions": "Do not touch exhibited sculptures or unframed canvases. Flash photography is disabled inside gallery chambers.",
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
            "• 10:30 PM – Headliner mainstage arena finale"
        ),
        "terms_and_conditions": "18+ event; government photo ID mandatory at gate. Professional cameras and flash photography prohibited.",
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
            "• Live Portfolio & Architecture Review"
        ),
        "terms_and_conditions": "Participants must bring their own laptop with Git and Python/Node pre-installed.",
    },

    # =========================================================
    # PAGE 2 (Feb 2027 – Aug 2027)
    # =========================================================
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
            "• 8:30 AM – Deep restorative Tibetan singing bowl sound bath"
        ),
        "terms_and_conditions": "Wear comfortable breathable clothing. Yoga mats and bolsters are provided on site.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Pune Indie Guitar & Acoustic Sessions",
        "category": "music",
        "host": "Prateek Kuhad Tribute Collective & Local Troubadours",
        "date": date(2027, 3, 7),
        "time": time(18, 30),
        "end_time": time(22, 0),
        "registration_deadline": date(2027, 3, 6),
        "location": "The Mills Courtyard, Sangamwadi, Pune",
        "latitude": Decimal("18.536200"),
        "longitude": Decimal("73.867100"),
        "capacity": 220,
        "price": Decimal("899.00"),
        "banner": "event_banners/guitar_acoustic_session.jpg",
        "special_attractions": "Unplugged amphitheater acoustics, fairy-lit courtyard, indie merch corner",
        "description": (
            "An evening dedicated to raw songwriting, fingerstyle acoustic guitars, and soulful "
            "vocal harmonies inside Pune's historic heritage mill courtyard.\n\n"
            "Lineup:\n"
            "• Three independent singer-songwriters from Pune & Mumbai\n"
            "• Acoustic string quartet encore"
        ),
        "terms_and_conditions": "Doors open at 6:00 PM. Seating is unreserved lawn and courtyard cushions.",
    },
    {
        "organizer_username": "prana_heritage",
        "title": "Konkan Coastal Cycling Gran Fondo",
        "category": "sports",
        "host": "Western Riders Club & Goa Tourism Cycling",
        "date": date(2027, 3, 21),
        "time": time(5, 45),
        "end_time": time(11, 30),
        "registration_deadline": date(2027, 3, 18),
        "location": "Miramar Promenade, Panaji, Goa",
        "latitude": Decimal("15.481900"),
        "longitude": Decimal("73.807700"),
        "capacity": 280,
        "price": Decimal("1199.00"),
        "banner": "event_banners/coastal_cycling_classic.jpg",
        "special_attractions": "80KM & 45KM coastal loops, neutral mechanical support van, finisher jersey",
        "description": (
            "Pedal past palm-fringed beaches and coastal plateaus in Goa's premier amateur endurance "
            "cycling sportive with timed climbs and full road marshalling.\n\n"
            "Included:\n"
            "• Electronic timing transponder & SAG wagon support\n"
            "• Electrolytes, energy gels, and post-ride coastal brunch"
        ),
        "terms_and_conditions": "ANSI/CE certified helmet and front/rear bike lights are strictly mandatory.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Bengaluru Specialty Coffee & Roasters Expo",
        "category": "food",
        "host": "Chikmagalur Growers Alliance & Third Wave Brewers",
        "date": date(2027, 4, 11),
        "time": time(10, 0),
        "end_time": time(19, 0),
        "registration_deadline": date(2027, 4, 10),
        "location": "Jayamahal Palace Grounds, Bengaluru",
        "latitude": Decimal("13.005600"),
        "longitude": Decimal("77.596500"),
        "capacity": 350,
        "price": Decimal("399.00"),
        "banner": "event_banners/specialty_coffee_roasters.jpg",
        "special_attractions": "Unlimited estate filter tastings, AeroPress throwdown, latte art finals",
        "description": (
            "Taste single-origin micro-lots directly from Chikmagalur, Coorg, and Araku Valley "
            "growers alongside India's top specialty coffee roasters.\n\n"
            "Highlights:\n"
            "• Guided sensory cupping tables every hour\n"
            "• Pour-over, V60 & cold brew home-barista clinics"
        ),
        "terms_and_conditions": "Tasting wristband issued at check-in. Reusable tasting cup provided to every guest.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "OpenSource & Distributed Systems Forum",
        "category": "tech",
        "host": "CNCF India Maintainers & Systems Guild",
        "date": date(2027, 5, 8),
        "time": time(9, 30),
        "end_time": time(17, 30),
        "registration_deadline": date(2027, 5, 6),
        "location": "T-Hub Phase 2, Madhapur, Hyderabad",
        "latitude": Decimal("17.434200"),
        "longitude": Decimal("78.379200"),
        "capacity": 300,
        "price": Decimal("999.00"),
        "banner": "event_banners/tech_summit_stage.jpg",
        "special_attractions": "Kafka & Kubernetes internals talks, contributor sprint room, hallway track",
        "description": (
            "Deep-dive engineering sessions for backend and infrastructure builders exploring consensus "
            "algorithms, high-throughput event streaming, and zero-downtime database migrations.\n\n"
            "Includes full-day catering, swag kit, and evening birds-of-a-feather roundtables."
        ),
        "terms_and_conditions": "Bring a laptop for afternoon hands-on contributor lab sessions.",
    },
    {
        "organizer_username": "prana_heritage",
        "title": "Monsoon Pottery & Ceramic Wheel Studio",
        "category": "art",
        "host": "Studio Terracotta & Master Potter Vikramaditya Rao",
        "date": date(2027, 6, 12),
        "time": time(11, 0),
        "end_time": time(16, 0),
        "registration_deadline": date(2027, 6, 10),
        "location": "Koregaon Park Art House, Lane 7, Pune",
        "latitude": Decimal("18.536400"),
        "longitude": Decimal("73.893900"),
        "capacity": 80,
        "price": Decimal("1150.00"),
        "banner": "event_banners/pottery_sculpture_lab.jpg",
        "special_attractions": "Individual electric pottery wheels, stoneware glazing, kiln-fired take-home piece",
        "description": (
            "Get your hands muddy in a serene garden studio learning wheel-throwing, centering clay, "
            "and hand-building sculptural mugs and bowls.\n\n"
            "All stoneware clay, aprons, tools, and kiln firing fees are included in the ticket."
        ),
        "terms_and_conditions": "Trim fingernails short before workshop. Fired pieces ready for pickup or courier after 10 days.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "Data Engineering & MLOps Conclave",
        "category": "tech",
        "host": "Pune Data Collective & PyData Chapter",
        "date": date(2027, 7, 17),
        "time": time(9, 30),
        "end_time": time(17, 30),
        "registration_deadline": date(2027, 7, 15),
        "location": "JW Marriott Convention Hall, SB Road, Pune",
        "latitude": Decimal("18.532300"),
        "longitude": Decimal("73.829900"),
        "capacity": 240,
        "price": Decimal("1499.00"),
        "banner": "event_banners/live_auditorium_keynote.jpg",
        "special_attractions": "Lakehouse architecture workshops, real-time feature store benchmarks, career clinic",
        "description": (
            "Practical case studies from senior data architects on Apache Iceberg, streaming ETL, "
            "vector search indexing, and automated ML model observability in production."
        ),
        "terms_and_conditions": "Valid photo ID required at registration desk for badge pickup.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Courtyard Indie Cinema & Filmmakers Night",
        "category": "other",
        "host": "MAMI Youth Collective & Indie Reels",
        "date": date(2027, 8, 14),
        "time": time(18, 30),
        "end_time": time(22, 30),
        "registration_deadline": date(2027, 8, 13),
        "location": "G5A Warehouse Courtyard, Mahalaxmi, Mumbai",
        "latitude": Decimal("18.993300"),
        "longitude": Decimal("72.826600"),
        "capacity": 140,
        "price": Decimal("449.00"),
        "banner": "event_banners/indie_film_screening.jpg",
        "special_attractions": "4K DCP open-air projection, Q&A with indie directors, artisan popcorn & cold brew",
        "description": (
            "An intimate rooftop & warehouse screening featuring four award-winning Indian short films "
            "and a restored indie feature, followed by live filmmaker Q&A."
        ),
        "terms_and_conditions": "No flash photography or video recording during screenings.",
    },

    # =========================================================
    # PAGE 3 (Sep 2027 – Jan 2028)
    # =========================================================
    {
        "organizer_username": "prana_heritage",
        "title": "National Athletics & Track Invitational",
        "category": "sports",
        "host": "Delhi Track Club & Athletics Welfare Foundation",
        "date": date(2027, 9, 5),
        "time": time(6, 30),
        "end_time": time(14, 0),
        "registration_deadline": date(2027, 9, 2),
        "location": "Jawaharlal Nehru Stadium Track, New Delhi",
        "latitude": Decimal("28.582800"),
        "longitude": Decimal("77.234400"),
        "capacity": 450,
        "price": Decimal("350.00"),
        "banner": "event_banners/athletics_track_championship.jpg",
        "special_attractions": "Photo-finish 100m/400m/1500m heats, relay finals, sports nutrition pavilion",
        "description": (
            "Open track & field meet inviting university sprinters, club runners, and spectators to "
            "experience Olympic-grade tartan track competition in the capital."
        ),
        "terms_and_conditions": "Only 6mm pyramid track spikes permitted on synthetic lanes. Spectator passes include main stand seating.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "Founder Pitch Night & Seed Demo Day",
        "category": "tech",
        "host": "Peak Builders Syndicate & Angel Network",
        "date": date(2027, 9, 25),
        "time": time(17, 0),
        "end_time": time(21, 0),
        "registration_deadline": date(2027, 9, 23),
        "location": "BHIVE Flagship, Church Street, Bengaluru",
        "latitude": Decimal("12.974600"),
        "longitude": Decimal("77.604800"),
        "capacity": 180,
        "price": Decimal("499.00"),
        "banner": "event_banners/startup_forum_crowd.jpg",
        "special_attractions": "10 live pre-seed SaaS pitches, investor AMA panel, curated founder mixer",
        "description": (
            "Watch 10 vetted early-stage startups pitch live to active angel investors and seed funds, "
            "followed by candid Q&A and open founder networking."
        ),
        "terms_and_conditions": "Respect Chatham House Rules during investor feedback sessions.",
    },
    {
        "organizer_username": "prana_heritage",
        "title": "Heritage Literature & Indie Book Fair",
        "category": "education",
        "host": "Jaipur Readers Guild & Independent Presses",
        "date": date(2027, 10, 16),
        "time": time(10, 30),
        "end_time": time(19, 30),
        "registration_deadline": date(2027, 10, 15),
        "location": "Jawahar Kala Kendra Lawns, Jaipur",
        "latitude": Decimal("26.876300"),
        "longitude": Decimal("75.808700"),
        "capacity": 320,
        "price": Decimal("199.00"),
        "banner": "event_banners/literature_book_fest.jpg",
        "special_attractions": "25+ indie publishers, author book signings, letterpress zine workshop",
        "description": (
            "Celebrate translated fiction, architectural histories, poetry chapbooks, and graphic novels "
            "at Jaipur's beloved sandstone arts complex.\n\n"
            "Includes voucher worth ₹100 redeemable at participating indie bookstore stalls."
        ),
        "terms_and_conditions": "Admission pass valid for full-day access to all author panels and stalls.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Neon Lights Winter Music Arena",
        "category": "music",
        "host": "When Chai Met Toast, Nucleya & Local Support",
        "date": date(2027, 11, 6),
        "time": time(17, 30),
        "end_time": time(23, 0),
        "registration_deadline": date(2027, 11, 5),
        "location": "Gachibowli Indoor & Outdoor Arena, Hyderabad",
        "latitude": Decimal("17.444900"),
        "longitude": Decimal("78.347200"),
        "capacity": 600,
        "price": Decimal("1799.00"),
        "banner": "event_banners/festival_stage_lights.jpg",
        "special_attractions": "Dual stages, confetti & laser finale, street food bazaar",
        "description": (
            "Hyderabad's signature winter music gathering blends indie pop warmth with bass-heavy "
            "electronic headliners across two synchronized festival stages."
        ),
        "terms_and_conditions": "No outside liquids or sharp objects. Re-entry is not permitted after 8:00 PM.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Old Delhi Night Street Food Carnival",
        "category": "food",
        "host": "Purani Dilli Culinary Guild",
        "date": date(2027, 11, 27),
        "time": time(16, 0),
        "end_time": time(23, 0),
        "registration_deadline": date(2027, 11, 26),
        "location": "Sunder Nursery Heritage Park, New Delhi",
        "latitude": Decimal("28.596900"),
        "longitude": Decimal("77.245400"),
        "capacity": 420,
        "price": Decimal("349.00"),
        "banner": "event_banners/street_culinary_market.jpg",
        "special_attractions": "Heritage chaat trail, winter daulat ki chaat, qawali courtyard",
        "description": (
            "Explore 50+ curated legacy kitchens serving winter specialties—nihari, jalebi, hot kulhad "
            "chai, and heirloom desserts—under warm paper lanterns."
        ),
        "terms_and_conditions": "Heritage park conservation rules apply; strictly zero single-use plastics.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "South India Cloud & DevSecOps Summit",
        "category": "tech",
        "host": "Chennai SRE & Platform Engineering Meetup",
        "date": date(2027, 12, 18),
        "time": time(9, 0),
        "end_time": time(17, 30),
        "registration_deadline": date(2027, 12, 16),
        "location": "IIT Madras Research Park, Taramani, Chennai",
        "latitude": Decimal("12.990600"),
        "longitude": Decimal("80.242100"),
        "capacity": 260,
        "price": Decimal("899.00"),
        "banner": "event_banners/ai_systems_summit.jpg",
        "special_attractions": "Zero-trust security lab, incident response game day, alumni showcase",
        "description": (
            "A full-day technical summit focused on cloud reliability, Kubernetes threat modeling, "
            "OpenTelemetry observability, and automated CI/CD hardening."
        ),
        "terms_and_conditions": "Carry government ID for IITM Research Park security gate clearance.",
    },
    {
        "organizer_username": "prana_heritage",
        "title": "Marine Drive Sunrise Yoga & Breathwork",
        "category": "health",
        "host": "Mumbai Dawn Wellness Collective",
        "date": date(2028, 1, 9),
        "time": time(6, 15),
        "end_time": time(8, 45),
        "registration_deadline": date(2028, 1, 8),
        "location": "NCPA Sea-Facing Promenade Lawn, Nariman Point, Mumbai",
        "latitude": Decimal("18.926100"),
        "longitude": Decimal("72.819900"),
        "capacity": 200,
        "price": Decimal("299.00"),
        "banner": "event_banners/sunrise_vinyasa_park.jpg",
        "special_attractions": "Ocean-breeze guided Ashtanga flow, cold-pressed juice bar, acoustic flute",
        "description": (
            "Greet the new year by the Arabian Sea with an invigorating 90-minute guided sunrise yoga "
            "and breathwork session accompanied by live bansuri flute."
        ),
        "terms_and_conditions": "Bring a personal towel; eco-friendly mats available on loan.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Analog Vinyl & Electronic Listening Bar",
        "category": "music",
        "host": "Boxout Vinyl Selectors & AudioCraft",
        "date": date(2028, 1, 29),
        "time": time(19, 0),
        "end_time": time(23, 30),
        "registration_deadline": date(2028, 1, 28),
        "location": "The Courtyard Community, Shantinagar, Bengaluru",
        "latitude": Decimal("12.959200"),
        "longitude": Decimal("77.599900"),
        "capacity": 160,
        "price": Decimal("749.00"),
        "banner": "event_banners/vinyl_dj_collective.jpg",
        "special_attractions": "Custom Klipsch horn sound system, rare jazz & house vinyl crates, craft mocktails",
        "description": (
            "An audiophile-grade listening night celebrating all-vinyl sets spanning Japanese jazz-funk, "
            "ambient electronica, and classic Chicago house."
        ),
        "terms_and_conditions": "Limited capacity intimate venue; early booking strongly advised.",
    },

    # =========================================================
    # PAGE 4 (Feb 2028 – Jul 2028)
    # =========================================================
    {
        "organizer_username": "prana_heritage",
        "title": "Contemporary Printmaking & Street Photo Expo",
        "category": "art",
        "host": "Calcutta Lens Collective & Studio Prints",
        "date": date(2028, 2, 19),
        "time": time(11, 0),
        "end_time": time(19, 0),
        "registration_deadline": date(2028, 2, 18),
        "location": "Kolkata Centre for Creativity, Anandapur, Kolkata",
        "latitude": Decimal("22.517400"),
        "longitude": Decimal("88.401700"),
        "capacity": 200,
        "price": Decimal("250.00"),
        "banner": "event_banners/photography_wall_expo.jpg",
        "special_attractions": "120 archival silver-gelatin prints, darkroom demo, artist monograph signings",
        "description": (
            "A curated retrospective of Indian documentary street photography and woodcut printmaking "
            "featuring live analog darkroom demonstrations."
        ),
        "terms_and_conditions": "Tripods and selfie sticks are not permitted inside exhibition rooms.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "Applied GenAI & Agentic Engineering Lab",
        "category": "tech",
        "host": "Nexus AI Research Fellows",
        "date": date(2028, 3, 11),
        "time": time(10, 0),
        "end_time": time(17, 30),
        "registration_deadline": date(2028, 3, 9),
        "location": "Microsoft Reactor Studio, Indiranagar, Bengaluru",
        "latitude": Decimal("12.978400"),
        "longitude": Decimal("77.640800"),
        "capacity": 140,
        "price": Decimal("1099.00"),
        "banner": "event_banners/cloud_hackathon.jpg",
        "special_attractions": "Hands-on multi-agent evals, tool-calling sandboxes, API credits for attendees",
        "description": (
            "A practical engineering lab where participants build, benchmark, and deploy deterministic "
            "tool-calling agents with real-world latency and safety guardrails."
        ),
        "terms_and_conditions": "Working Python 3.11+ environment required on attendee laptops.",
    },
    {
        "organizer_username": "prana_heritage",
        "title": "Western Ghats Trail & Endurance Bootcamp",
        "category": "sports",
        "host": "Sahyadri Trail Runners",
        "date": date(2028, 4, 2),
        "time": time(6, 0),
        "end_time": time(11, 0),
        "registration_deadline": date(2028, 3, 30),
        "location": "Pawna Lake Ridge Trailhead, Lonavala, Pune",
        "latitude": Decimal("18.672800"),
        "longitude": Decimal("73.493200"),
        "capacity": 180,
        "price": Decimal("899.00"),
        "banner": "event_banners/sunrise_half_marathon.jpg",
        "special_attractions": "15KM marked mountain ridge trail, hydration aid points, lakeside recovery breakfast",
        "description": (
            "Challenge yourself across rolling Sahyadri ridge trails overlooking Pawna Lake with timed "
            "checkpoints, trail pacers, and breathtaking morning views."
        ),
        "terms_and_conditions": "Trail shoes recommended. Carry at least 500ml reusable water flask.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Craft Pour-Over & Sourdough Tasting Morning",
        "category": "food",
        "host": "Kochi Slow Bake & Malabar Roasters",
        "date": date(2028, 4, 22),
        "time": time(9, 0),
        "end_time": time(14, 0),
        "registration_deadline": date(2028, 4, 21),
        "location": "David Hall Art Cafe Garden, Fort Kochi",
        "latitude": Decimal("9.967900"),
        "longitude": Decimal("76.242100"),
        "capacity": 110,
        "price": Decimal("549.00"),
        "banner": "event_banners/barista_craft_cupping.jpg",
        "special_attractions": "Chemex & V60 flight, wild-fermented sourdough loaves, cultured butter bar",
        "description": (
            "Spend a relaxed tropical morning tasting freshly milled sourdough tartines paired with "
            "precision Chemex pour-overs sourced from high-altitude Wayanad estates."
        ),
        "terms_and_conditions": "Vegetarian and vegan bread pairings available on request.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "UI Systems & Design Engineering Masterclass",
        "category": "education",
        "host": "PixelCraft India & Design Ops Guild",
        "date": date(2028, 5, 13),
        "time": time(10, 0),
        "end_time": time(17, 0),
        "registration_deadline": date(2028, 5, 11),
        "location": "WeWork Krishe Emerald, Kondapur, Hyderabad",
        "latitude": Decimal("17.458900"),
        "longitude": Decimal("78.370200"),
        "capacity": 130,
        "price": Decimal("849.00"),
        "banner": "event_banners/strategy_sprint_lab.jpg",
        "special_attractions": "Interactive CSS architecture clinic, accessibility audit lab, Figma tokens kit",
        "description": (
            "Learn how top product teams bridge Figma design tokens with production React and Django "
            "component libraries without sacrificing performance or accessibility."
        ),
        "terms_and_conditions": "Laptop with modern code editor and Figma access recommended.",
    },
    {
        "organizer_username": "prana_heritage",
        "title": "National Aquatics & Butterfly Stroke Open",
        "category": "sports",
        "host": "Karnataka Swimming Association & Prana Athletics",
        "date": date(2028, 6, 3),
        "time": time(7, 30),
        "end_time": time(16, 0),
        "registration_deadline": date(2028, 5, 31),
        "location": "Basavanagudi Aquatic Centre, Bengaluru",
        "latitude": Decimal("12.942200"),
        "longitude": Decimal("77.571400"),
        "capacity": 260,
        "price": Decimal("450.00"),
        "banner": "event_banners/aquatics_swim_meet.jpg",
        "special_attractions": "Olympic 50m pool heats, electronic touchpads, spectator gallery access",
        "description": (
            "Regional open swimming championship featuring 50m/100m freestyle, butterfly, and medley "
            "relays for age-group athletes and masters swimmers."
        ),
        "terms_and_conditions": "FINA-compliant swimwear required for competitors; spectator pass covers full-day gallery entry.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Acoustic Unplugged Terrace Showcase",
        "category": "music",
        "host": "North Notes Ensemble & Indie Voices",
        "date": date(2028, 6, 24),
        "time": time(18, 30),
        "end_time": time(22, 0),
        "registration_deadline": date(2028, 6, 23),
        "location": "Tagore Theatre Amphitheatre, Sector 18, Chandigarh",
        "latitude": Decimal("30.742100"),
        "longitude": Decimal("76.780500"),
        "capacity": 240,
        "price": Decimal("649.00"),
        "banner": "event_banners/indie_music_vinyl.jpg",
        "special_attractions": "Punjabi folk-indie fusion, live vinyl scratching, evening chai counter",
        "description": (
            "An atmospheric summer night celebrating stripped-back acoustic arrangements, cello harmonies, "
            "and contemporary Punjabi-Hindi indie ballads."
        ),
        "terms_and_conditions": "Gates open at 6:00 PM. Seating allocated first-come within booked section.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "Rust, WebAssembly & Systems Hackathon",
        "category": "tech",
        "host": "Pune Systems & Compilers Group",
        "date": date(2028, 7, 15),
        "time": time(9, 0),
        "end_time": time(20, 30),
        "registration_deadline": date(2028, 7, 13),
        "location": "COEP Technological University Auditorium, Pune",
        "latitude": Decimal("18.529300"),
        "longitude": Decimal("73.856500"),
        "capacity": 180,
        "price": Decimal("0.00"),
        "banner": "event_banners/product_design_bootcamp.jpg",
        "special_attractions": "Free registration, Wasm browser benchmarks, compiler mentor office hours",
        "description": (
            "A focused single-day systems hackathon building high-performance browser engines, CLI tools, "
            "and edge workers in Rust and WebAssembly."
        ),
        "terms_and_conditions": "Open to students and industry engineers. Teams of 1 to 3 developers.",
    },

    # =========================================================
    # PAGE 5 (Aug 2028 – Dec 2028)
    # =========================================================
    {
        "organizer_username": "prana_heritage",
        "title": "Curator's Oil Painting & Gallery Walkthrough",
        "category": "art",
        "host": "Jehangir Terrace Curatorial Circle",
        "date": date(2028, 8, 12),
        "time": time(11, 0),
        "end_time": time(18, 30),
        "registration_deadline": date(2028, 8, 11),
        "location": "Kala Ghoda Art Precinct, Fort, Mumbai",
        "latitude": Decimal("18.928100"),
        "longitude": Decimal("72.832100"),
        "capacity": 150,
        "price": Decimal("399.00"),
        "banner": "event_banners/museum_painting_showcase.jpg",
        "special_attractions": "Private viewing of 45 modernist canvases, conservation talk, espresso lounge",
        "description": (
            "Experience a calm curator-led tour through heritage galleries showcasing post-independence "
            "figurative and abstract oil paintings alongside restoration specialists."
        ),
        "terms_and_conditions": "Small backpacks only; large bags must be checked at gallery cloakroom.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "Product Strategy & Zero-to-One Workshop",
        "category": "education",
        "host": "Delhi Product Leaders Forum",
        "date": date(2028, 9, 9),
        "time": time(10, 0),
        "end_time": time(17, 0),
        "registration_deadline": date(2028, 9, 7),
        "location": "India Habitat Centre, Lodhi Road, New Delhi",
        "latitude": Decimal("28.589600"),
        "longitude": Decimal("77.224900"),
        "capacity": 160,
        "price": Decimal("999.00"),
        "banner": "event_banners/tech_summit_stage.jpg",
        "special_attractions": "Live PRD teardown, pricing simulation game, networking high tea",
        "description": (
            "Interactive full-day seminar for product managers and indie founders covering user discovery, "
            "retention metrics, monetization experiments, and roadmapping."
        ),
        "terms_and_conditions": "Includes digital templates, case-study pack, and lunch at Habitat.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Coastal Spice & Regional Culinary Pop-Up",
        "category": "food",
        "host": "Goan Heritage Kitchens & Spice Route Chefs",
        "date": date(2028, 9, 30),
        "time": time(16, 30),
        "end_time": time(22, 30),
        "registration_deadline": date(2028, 9, 29),
        "location": "Fontainhas Heritage Square, Panaji, Goa",
        "latitude": Decimal("15.495900"),
        "longitude": Decimal("73.831200"),
        "capacity": 220,
        "price": Decimal("599.00"),
        "banner": "event_banners/artisanal_food_fest.jpg",
        "special_attractions": "Wood-fired seafood & coastal curries, live Konkani brass band, dessert alley",
        "description": (
            "Celebrate post-monsoon coastal flavours along Panaji's colourful heritage quarter with live "
            "cooking stations, spice blends showcase, and acoustic brass music."
        ),
        "terms_and_conditions": "Allergy tags displayed at every stall; gluten-free and vegetarian menus available.",
    },
    {
        "organizer_username": "prana_heritage",
        "title": "Autumn Strength & Mobility Conditioning Camp",
        "category": "health",
        "host": "Coach Vikram Gill & Athletic Lab",
        "date": date(2028, 10, 21),
        "time": time(7, 0),
        "end_time": time(11, 30),
        "registration_deadline": date(2028, 10, 19),
        "location": "Sukhna Lake Sports Arena, Chandigarh",
        "latitude": Decimal("30.742100"),
        "longitude": Decimal("76.818800"),
        "capacity": 120,
        "price": Decimal("499.00"),
        "banner": "event_banners/strength_conditioning_camp.jpg",
        "special_attractions": "Kettlebell & mobility clinics, VO2 recovery drills, high-protein smoothie bar",
        "description": (
            "Hands-on functional fitness and joint-longevity camp led by certified strength coaches, "
            "blending mobility prep, bodyweight mastery, and recovery science."
        ),
        "terms_and_conditions": "Wear athletic trainers; carry personal water bottle and sweat towel.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "Tech Founders Annual Gala & Keynote Forum",
        "category": "other",
        "host": "Nexus Collective & India SaaS Alliance",
        "date": date(2028, 11, 11),
        "time": time(16, 0),
        "end_time": time(22, 0),
        "registration_deadline": date(2028, 11, 9),
        "location": "Sheraton Grand Convention Ballroom, Brigade Gateway, Bengaluru",
        "latitude": Decimal("13.011400"),
        "longitude": Decimal("77.554900"),
        "capacity": 320,
        "price": Decimal("1999.00"),
        "banner": "event_banners/startup_forum_crowd.jpg",
        "special_attractions": "Fireside chats with unicorn CTOs, annual builders awards, gala dinner",
        "description": (
            "Year-end flagship gathering celebrating India's builders, open-source maintainers, and "
            "product startups with inspiring keynotes and formal dinner networking."
        ),
        "terms_and_conditions": "Smart business casual attire. Non-transferable within 12 hours of event start.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Winter Acoustic & Spoken Word Evening",
        "category": "music",
        "host": "Jaipur Folk Notes & Storytelling Circle",
        "date": date(2028, 11, 25),
        "time": time(18, 0),
        "end_time": time(21, 30),
        "registration_deadline": date(2028, 11, 24),
        "location": "Diggi Palace Heritage Courtyard, Jaipur",
        "latitude": Decimal("26.906200"),
        "longitude": Decimal("75.815200"),
        "capacity": 200,
        "price": Decimal("599.00"),
        "banner": "event_banners/guitar_acoustic_session.jpg",
        "special_attractions": "Bonfire acoustic stage, Rajasthani folk fusion, spoken word poetry",
        "description": (
            "Cozy up beside courtyard brass braziers for an enchanting winter evening of indie guitars, "
            "desert folk strings, and Hindi-English storytelling."
        ),
        "terms_and_conditions": "Carry a light shawl or jacket for open-air evening breeze.",
    },
    {
        "organizer_username": "nexustech_india",
        "title": "Deccan Architecture & Robotics Makers Fair",
        "category": "tech",
        "host": "Hyderabad Hardware & Edge AI Makers",
        "date": date(2028, 12, 9),
        "time": time(10, 0),
        "end_time": time(18, 30),
        "registration_deadline": date(2028, 12, 7),
        "location": "Hitex Exhibition Centre, Izzathnagar, Hyderabad",
        "latitude": Decimal("17.470600"),
        "longitude": Decimal("78.374600"),
        "capacity": 350,
        "price": Decimal("699.00"),
        "banner": "event_banners/live_auditorium_keynote.jpg",
        "special_attractions": "Autonomous drone arena, 3D printing pavilions, embedded Linux workshops",
        "description": (
            "A hands-on showcase of physical computing, autonomous robotics, edge AI hardware, and "
            "student maker prototypes from across South India."
        ),
        "terms_and_conditions": "Safety goggles provided at robotics demo zones.",
    },
    {
        "organizer_username": "echolive_events",
        "title": "Year-End Grand Music & Laser Carnival",
        "category": "music",
        "host": "EchoLive All-Stars, Nucleya & Orchestra Fusion",
        "date": date(2028, 12, 23),
        "time": time(18, 30),
        "end_time": time(23, 55),
        "registration_deadline": date(2028, 12, 22),
        "location": "MMRDA Grounds, Bandra Kurla Complex, Mumbai",
        "latitude": Decimal("19.067200"),
        "longitude": Decimal("72.866100"),
        "capacity": 800,
        "price": Decimal("2999.00"),
        "banner": "event_banners/electronic_arena_tour.jpg",
        "special_attractions": "2028 closing concert, synchronized drone & laser finale, gourmet festival village",
        "description": (
            "Close out 2028 in style at EchoLive's flagship open-air arena carnival featuring live indie "
            "bands, electronic headliners, immersive light tunnels, and gourmet food trucks."
        ),
        "terms_and_conditions": "Strict bag check at gates. Valid digital EventHub QR ticket and photo ID required for entry.",
    },
]


class Command(BaseCommand):
    help = "Seeds 40 realistic demo events (Dec 2026 - Dec 2028, 5 pagination pages) across 3 organizers."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Remove previous legacy test events before seeding fresh ones.",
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
            self.style.SUCCESS(
                f"\nDone! Organizers: {len(organizers_map)}, Events created: {created_events}, updated: {updated_events}."
            )
        )
