from datetime import date
import os
import urllib.parse

DOMAIN = "https://rollershutter.htkdecor.com.my"
PHONE_DISPLAY = "017-431 5233"
PHONE_TEL = "0174315233"
WA_NUMBER = "60174315233"
PRICE_FROM = "RM 26.00 / ft²"
BRAND_NAME = "HTK Pintu Shutter"
TODAY_STR = date.today().isoformat()

# 1. Kuala Lumpur & Selangor 全地区列表（共 154 个）
regions_data = [
    # --- Kuala Lumpur (KL) ---
    ("ampang-hilir", "Ampang Hilir"),
    ("bandar-damai-perdana", "Bandar Damai Perdana"),
    ("bandar-menjalara", "Bandar Menjalara"),
    ("bandar-tasik-selatan", "Bandar Tasik Selatan"),
    ("bangsar", "Bangsar"),
    ("bangsar-south", "Bangsar South"),
    ("batu", "Batu"),
    ("brickfields", "Brickfields"),
    ("bukit-bintang", "Bukit Bintang"),
    ("bukit-jalil", "Bukit Jalil"),
    ("bukit-kiara", "Bukit Kiara"),
    ("bukit-ledang", "Bukit Ledang"),
    ("bukit-persekutuan", "Bukit Persekutuan"),
    ("bukit-tunku", "Bukit Tunku"),
    ("chan-sow-lin", "Chan Sow Lin"),
    ("cheras", "Cheras"),
    ("city-centre", "City Centre"),
    ("country-heights-damansara", "Country Heights Damansara"),
    ("damansara", "Damansara"),
    ("damansara-heights", "Damansara Heights"),
    ("desa-pandan", "Desa Pandan"),
    ("desa-parkcity", "Desa ParkCity"),
    ("desa-petaling", "Desa Petaling"),
    ("federal-hill", "Federal Hill"),
    ("jalan-ipoh", "Jalan Ipoh"),
    ("jalan-kuching", "Jalan Kuching"),
    ("jalan-sultan-ismail", "Jalan Sultan Ismail"),
    ("jinjang", "Jinjang"),
    ("kenny-hills", "Kenny Hills"),
    ("kampung-baru", "Kampung Baru"),
    ("kepong", "Kepong"),
    ("keramat", "Keramat"),
    ("kl-city", "KL City"),
    ("kl-eco-city", "KL Eco City"),
    ("kl-sentral", "KL Sentral"),
    ("klcc", "KLCC"),
    ("kuchai-lama", "Kuchai Lama"),
    ("mid-valley-city", "Mid Valley City"),
    ("mont-kiara", "Mont Kiara"),
    ("old-klang-road", "Old Klang Road"),
    ("oug", "OUG"),
    ("pandan-indah", "Pandan Indah"),
    ("pandan-jaya", "Pandan Jaya"),
    ("pandan-perdana", "Pandan Perdana"),
    ("pantai", "Pantai"),
    ("pekan-batu", "Pekan Batu"),
    ("pudu", "Pudu"),
    ("salak-selatan", "Salak Selatan"),
    ("segambut", "Segambut"),
    ("sentul", "Sentul"),
    ("seputeh", "Seputeh"),
    ("serdang", "Serdang"),
    ("setapak", "Setapak"),
    ("setiawangsa", "Setiawangsa"),
    ("solaris-dutamas", "Solaris Dutamas"),
    ("sri-damansara", "Sri Damansara"),
    ("sri-hartamas", "Sri Hartamas"),
    ("sri-petaling", "Sri Petaling"),
    ("sungai-besi", "Sungai Besi"),
    ("sungai-penchala", "Sungai Penchala"),
    ("sunway-spk", "Sunway SPK"),
    ("taman-desa", "Taman Desa"),
    ("taman-duta", "Taman Duta"),
    ("taman-melawati", "Taman Melawati"),
    ("taman-tun-dr-ismail", "Taman Tun Dr Ismail"),
    ("taman-permata", "Taman Permata"),
    ("titiwangsa", "Titiwangsa"),
    ("tpm", "TPM"),
    ("wangsa-maju", "Wangsa Maju"),

    # --- Selangor ---
    ("aman-perdana", "Aman Perdana"),
    ("ampang", "Ampang"),
    ("ara-damansara", "Ara Damansara"),
    ("balakong", "Balakong"),
    ("bandar-botanic", "Bandar Botanic"),
    ("bandar-bukit-tinggi", "Bandar Bukit Tinggi"),
    ("bandar-saujana-putra", "Bandar Saujana Putra"),
    ("bandar-sungai-long", "Bandar Sungai Long"),
    ("bandar-sunway", "Bandar Sunway"),
    ("bangi", "Bangi"),
    ("banting", "Banting"),
    ("batang-kali", "Batang Kali"),
    ("batu-caves", "Batu Caves"),
    ("beranang", "Beranang"),
    ("bestari-jaya-batang-berjuntai", "Bestari Jaya (Batang Berjuntai)"),
    ("bukit-beruntung", "Bukit Beruntung"),
    ("bukit-jelutong", "Bukit Jelutong"),
    ("cyberjaya", "Cyberjaya"),
    ("dengkil", "Dengkil"),
    ("glenmarie", "Glenmarie"),
    ("gombak", "Gombak"),
    ("hulu-langat", "Hulu Langat"),
    ("ijok", "Ijok"),
    ("jenjarom", "Jenjarom"),
    ("jeram", "Jeram"),
    ("kajang", "Kajang"),
    ("kapar", "Kapar"),
    ("kerling", "Kerling"),
    ("klang", "Klang"),
    ("kota-damansara", "Kota Damansara"),
    ("kota-emerald", "Kota Emerald"),
    ("kota-kemuning", "Kota Kemuning"),
    ("kota-warisan", "Kota Warisan"),
    ("kuala-kubu-baru", "Kuala Kubu Baru"),
    ("kuala-selangor", "Kuala Selangor"),
    ("kuang", "Kuang"),
    ("kundang", "Kundang"),
    ("meru", "Meru"),
    ("morib", "Morib"),
    ("mutiara-damansara", "Mutiara Damansara"),
    ("pandamaran", "Pandamaran"),
    ("petaling-jaya", "Petaling Jaya"),
    ("port-klang", "Port Klang"),
    ("puchong", "Puchong"),
    ("pulau-carey", "Pulau Carey"),
    ("pulau-indah", "Pulau Indah"),
    ("pulau-ketam", "Pulau Ketam"),
    ("puncak-alam", "Puncak Alam"),
    ("puncak-jalil", "Puncak Jalil"),
    ("putra-heights", "Putra Heights"),
    ("rasa", "Rasa"),
    ("rawang", "Rawang"),
    ("sabak-bernam", "Sabak Bernam"),
    ("salak-tinggi", "Salak Tinggi"),
    ("saujana-utama", "Saujana Utama"),
    ("sekinchan", "Sekinchan"),
    ("selayang", "Selayang"),
    ("semenyih", "Semenyih"),
    ("sepang", "Sepang"),
    ("serendah", "Serendah"),
    ("seri-kembangan", "Seri Kembangan"),
    ("setia-alam", "Setia Alam"),
    ("setia-eco-park", "Setia Eco Park"),
    ("shah-alam", "Shah Alam"),
    ("sierra-mas", "Sierra Mas"),
    ("ss2", "SS2"),
    ("subang-bestari", "Subang Bestari"),
    ("subang-heights", "Subang Heights"),
    ("subang-jaya", "Subang Jaya"),
    ("subang-perdana", "Subang Perdana"),
    ("sungai-ayer-tawar", "Sungai Ayer Tawar"),
    ("sungai-besar", "Sungai Besar"),
    ("sungai-buloh", "Sungai Buloh"),
    ("sungai-panjang", "Sungai Panjang"),
    ("sungai-pelek", "Sungai Pelek"),
    ("taman-ttdi-jaya", "Taman TTDI Jaya"),
    ("tanjong-duabelas", "Tanjong Duabelas"),
    ("tanjong-karang", "Tanjong Karang"),
    ("tanjong-sepat", "Tanjong Sepat"),
    ("telok-panglima-garang", "Telok Panglima Garang"),
    ("tropicana", "Tropicana"),
    ("ulu-bernam", "Ulu Bernam"),
    ("ulu-klang", "Ulu Klang"),
    ("ulu-yam", "Ulu Yam"),
    ("usj", "USJ"),
    ("usj-heights", "USJ Heights"),
    ("valencia", "Valencia")
]

