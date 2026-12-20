COLLEGES = [
    {"name": "KC College", "address": "124 Dinshaw Wachha Rd, Churchgate, Mumbai 400020", "station": "Churchgate", "latitude": 18.9296, "longitude": 72.8271},
    {"name": "Lala Lajpat Rai College", "address": "Lala Lajpatrai Marg, Haji Ali, Mahalaxmi, Mumbai 400034", "station": "Mahalaxmi", "latitude": 18.9827, "longitude": 72.8155},
    {"name": "K.P.B. Hinduja College", "address": "315 New Charni Rd, Girgaon, Mumbai 400004", "station": "Charni Road", "latitude": 18.9535, "longitude": 72.8185},
    {"name": "Jai Hind College", "address": "A-Road, Churchgate, Mumbai 400020", "station": "Churchgate", "latitude": 18.9344, "longitude": 72.8253},
    {"name": "Burhani College", "address": "10 Nesbit Rd, Mazgaon, Mumbai 400010", "station": "Byculla / Dockyard Road", "latitude": 18.9712, "longitude": 72.8384},
    {"name": "St. Xavier's College (Autonomous)", "address": "5 Mahapalika Marg, Dhobi Talao, Fort, Mumbai 400001", "station": "CSMT / Marine Lines", "latitude": 18.9427, "longitude": 72.8313},
    {"name": "Mithibai College", "address": "Bhaktivedanta Swami Marg, Vile Parle (West), Mumbai 400056", "station": "Vile Parle", "latitude": 19.1027, "longitude": 72.8375},
]
GENERAL_COLLEGE = "General / All Colleges"
COLLEGE_NAMES = [college["name"] for college in COLLEGES]
DOCUMENT_SCOPES = [GENERAL_COLLEGE, *COLLEGE_NAMES]