# 2. 附近地区映射表
nearby_map = {
    "aman-perdana": ["meru", "klang", "setia-alam", "kapar", "bandar-bukit-tinggi", "shah-alam"],
    "ampang-hilir": ["ampang", "klcc", "city-centre", "pandan-indah", "keramat", "titiwangsa"],
    "ampang": ["ampang-hilir", "pandan-indah", "pandan-jaya", "pandan-perdana", "ulu-klang", "cheras"],
    "ara-damansara": ["subang-jaya", "glenmarie", "petaling-jaya", "tropicana", "kota-damansara", "bandar-sunway"],
    "balakong": ["seri-kembangan", "cheras", "kajang", "bandar-sungai-long", "bandar-damai-perdana", "serdang"],
    "bandar-botanic": ["bandar-bukit-tinggi", "klang", "pandamaran", "port-klang", "telok-panglima-garang", "kota-kemuning"],
    "bandar-bukit-tinggi": ["bandar-botanic", "klang", "pandamaran", "port-klang", "telok-panglima-garang", "jenjarom"],
    "bandar-damai-perdana": ["cheras", "balakong", "bandar-sungai-long", "kajang", "seri-kembangan", "desa-petaling"],
    "bandar-menjalara": ["kepong", "sri-damansara", "desa-parkcity", "segambut", "jinjang", "taman-tun-dr-ismail"],
    "bandar-saujana-putra": ["puchong", "putra-heights", "cyberjaya", "jenjarom", "telok-panglima-garang", "sepang"],
    "bandar-sungai-long": ["kajang", "balakong", "cheras", "bandar-damai-perdana", "hulu-langat", "semenyih"],
    "bandar-sunway": ["subang-jaya", "usj", "petaling-jaya", "puchong", "glenmarie", "ss2"],
    "bandar-tasik-selatan": ["sungai-besi", "sri-petaling", "bukit-jalil", "desa-petaling", "cheras", "salak-selatan"],
    "bangi": ["kajang", "putrajaya", "cyberjaya", "seri-kembangan", "semenyih", "sepang"],
    "banting": ["telok-panglima-garang", "jenjarom", "morib", "pulau-carey", "sepang", "dengkil"],
    "bangsar": ["bangsar-south", "kl-sentral", "brickfields", "damansara-heights", "kl-eco-city", "mid-valley-city"],
    "bangsar-south": ["bangsar", "kl-eco-city", "mid-valley-city", "petaling-jaya", "taman-desa", "old-klang-road"],
    "batu-caves": ["selayang", "gombak", "sentul", "jalan-ipoh", "kepong", "ulu-klang"],
    "cheras": ["bandar-damai-perdana", "balakong", "ampang", "pandan-perdana", "pudu", "bandar-tasik-selatan"],
    "cyberjaya": ["putrajaya", "puchong", "dengkil", "bangi", "seri-kembangan", "sepang"],
    "damansara": ["damansara-heights", "kota-damansara", "mutiara-damansara", "tropicana", "petaling-jaya", "sri-hartamas"],
    "damansara-heights": ["bangsar", "sri-hartamas", "mont-kiara", "bukit-tunku", "taman-tun-dr-ismail", "kl-sentral"],
    "desa-parkcity": ["bandar-menjalara", "kepong", "sri-damansara", "segambut", "jinjang", "taman-tun-dr-ismail"],
    "desa-petaling": ["sungai-besi", "sri-petaling", "kuchai-lama", "salak-selatan", "bandar-tasik-selatan", "bukit-jalil"],
    "gombak": ["batu-caves", "selayang", "setapak", "wangsa-maju", "ulu-klang", "taman-melawati"],
    "kajang": ["bangi", "bandar-sungai-long", "balakong", "semenyih", "putrajaya", "hulu-langat"],
    "kepong": ["bandar-menjalara", "sri-damansara", "desa-parkcity", "jinjang", "segambut", "selayang"],
    "klang": ["bandar-bukit-tinggi", "bandar-botanic", "port-klang", "meru", "kapar", "pandamaran"],
    "klcc": ["city-centre", "bukit-bintang", "ampang-hilir", "kampung-baru", "jalan-sultan-ismail", "titiwangsa"],
    "kota-damansara": ["mutiara-damansara", "tropicana", "damansara", "sungai-buloh", "ara-damansara", "petaling-jaya"],
    "kota-kemuning": ["shah-alam", "putra-heights", "puchong", "bandar-botanic", "telok-panglima-garang", "usj"],
    "kuchai-lama": ["old-klang-road", "oug", "sri-petaling", "sungai-besi", "taman-desa", "bukit-jalil"],
    "mont-kiara": ["sri-hartamas", "solaris-dutamas", "segambut", "damansara-heights", "taman-tun-dr-ismail", "bukit-tunku"],
    "mutiara-damansara": ["kota-damansara", "damansara", "tropicana", "petaling-jaya", "sri-hartamas", "bandar-sunway"],
    "petaling-jaya": ["ss2", "damansara", "subang-jaya", "bandar-sunway", "bangsar-south", "taman-tun-dr-ismail"],
    "port-klang": ["klang", "pandamaran", "bandar-bukit-tinggi", "pulau-indah", "bandar-botanic", "kapar"],
    "puchong": ["subang-jaya", "usj", "seri-kembangan", "puncak-jalil", "putra-heights", "cyberjaya"],
    "putrajaya": ["cyberjaya", "bangi", "kajang", "seri-kembangan", "dengkil", "sepang"],
    "rawang": ["kundang", "serendah", "selayang", "batang-kali", "kuang", "kota-emerald"],
    "selayang": ["batu-caves", "kepong", "gombak", "rawang", "jinjang", "sentul"],
    "semenyih": ["kajang", "bangi", "beranang", "bandar-sungai-long", "hulu-langat", "dengkil"],
    "seri-kembangan": ["balakong", "puchong", "puncak-jalil", "bukit-jalil", "serdang", "cyberjaya"],
    "setia-alam": ["shah-alam", "meru", "aman-perdana", "klang", "bukit-jelutong", "setia-eco-park"],
    "shah-alam": ["glenmarie", "subang-jaya", "kota-kemuning", "setia-alam", "bukit-jelutong", "klang"],
    "sri-hartamas": ["mont-kiara", "solaris-dutamas", "damansara-heights", "taman-tun-dr-ismail", "segambut", "bukit-tunku"],
    "sri-petaling": ["bukit-jalil", "sungai-besi", "kuchai-lama", "oug", "desa-petaling", "seri-kembangan"],
    "subang-bestari": ["subang-perdana", "sungai-buloh", "kota-damansara", "ara-damansara", "bukit-jelutong", "subang-jaya"],
    "subang-heights": ["subang-jaya", "usj", "usj-heights", "putra-heights", "shah-alam", "glenmarie"],
    "subang-jaya": ["usj", "bandar-sunway", "puchong", "glenmarie", "petaling-jaya", "shah-alam"],
    "subang-perdana": ["subang-bestari", "ara-damansara", "glenmarie", "bukit-jelutong", "sungai-buloh", "subang-jaya"],
    "sungai-besi": ["sri-petaling", "desa-petaling", "bandar-tasik-selatan", "kuchai-lama", "bukit-jalil", "salak-selatan"],
    "sungai-buloh": ["kota-damansara", "kuang", "kundang", "valencia", "sierra-mas", "subang-bestari"],
    "taman-tun-dr-ismail": ["damansara", "damansara-heights", "mont-kiara", "sri-hartamas", "petaling-jaya", "bandar-menjalara"],
    "usj": ["subang-jaya", "bandar-sunway", "puchong", "putra-heights", "shah-alam", "glenmarie"],
    "usj-heights": ["usj", "subang-heights", "subang-jaya", "putra-heights", "shah-alam", "puchong"],
    "wangsa-maju": ["setapak", "setiawangsa", "keramat", "taman-melawati", "ulu-klang", "gombak"],
}

# 3. 著名 Mall 与周边地标映射
landmarks_map = {
    "ampang": ["Ampang Point", "Great Eastern Mall"],
    "ampang-hilir": ["Great Eastern Mall", "KLCC"],
    "ara-damansara": ["Citta Mall", "Oasis Square"],
    "balakong": ["AEON Mall Cheras Selatan", "The Mines"],
    "bandar-botanic": ["AEON Mall Bukit Tinggi", "GM Klang"],
    "bandar-bukit-tinggi": ["AEON Mall Bukit Tinggi", "GM Klang"],
    "bandar-menjalara": ["The Waterfront @ ParkCity", "Lotus's Kepong"],
    "bandar-sunway": ["Sunway Pyramid", "Sunway Geo Avenue"],
    "bangi": ["EVO Mall", "Bangi Gateway"],
    "bangsar": ["Bangsar Village", "Mid Valley Megamall"],
    "bangsar-south": ["Nexus Bangsar South", "KL Gateway Mall"],
    "batu-caves": ["Lotus's Selayang", "Batu Caves commercial area"],
    "bukit-bintang": ["Pavilion KL", "Berjaya Times Square"],
    "bukit-jalil": ["Pavilion Bukit Jalil", "Aurora Place"],
    "cheras": ["Cheras LeisureMall", "EkoCheras Mall"],
    "city-centre": ["Suria KLCC", "Pavilion KL"],
    "cyberjaya": ["DPULZE Shopping Centre", "Shaftsbury Square"],
    "damansara-heights": ["DC Mall", "Bangsar"],
    "desa-parkcity": ["The Waterfront @ ParkCity", "Plaza Arkadia"],
    "desa-petaling": ["Lotus's Desa Petaling", "Sri Petaling"],
    "gombak": ["M3 Mall", "Setapak Central"],
    "kajang": ["Metro Point Complex", "Kajang town commercial area"],
    "kepong": ["AEON Metro Prima", "AEON Big Kepong"],
    "kl-city": ["Suria KLCC", "Pavilion KL"],
    "kl-eco-city": ["KL Eco City Mall", "Mid Valley City"],
    "kl-sentral": ["NU Sentral", "Bangsar"],
    "klang": ["AEON Mall Bukit Tinggi", "GM Klang & Klang Parade"],
    "klcc": ["Suria KLCC", "Avenue K"],
    "kota-damansara": ["Sunway Giza Mall", "Strand Mall"],
    "kota-kemuning": ["Gamuda Walk", "AEON Big Bukit Rimau"],
    "kuchai-lama": ["NSK Kuchai Lama", "Mid Valley City"],
    "mid-valley-city": ["Mid Valley Megamall", "The Gardens Mall"],
    "mont-kiara": ["1 Mont Kiara", "Publika Shopping Gallery"],
    "mutiara-damansara": ["The Curve", "IPC Shopping Centre"],
    "petaling-jaya": ["Atria Shopping Gallery", "3 Damansara"],
    "puchong": ["IOI Mall Puchong", "Lotus's Puchong"],
    "rawang": ["AEON Mall Rawang", "Anggun Rawang"],
    "selayang": ["Selayang Mall", "Lotus's Selayang"],
    "semenyih": ["Econsave Semenyih", "Lotus's Semenyih"],
    "seri-kembangan": ["The Mines", "AEON Mall Seri Kembangan"],
    "setapak": ["Setapak Central", "Wangsa Walk Mall"],
    "setia-alam": ["Setia City Mall", "Lotus's Setia Alam"],
    "setiawangsa": ["AEON Mall AU2", "Wangsa Walk Mall"],
    "shah-alam": ["AEON Mall Shah Alam", "SACC Mall"],
    "solaris-dutamas": ["Publika Shopping Gallery", "Solaris Mont Kiara"],
    "sri-damansara": ["Ativo Plaza", "Kepong"],
    "sri-hartamas": ["Hartamas Shopping Centre", "Publika Shopping Gallery"],
    "sri-petaling": ["Endah Parade", "Pavilion Bukit Jalil"],
    "ss2": ["3 Damansara", "SS2 commercial hub"],
    "subang-bestari": ["Star Avenue Lifestyle Mall", "Seksyen U5 commercial hub"],
    "subang-jaya": ["Subang Parade", "Empire Shopping Gallery"],
    "subang-perdana": ["Subang Skypark", "Subang Perdana commercial rows"],
    "sungai-besi": ["The Mines", "Sungai Besi commercial area"],
    "sungai-buloh": ["SB Mall", "Kota Damansara"],
    "taman-tun-dr-ismail": ["1 Utama Shopping Centre", "TTDI commercial hub"],
    "usj": ["Da Men Mall", "The Main Place Mall"],
    "wangsa-maju": ["Wangsa Walk Mall", "AEON Alpha Angle"],
}

# 4. 重点城市高权重 SEO 定制数据（Klang 与 Subang 全系列片区）
SEO_PROFILES = {
    "klang": {
        "title": f"Roller Shutter Klang | Installation, Motor & Urgent Repair (From {PRICE_FROM})",
        "description": f"Trusted roller shutter specialist in Klang, Port Klang, Bukit Tinggi & Meru. New installation from {PRICE_FROM}, broken spring repair & motor upgrade. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Klang",
        "lead": "Fast on-site roller shutter installation, motorized upgrades, and urgent breakdown repairs for commercial shoplots, workshops, and warehouses across <strong>Klang</strong>.",
        "body": (
            "In Klang, shutters operate under heavy daily cycles across bustling retail rows and industrial estates. "
            "Whether your shopfront shutter in Bukit Tinggi is jammed halfway or a warehouse motor near Port Klang or Meru fails to respond, "
            "our technicians inspect springs, tracks, slats, and control units to restore smooth, secure operation."
        ),
        "coverage_title": "Klang Commercial &amp; Industrial Coverage",
        "coverage_items": [
            "<strong>South &amp; North Klang Shoplots:</strong> Bandar Bukit Tinggi, Bandar Botanic, Taman Berkeley, Pekan Klang &amp; Jalan Meru",
            "<strong>Industrial &amp; Port Zones:</strong> Port Klang, Pandamaran, Kapar, Meru &amp; Telok Gong warehouse shutters",
            "<strong>On-Site Repair &amp; Upgrades:</strong> Broken torsion/coil springs, dented slats, misaligned tracks &amp; remote motor conversion"
        ],
        "faqs": [
            (
                "How much does a new roller shutter cost in Klang?",
                f"New roller shutter installation in Klang starts from {PRICE_FROM}, depending on opening width and height, slat thickness, material, and manual or motorized operation."
            ),
            (
                "Can you repair a jammed roller shutter or broken spring in Klang on the same day?",
                "Yes. We prioritize urgent stuck-shutter cases for shoplots, workshops, and factories across Klang, subject to daily technician scheduling."
            ),
            (
                "Do you upgrade manual shopfront shutters to motorized remote control in Klang?",
                "Yes. If your existing shutter curtain and tracks are in good condition, we can fit a suitable roller shutter motor and remote control system."
            )
        ]
    },
    "subang-jaya": {
        "title": f"Roller Shutter Subang Jaya | Shopfront, Motor & Repair (From {PRICE_FROM})",
        "description": f"Professional roller shutter installation (from {PRICE_FROM}), motor servicing & urgent repair in Subang Jaya, SS15, USJ & Bandar Sunway. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Subang Jaya",
        "lead": "Reliable roller shutter installation, quiet automated motors, and fast repair for retail outlets, clinics, offices, and light industrial units in <strong>Subang Jaya</strong>.",
        "body": (
            "Subang Jaya businesses rely on smooth, dependable shutters to open on time and protect storefronts after hours. "
            "From busy commercial rows in SS15 and SS18 to light industrial lots near Subang Hi-Tech and USJ, we handle new installations "
            f"starting from {PRICE_FROM}, slat replacements, spring repairs, and motor troubleshooting."
        ),
        "coverage_title": "Subang Jaya Service Focus",
        "coverage_items": [
            "<strong>Commercial &amp; Retail Rows:</strong> SS12–SS19, Subang Parade vicinity, Taipan &amp; surrounding shoplots",
            "<strong>Light Industrial &amp; Workshops:</strong> Subang industrial zones, service centers &amp; storage units",
            "<strong>Precision Repairs:</strong> Noisy track alignment, worn springs, damaged slats &amp; faulty remote receivers"
        ],
        "faqs": [
            (
                "What roller shutter services do you provide in Subang Jaya?",
                f"We provide new shutter supply and installation from {PRICE_FROM}, motor installation, remote control replacement, spring replacement, and slat/track repairs in Subang Jaya."
            ),
            (
                "How do I get a quick quote for my shop in Subang Jaya?",
                "Send a photo of your shutter and approximate width by height on WhatsApp—we will advise on repair vs. replacement and give an upfront estimate."
            ),
            (
                "Can you fix a roller shutter motor that makes noise or stops halfway?",
                "Yes. We check the motor unit, limit switches, power supply, and shaft alignment on-site to resolve partial opening or stalling issues."
            )
        ]
    },
    "usj": {
        "title": f"Roller Shutter USJ, Subang Jaya | Installation & Repair (From {PRICE_FROM})",
        "description": f"Fast roller shutter repair, motor setup & new installation from {PRICE_FROM} across USJ 1 to USJ 25, Taipan & USJ industrial areas. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in USJ, Subang Jaya",
        "lead": "Prompt on-site shutter repair, motorized conversion, and new roller shutter installation from <strong>RM 26.00 / ft²</strong> across <strong>USJ</strong> commercial and industrial hubs.",
        "body": (
            "Whether you operate a retail shop in USJ Taipan, a restaurant along USJ commercial rows, or a workshop in the USJ industrial park, "
            "a stuck or noisy roller shutter disrupts business. Our team delivers clean installations, durable components, and fast breakdown recovery throughout USJ."
        ),
        "coverage_title": "USJ Commercial &amp; Industrial Coverage",
        "coverage_items": [
            "<strong>USJ Commercial Hubs:</strong> USJ 1–USJ 25 shoplots, Taipan Business Centre &amp; Subang Permai",
            "<strong>USJ Industrial Parks:</strong> Factories, logistics bays &amp; automotive workshops around USJ 1 &amp; USJ 19",
            "<strong>Complete Shutter Care:</strong> New shutter fabrication, spring tensioning, slat replacement &amp; motor upgrades"
        ],
        "faqs": [
            (
                "Do you cover both USJ shoplots and USJ industrial factories?",
                "Yes. We service standard commercial shopfront shutters as well as heavy-duty industrial roller shutters across all USJ zones."
            ),
            (
                "Can you replace only a few bent slats instead of the whole roller shutter?",
                "Yes. When the main barrel, guides, and remaining slats are still solid, targeted slat replacement is a fast and economical fix."
            ),
            (
                "What is your starting rate for new roller shutters in USJ?",
                f"New roller shutter installation in USJ starts from {PRICE_FROM}, varying by dimensions, shutter type, and manual or motorized setup."
            )
        ]
    },
    "subang-bestari": {
        "title": f"Roller Shutter Subang Bestari | Commercial & Industrial (From {PRICE_FROM})",
        "description": f"Roller shutter installation from {PRICE_FROM}, motor servicing & urgent repair in Subang Bestari (Seksyen U5) & Shah Alam U5 industrial hubs. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Subang Bestari",
        "lead": "Dedicated roller shutter installation, motor upgrades, and responsive repair services for shoplots, showrooms, and industrial units in <strong>Subang Bestari</strong>.",
        "body": (
            "Subang Bestari and the surrounding Seksyen U5 corridor house growing commercial rows, warehouses, and light factories. "
            f"We provide straightforward pricing starting from {PRICE_FROM}, heavy-duty shutter components, and dependable on-site repairs."
        ),
        "coverage_title": "Subang Bestari &amp; Seksyen U5 Coverage",
        "coverage_items": [
            "<strong>Commercial &amp; Retail Premises:</strong> Subang Bestari shoplots, clinics, eateries &amp; showrooms",
            "<strong>Seksyen U5 Industrial Lots:</strong> Warehouse loading bays, workshops &amp; light manufacturing units",
            "<strong>Motor &amp; Mechanical Repairs:</strong> Broken springs, jammed curtains, motor replacements &amp; remote programming"
        ],
        "faqs": [
            (
                "Do you service factories and warehouses near Subang Bestari Seksyen U5?",
                "Yes. Our technicians regularly handle commercial shoplots as well as industrial roller shutters across Subang Bestari and Seksyen U5."
            ),
            (
                "How fast can you inspect a faulty shutter in Subang Bestari?",
                "Message us on WhatsApp with a photo of the issue and your location in Subang Bestari for priority scheduling."
            )
        ]
    },
    "subang-perdana": {
        "title": f"Roller Shutter Subang Perdana | Installation & Repair (From {PRICE_FROM})",
        "description": f"Reliable roller shutter installation (from {PRICE_FROM}), motor repair & spring replacement in Subang Perdana & Subang Airport commercial areas. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Subang Perdana",
        "lead": "Professional roller shutter supply, automated motor installation, and fast breakdown repairs for commercial and industrial properties in <strong>Subang Perdana</strong>.",
        "body": (
            "Serving commercial shoplots, service businesses, and nearby industrial lots around Subang Perdana, "
            f"HTK Pintu Shutter offers clear starting rates from {PRICE_FROM} and practical, long-lasting repairs."
        ),
        "coverage_title": "Subang Perdana Service Coverage",
        "coverage_items": [
            "<strong>Local Commercial Rows:</strong> Subang Perdana shopfronts, F&amp;B outlets &amp; retail units",
            "<strong>Nearby Industrial &amp; Aviation Corridor:</strong> Workshops, storage facilities &amp; commercial lots near Subang",
            "<strong>Fast Troubleshooting:</strong> Stuck shutters, snapped springs, damaged slats &amp; remote control issues"
        ],
        "faqs": [
            (
                "Can you repair a roller shutter that will not open or close in Subang Perdana?",
                "Yes. Send a quick photo or video via WhatsApp so we can diagnose whether it is a spring, track, or motor fault."
            ),
            (
                "How much is a new roller shutter in Subang Perdana?",
                f"Installation starts from {PRICE_FROM}, depending on size, material specification, and motor requirements."
            )
        ]
    }
}

# 5. 通用地区差异化文案与默认 FAQ（用于其余 149 个地区，避免全站千篇一律）
AREA_ANGLES = [
    (
        "commercial",
        "Whether you run a retail shoplot, F&amp;B outlet, or showroom in {area_name}, a jammed or faulty roller shutter disrupts daily operations. We handle new installations, spring/slat repairs, and motor upgrades cleanly and promptly."
    ),
    (
        "industrial",
        "Warehouses, workshops, and industrial lots around {area_name} rely on durable shutters and smooth motor operation. Our technicians inspect alignment, springs, tracks, and control units to get heavy shutters moving reliably again."
    ),
    (
        "mixed",
        "From shopfronts and garages to commercial units in {area_name}, we provide straightforward pricing starting from {price_from}, urgent breakdown repairs, and reliable automated shutter motor solutions across Selangor &amp; KL."
    )
]

region_lookup = {slug: name for slug, name in regions_data}


def get_area_body_copy(slug, area_name):
    if slug in SEO_PROFILES:
        return SEO_PROFILES[slug]["body"]
    idx = sum(ord(ch) for ch in slug) % len(AREA_ANGLES)
    _, template_str = AREA_ANGLES[idx]
    return template_str.format(area_name=area_name, price_from=PRICE_FROM)


def get_area_faqs(slug, area_name):
    if slug in SEO_PROFILES:
        return SEO_PROFILES[slug]["faqs"]
    return [
        (
            f"How much does roller shutter installation cost in {area_name}?",
            f"New roller shutter installation in {area_name} starts from {PRICE_FROM}, depending on width, height, material, and manual or motorized operation."
        ),
        (
            f"Do you handle urgent roller shutter repairs in {area_name}?",
            f"Yes. We repair jammed shutters, broken springs, damaged slats, and faulty motors across {area_name} and nearby Selangor & KL areas."
        ),
        (
            f"How can I get a fast quote in {area_name}?",
            f"Send a photo of your shutter or approximate width by height on WhatsApp ({PHONE_DISPLAY}) for a quick quote."
        )
    ]


def build_faq_section_and_schema(faqs, area_name):
    faq_items_html = []
    faq_schema_entities = []
    for idx, (q, a) in enumerate(faqs):
        collapse_id = f"faqCollapse{idx}"
        expanded = "true" if idx == 0 else "false"
        btn_class = "accordion-button fw-semibold" if idx == 0 else "accordion-button collapsed fw-semibold"
        body_class = "accordion-collapse collapse show" if idx == 0 else "accordion-collapse collapse"
        faq_items_html.append(f"""
        <div class="accordion-item border rounded-3 mb-2 overflow-hidden">
            <h3 class="accordion-header">
                <button class="{btn_class}" type="button" data-bs-toggle="collapse" data-bs-target="#{collapse_id}" aria-expanded="{expanded}">
                    {q}
                </button>
            </h3>
            <div id="{collapse_id}" class="{body_class}" data-bs-parent="#localFaqAccordion">
                <div class="accordion-body text-secondary small">
                    {a}
                </div>
            </div>
        </div>""")

        faq_schema_entities.append(
            f'          {{\n'
            f'            "@type": "Question",\n'
            f'            "name": "{json_escape(q)}",\n'
            f'            "acceptedAnswer": {{\n'
            f'              "@type": "Answer",\n'
            f'              "text": "{json_escape(a)}"\n'
            f'            }}\n'
            f'          }}'
        )

    faq_html = f"""
        <section class="py-5 bg-white border-top">
            <div class="container">
                <div class="row justify-content-center">
                    <div class="col-lg-8">
                        <h2 class="h4 fw-bold text-center mb-4">Roller Shutter FAQs in {area_name}</h2>
                        <div class="accordion" id="localFaqAccordion">
                            {''.join(faq_items_html)}
                        </div>
                    </div>
                </div>
            </div>
        </section>"""

    faq_schema = (
        f',\n      {{\n'
        f'        "@context": "https://schema.org",\n'
        f'        "@type": "FAQPage",\n'
        f'        "mainEntity": [\n'
        + ",\n".join(faq_schema_entities) + "\n"
        f'        ]\n'
        f'      }}'
    )
    return faq_html, faq_schema


def build_local_coverage_html(slug):
    if slug not in SEO_PROFILES:
        return ""
    profile = SEO_PROFILES[slug]
    items = "\n".join(
        f'<li class="mb-2"><i class="fas fa-map-pin text-warning me-2"></i>{item}</li>'
        for item in profile["coverage_items"]
    )
    return f"""
                    <div class="p-4 bg-light rounded-4 border mb-4">
                        <h3 class="h6 fw-bold text-dark mb-3"><i class="fas fa-building text-warning me-2"></i>{profile["coverage_title"]}</h3>
                        <ul class="list-unstyled mb-0 small text-secondary">
                            {items}
                        </ul>
                    </div>"""


def build_landmarks_html(slug, area_name):
    if slug in landmarks_map:
        places_str = " &amp; ".join(landmarks_map[slug])
        text = f"Convenient coverage near <strong>{places_str}</strong> and surrounding shoplots &amp; commercial rows in {area_name}."
    else:
        near_names = [
            region_lookup[s]
            for s in nearby_map.get(slug, [])
            if s in region_lookup
        ][:2]
        if near_names:
            near_str = " &amp; ".join(near_names)
            text = f"Serving commercial shoplots, workshops, and properties across {area_name}, with easy access toward <strong>{near_str}</strong>."
        else:
            text = f"Serving commercial shoplots, workshops, and properties across {area_name} and nearby Selangor &amp; KL hubs."

    return (
        f'<div class="p-3 bg-light rounded-3 border mb-4 small text-secondary">'
        f'<i class="fas fa-shopping-bag text-warning me-2"></i><strong>Nearby Landmarks &amp; Malls:</strong> {text}'
        f'</div>'
    )


def build_nearby_html(current_slug, max_items=6):
    selected_slugs = []
    for candidate in nearby_map.get(current_slug, []):
        if candidate != current_slug and candidate in region_lookup and candidate not in selected_slugs:
            selected_slugs.append(candidate)
        if len(selected_slugs) == max_items:
            break

    if len(selected_slugs) < max_items:
        all_slugs = [s for s, _ in regions_data if s != current_slug]
        start_idx = next((i for i, (s, _) in enumerate(regions_data) if s == current_slug), 0)
        ordered = all_slugs[start_idx:] + all_slugs[:start_idx]
        for s in ordered:
            if s not in selected_slugs:
                selected_slugs.append(s)
            if len(selected_slugs) == max_items:
                break

    cards = [
        f'    <div class="col"><a href="{DOMAIN}/{s}/" class="btn btn-sm btn-outline-secondary w-100 text-truncate">{region_lookup[s]}</a></div>'
        for s in selected_slugs
    ]
    return "\n".join(cards), len(selected_slugs)


def json_escape(text):
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


# 生成根目录 favicon.svg
FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="20" fill="#d97706"/>
  <text x="50%" y="54%" font-family="Arial, sans-serif" font-size="56" font-weight="bold" fill="white" text-anchor="middle" dominant-baseline="middle">H</text>
</svg>
"""
with open("favicon.svg", "w", encoding="utf-8") as f:
    f.write(FAVICON_SVG)

# 6. 通用页面模板
PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{description}">
    <link rel="canonical" href="{canonical_url}" />

    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:url" content="{canonical_url}">
    <meta property="og:type" content="website">

    <link rel="icon" href="{domain}/favicon.svg" type="image/svg+xml">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

    <script type="application/ld+json">
    [
      {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{
            "@type": "ListItem",
            "position": 1,
            "name": "Home",
            "item": "{domain}/"
          }}{breadcrumb_second}
        ]
      }},
      {{
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "{brand_name} - {area_name}",
        "telephone": "+{wa_number}",
        "priceRange": "From {price_from}",
        "areaServed": "{area_name}, Selangor & Kuala Lumpur",
        "address": {{
          "@type": "PostalAddress",
          "addressLocality": "{area_name}",
          "addressRegion": "Selangor & Kuala Lumpur",
          "addressCountry": "MY"
        }},
        "url": "{canonical_url}"
      }}{faq_schema}
    ]
    </script>

    <style>
        :root {{ --primary-color: #d97706; --primary-hover: #b45309; --dark-color: #1e293b; }}
        body {{ font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; background-color: #f8fafc; color: #334155; padding-bottom: 70px; }}
        @media (min-width: 768px) {{ body {{ padding-bottom: 0; }} }}
        .top-bar {{ background-color: #0f172a; color: #94a3b8; font-size: 0.875rem; }}
        .hero-section {{ background: linear-gradient(rgba(15, 23, 42, 0.86), rgba(15, 23, 42, 0.86)), url('{img_prefix}photo1.jpg'); background-size: cover; background-position: center; color: white; padding: 85px 0; }}
        .hero-badge {{ background-color: rgba(217, 119, 6, 0.2); color: #fbbf24; border: 1px solid rgba(251, 191, 36, 0.3); border-radius: 50px; padding: 6px 16px; font-size: 0.875rem; font-weight: 600; display: inline-block; }}
        .btn-whatsapp {{ background-color: #25D366; color: white; font-weight: 700; border-radius: 50px; padding: 12px 30px; box-shadow: 0 4px 14px rgba(37, 211, 102, 0.4); transition: all 0.2s ease; }}
        .btn-whatsapp:hover {{ background-color: #1da851; color: white; transform: translateY(-2px); }}
        .btn-phone {{ background-color: var(--primary-color); color: white; font-weight: 700; border-radius: 50px; padding: 12px 30px; box-shadow: 0 4px 14px rgba(217, 119, 6, 0.4); transition: all 0.2s ease; }}
        .btn-phone:hover {{ background-color: var(--primary-hover); color: white; transform: translateY(-2px); }}
        .accordion-button:not(.collapsed) {{ background-color: #fffbeb; color: #92400e; box-shadow: none; }}
        .mobile-bottom-bar {{ position: fixed; bottom: 0; left: 0; right: 0; z-index: 9999; background: #ffffff; border-top: 1px solid #e2e8f0; padding: 10px 15px; box-shadow: 0 -4px 12px rgba(0,0,0,0.1); }}
    </style>
</head>
<body>
    <div class="top-bar py-2 px-3 d-none d-md-block">
        <div class="container d-flex justify-content-between align-items-center">
            <span><i class="fas fa-map-marker-alt text-warning me-2"></i>Serving {area_name}, Selangor &amp; Kuala Lumpur</span>
            <span><i class="fas fa-phone-alt text-warning me-2"></i> Call Direct: <a href="tel:{phone_tel}" class="text-white text-decoration-none fw-bold">{phone_display}</a></span>
        </div>
    </div>

    <nav class="navbar navbar-expand-lg navbar-light bg-white shadow-sm py-3 sticky-top">
        <div class="container">
            <a class="navbar-brand fw-bold text-dark" href="{domain}/">
                <i class="fas fa-store text-warning me-2"></i> {brand_name} | {area_name}
            </a>
            <div>
                <a href="{domain}/" class="btn btn-outline-secondary btn-sm rounded-pill px-3 me-2">Home</a>
                <a href="https://wa.me/{wa_number}?text={wa_text}" class="btn btn-success btn-sm rounded-pill px-3"><i class="fab fa-whatsapp me-1"></i> WhatsApp</a>
            </div>
        </div>
    </nav>

    <header class="hero-section text-center">
        <div class="container">
            <span class="hero-badge mb-3"><i class="fas fa-map-marker-alt me-1"></i> {area_name} Specialist</span>
            <h1 class="display-5 fw-bold mb-3">{h1_text}</h1>
            <div class="mb-3"><span class="badge bg-warning text-dark fs-6 px-3 py-2 rounded-pill fw-bold"><i class="fas fa-tag me-1"></i> Installation Rate from {price_from}</span></div>
            <p class="lead col-lg-8 mx-auto mb-4 text-light">{hero_lead}</p>
            <div class="d-flex justify-content-center gap-3 flex-wrap">
                <a href="https://wa.me/{wa_number}?text={wa_text}" class="btn btn-whatsapp btn-lg">
                    <i class="fab fa-whatsapp me-2"></i> WhatsApp for Fast Quote
                </a>
                <a href="tel:{phone_tel}" class="btn btn-phone btn-lg">
                    <i class="fas fa-phone-alt me-2"></i> Call: {phone_display}
                </a>
            </div>
        </div>
    </header>

    <main class="py-5">
        <div class="container">
            <div class="row align-items-start g-5">
                <div class="col-lg-6">
                    <div class="row g-3 mb-4">
                        <div class="col-6">
                            <img src="{img_prefix}photo1.jpg" loading="lazy" alt="Roller Shutter Installation in {area_name}" class="img-fluid rounded-3 shadow-sm" style="height: 180px; object-fit: cover; width: 100%;">
                        </div>
                        <div class="col-6">
                            <img src="{img_prefix}photo2.jpg" loading="lazy" alt="Automated Roller Shutter Repair Service in {area_name}" class="img-fluid rounded-3 shadow-sm" style="height: 180px; object-fit: cover; width: 100%;">
                        </div>
                    </div>

                    <h2 class="fw-bold mb-3">Reliable Shutter Services in {area_name}</h2>
                    <p class="mb-4">{area_body_copy}</p>

                    <div class="p-4 bg-white rounded-4 shadow-sm border-start border-warning border-4 mb-4">
                        <h3 class="h6 fw-bold mb-2 text-dark"><i class="fas fa-tools text-warning me-2"></i>Our Shutter Solutions in {area_name}:</h3>
                        <ul class="list-unstyled mb-0 text-secondary">
                            <li class="mb-2"><i class="fas fa-check text-warning me-2"></i> Heavy-Duty Industrial &amp; Commercial Roller Shutters</li>
                            <li class="mb-2"><i class="fas fa-check text-warning me-2"></i> Urgent Roller Shutter Repair, Spring &amp; Slat Replacement</li>
                            <li class="mb-2"><i class="fas fa-check text-warning me-2"></i> Automated Motor &amp; Remote Control Setup</li>
                            <li class="mb-0"><i class="fas fa-check text-warning me-2"></i> New Roller Shutter Supply &amp; Install (From {price_from})</li>
                        </ul>
                    </div>

                    {local_coverage_html}
                    {landmarks_html}
                </div>

                <div class="col-lg-6">
                    <div class="bg-white p-4 p-md-5 rounded-4 shadow-sm border text-center mb-4">
                        <span class="badge bg-warning text-dark fw-bold mb-2 px-3 py-2 rounded-pill">Fast On-Site Response</span>
                        <h3 class="fw-bold mb-3">Get a Quote or Fix in {area_name}</h3>
                        <p class="text-muted mb-3">Snap a photo of your shutter or share approximate width &times; height on WhatsApp—no complicated steps.</p>
                        <div class="text-start bg-light rounded-3 p-3 mb-4 small text-secondary">
                            <div class="mb-1"><i class="fas fa-check-circle text-success me-2"></i><strong>New Installation:</strong> Share rough size &amp; location</div>
                            <div class="mb-1"><i class="fas fa-check-circle text-success me-2"></i><strong>Jammed / Broken Spring:</strong> Snap a photo of the shutter</div>
                            <div><i class="fas fa-check-circle text-success me-2"></i><strong>Motor / Remote Issue:</strong> Tell us what happened</div>
                        </div>
                        <a href="https://wa.me/{wa_number}?text={wa_text}" class="btn btn-whatsapp btn-lg w-100 mb-3">
                            <i class="fab fa-whatsapp me-2"></i> Send Photo / Quote on WhatsApp
                        </a>
                        <a href="tel:{phone_tel}" class="btn btn-outline-dark btn-lg w-100 rounded-pill">
                            <i class="fas fa-phone-alt me-2"></i> Call {phone_display}
                        </a>
                    </div>

                    <div class="bg-white p-4 rounded-4 shadow-sm border">
                        <h3 class="h6 fw-bold text-dark mb-3"><i class="fas fa-wrench text-warning me-2"></i>Common Shutter Issues We Fix in {area_name}</h3>
                        <div class="row g-2 small text-secondary">
                            <div class="col-6"><i class="fas fa-angle-right text-warning me-1"></i> Shutter jammed halfway</div>
                            <div class="col-6"><i class="fas fa-angle-right text-warning me-1"></i> Snapped torsion / coil spring</div>
                            <div class="col-6"><i class="fas fa-angle-right text-warning me-1"></i> Motor / remote not working</div>
                            <div class="col-6"><i class="fas fa-angle-right text-warning me-1"></i> Dented or off-track slats</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        {faq_html}

        <section class="py-5 bg-light border-top">
            <div class="container text-center">
                <h4 class="fw-bold mb-3 text-dark"><i class="fas fa-map-marked-alt text-warning me-2"></i>{areas_heading}</h4>
                <p class="text-muted small mb-4">{areas_desc}</p>
                {areas_block}
            </div>
        </section>
    </main>

    <footer class="bg-dark text-white py-4 text-center small">
        <div class="container">
            <p class="mb-1 text-light">Hotline: <a href="tel:{phone_tel}" class="text-warning text-decoration-none fw-bold">{phone_display}</a></p>
            <p class="mb-0 text-light opacity-75">&copy; 2026 {brand_name}. {area_name} Roller Shutter Specialist.</p>
        </div>
    </footer>

    <div class="mobile-bottom-bar d-md-none">
        <div class="row g-2">
            <div class="col-6">
                <a href="tel:{phone_tel}" class="btn btn-dark w-100 rounded-pill fw-bold py-2"><i class="fas fa-phone-alt me-1 text-warning"></i> Call Now</a>
            </div>
            <div class="col-6">
                <a href="https://wa.me/{wa_number}?text={wa_text}" class="btn btn-success w-100 rounded-pill fw-bold py-2"><i class="fab fa-whatsapp me-1"></i> WhatsApp</a>
            </div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
"""

# 7. 主页地区矩阵与主页生成
all_areas_html_list = [
    f'    <div class="col"><a href="{DOMAIN}/{s}/" class="btn btn-sm btn-outline-secondary w-100 text-truncate">{n}</a></div>'
    for s, n in regions_data
]
combined_all_areas_html = "\n".join(all_areas_html_list)
total_areas = len(regions_data)

home_areas_block = f"""<button class="btn btn-warning fw-bold text-dark rounded-pill px-4" type="button" data-bs-toggle="collapse" data-bs-target="#allServicedAreas" aria-expanded="false" aria-controls="allServicedAreas">
                    Show All Serviced Areas ({total_areas})
                </button>
                <div class="collapse mt-4" id="allServicedAreas">
                    <div class="row row-cols-2 row-cols-md-3 row-cols-lg-3 g-2 justify-content-center">
                        {combined_all_areas_html}
                    </div>
                </div>"""

home_faqs = [
    (
        "How much does roller shutter installation cost in Selangor & KL?",
        f"New roller shutter installation starts from {PRICE_FROM}, depending on dimensions, shutter material, and manual or motorized setup."
    ),
    (
        "Which areas in Selangor and Kuala Lumpur do you cover?",
        "We cover Klang, Subang Jaya, USJ, Shah Alam, Petaling Jaya, Puchong, Cheras, Kepong, Kajang, and over 150 districts across Klang Valley."
    ),
    (
        "Can you repair a jammed roller shutter or broken motor?",
        "Yes. Send a photo of your shutter on WhatsApp for a quick assessment and on-site repair booking."
    )
]
home_faq_html, home_faq_schema = build_faq_section_and_schema(home_faqs, "Selangor & KL")

home_wa_text = urllib.parse.quote(
    f"Hi {BRAND_NAME}, I need roller shutter service in Selangor / KL (Quote / Repair / Motor)."
)
home_html = PAGE_TEMPLATE.format(
    domain=DOMAIN,
    brand_name=BRAND_NAME,
    phone_display=PHONE_DISPLAY,
    phone_tel=PHONE_TEL,
    wa_number=WA_NUMBER,
    price_from=PRICE_FROM,
    title=f"Roller Shutter Installation & Repair Selangor & KL | From {PRICE_FROM}",
    description=f"Professional roller shutter installation (from {PRICE_FROM}), urgent repair & automated motor services across Selangor & Kuala Lumpur. Call {PHONE_DISPLAY}.",
    canonical_url=f"{DOMAIN}/",
    breadcrumb_second="",
    faq_schema=home_faq_schema,
    area_name="Selangor & KL",
    h1_text="Roller Shutter Installation &amp; Repair in Selangor &amp; KL",
    hero_lead="Professional roller shutter installation, automated motor upgrades, and urgent breakdown repair for commercial shoplots, factories, and properties across <strong>Selangor &amp; Kuala Lumpur</strong>.",
    img_prefix="",
    wa_text=home_wa_text,
    area_body_copy=f"Whether you run commercial shoplots, warehouses, or industrial units across Selangor &amp; KL, we provide installation starting from {PRICE_FROM}, urgent repairs, and motor servicing.",
    local_coverage_html="",
    landmarks_html="",
    faq_html=home_faq_html,
    areas_heading="Serviced Areas in Selangor &amp; Kuala Lumpur",
    areas_desc="We provide professional roller shutter installation and urgent repair across all major districts and industrial parks in Klang Valley:",
    areas_block=home_areas_block
)
with open("index.html", "w", encoding="utf-8") as f:
    f.write(home_html)

# 8. 生成 154 个地区子页 + Sitemap + Robots
sitemap_urls = [f"  <url><loc>{DOMAIN}/</loc><lastmod>{TODAY_STR}</lastmod></url>"]

for slug, area_name in regions_data:
    os.makedirs(slug, exist_ok=True)
    page_url = f"{DOMAIN}/{slug}/"
    safe_area_json = json_escape(area_name)
    breadcrumb_second = (
        f',\n          {{\n'
        f'            "@type": "ListItem",\n'
        f'            "position": 2,\n'
        f'            "name": "{safe_area_json}",\n'
        f'            "item": "{page_url}"\n'
        f'          }}'
    )

    profile = SEO_PROFILES.get(slug)
    page_title = profile["title"] if profile else f"Roller Shutter {area_name} | Installation & Repair (From {PRICE_FROM})"
    page_desc = profile["description"] if profile else f"Roller shutter installation (from {PRICE_FROM}), urgent repair & automated motor service in {area_name}, Selangor & KL. Call or WhatsApp {PHONE_DISPLAY}."
    page_h1 = profile["h1"] if profile else f"Roller Shutter Installation &amp; Repair in {area_name}"
    hero_lead = profile["lead"] if profile else f"Professional roller shutter installation, automated motor repairs, and urgent repair for commercial shoplots, factories, and properties in <strong>{area_name}</strong>."

    faqs = get_area_faqs(slug, area_name)
    faq_html, faq_schema = build_faq_section_and_schema(faqs, area_name)

    wa_text = urllib.parse.quote(
        f"Hi {BRAND_NAME}, I need roller shutter service in {area_name} (Quote / Repair / Motor)."
    )

    nearby_cards_html, _ = build_nearby_html(slug, max_items=6)
    nearby_block = (
        f'<div class="row row-cols-2 row-cols-md-3 row-cols-lg-6 g-2 justify-content-center">\n'
        f'{nearby_cards_html}\n'
        f'                </div>'
    )

    area_html = PAGE_TEMPLATE.format(
        domain=DOMAIN,
        brand_name=BRAND_NAME,
        phone_display=PHONE_DISPLAY,
        phone_tel=PHONE_TEL,
        wa_number=WA_NUMBER,
        price_from=PRICE_FROM,
        title=page_title,
        description=page_desc,
        canonical_url=page_url,
        breadcrumb_second=breadcrumb_second,
        faq_schema=faq_schema,
        area_name=area_name,
        h1_text=page_h1,
        hero_lead=hero_lead,
        img_prefix="../",
        wa_text=wa_text,
        area_body_copy=get_area_body_copy(slug, area_name),
        local_coverage_html=build_local_coverage_html(slug),
        landmarks_html=build_landmarks_html(slug, area_name),
        faq_html=faq_html,
        areas_heading=f"Nearby Areas Around {area_name}",
        areas_desc=f"We also cover neighboring commercial and industrial areas near {area_name}:",
        areas_block=nearby_block
    )

    with open(os.path.join(slug, "index.html"), "w", encoding="utf-8") as f:
        f.write(area_html)

    sitemap_urls.append(f"  <url><loc>{page_url}</loc><lastmod>{TODAY_STR}</lastmod></url>")

# 9. 生成 sitemap.xml 与 robots.txt
sitemap_xml = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(sitemap_urls)
    + "\n</urlset>\n"
)
with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sitemap_xml)

robots_txt = (
    "User-agent: *\n"
    "Allow: /\n\n"
    f"Sitemap: {DOMAIN}/sitemap.xml\n"
)
with open("robots.txt", "w", encoding="utf-8") as f:
    f.write(robots_txt)

print(f"Done! Built index.html, {len(regions_data)} SEO area pages, sitemap.xml, and robots.txt.")
