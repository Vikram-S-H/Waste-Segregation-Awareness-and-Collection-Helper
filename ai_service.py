import re

FAQ_RESPONSES = {
    "pickup": {
        "en": (
            "How to Request Collection: open your dashboard, go to Request Collection (/request), "
            "select waste type and date, add your location, then submit. Collection schedules depend "
            "on waste type and the municipal window."
        ),
        "hi": (
            "कलेक्शन का अनुरोध करने के लिए डैशबोर्ड में Request Collection खोलें, कचरे का प्रकार और तारीख चुनें, "
            "स्थान जोड़ें और सबमिट करें।"
        ),
        "kn": (
            "ಸಂಗ್ರಹವನ್ನು ಕೇಳಲು ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ನಲ್ಲಿ Request Collection ತೆರೆಯಿರಿ, ಕಸದ ಪ್ರಕಾರ ಮತ್ತು ದಿನಾಂಕ ಆರಿಸಿ, "
            "ಸ್ಥಳ ಸೇರಿಸಿ ಮತ್ತು ಸಲ್ಲಿಸಿ."
        ),
    },
    "compost": {
        "en": (
            "Composting Tips: keep fruit, vegetable and garden waste as wet waste. Remove plastic and "
            "sealed bags, keep the pile moist, add dry leaves, turn it regularly, and never add hazardous or sanitary waste."
        ),
        "hi": (
            "खाद बनाने के लिए फल, सब्जी और बगीचे का जैविक कचरा अलग रखें। प्लास्टिक हटाएं, ढेर को नम रखें, "
            "सूखी पत्तियां मिलाएं और नियमित रूप से पलटें।"
        ),
        "kn": (
            "ಗೊಬ್ಬರಕ್ಕೆ ಹಣ್ಣು, ತರಕಾರಿ ಮತ್ತು ತೋಟದ ಜೈವಿಕ ಕಸವನ್ನು ಬಳಸಿ. ಪ್ಲಾಸ್ಟಿಕ್ ತೆಗೆದು ತೇವವಾಗಿರಿಸಿ, "
            "ಒಣ ಎಲೆಗಳನ್ನು ಸೇರಿಸಿ ಮತ್ತು ನಿಯಮಿತವಾಗಿ ತಿರುಗಿಸಿ."
        ),
    },
    "offline": {
        "en": (
            "Offline Sync Support: collection requests created while offline are saved safely in your "
            "device buffer and auto-upload once internet connectivity returns."
        ),
        "hi": (
            "ऑफ़लाइन सिंक सहायता: बिना इंटरनेट के भेजे गए अनुरोध आपके डिवाइस में सुरक्षित रहते हैं और "
            "इंटरनेट वापस आते ही स्वतः अपलोड हो जाते हैं।"
        ),
        "kn": (
            "ಆಫ್‌ಲೈನ್ ಸಿಂಕ್ ಬೆಂಬಲ: ಇಂಟರ್ನೆಟ್ ಇಲ್ಲದಿದ್ದಾಗ ಸಲ್ಲಿಸಿದ ವಿನಂತಿಗಳು ನಿಮ್ಮ ಸಾಧನದಲ್ಲಿ ಸುರಕ್ಷಿತವಾಗಿ ಉಳಿದು, "
            "ನೆಟ್‌ವರ್ಕ್ ಬಂದ ತಕ್ಷಣ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಅಪ್‌ಲೋಡ್ ಆಗುತ್ತವೆ."
        ),
    },
    "schedule": {
        "en": (
            "Collection Window: wet waste Monday, Wednesday and Friday (7:00-9:00 AM); "
            "dry waste Tuesday and Saturday (9:00-11:00 AM); hazardous waste Thursday (10:00 AM-12:00 PM)."
        ),
        "hi": (
            "संग्रह समय: गीला कचरा सोमवार, बुधवार, शुक्रवार (सुबह 7:00-9:00); "
            "सूखा कचरा मंगलवार और शनिवार (सुबह 9:00-11:00); खतरनाक कचरा गुरुवार (सुबह 10:00-12:00)।"
        ),
        "kn": (
            "ಸಂಗ್ರಹ ಸಮಯ: ಹಸಿ ಕಸ ಸೋಮವಾರ, ಬುಧವಾರ, ಶುಕ್ರವಾರ (ಬೆಳಿಗ್ಗೆ 7:00 - 9:00); "
            "ಒಣ ಕಸ ಮಂಗಳವಾರ ಮತ್ತು ಶನಿವಾರ (ಬೆಳಿಗ್ಗೆ 9:00 - 11:00); ಅಪಾಯಕಾರಿ ಕಸ ಗುರುವಾರ (ಬೆಳಿಗ್ಗೆ 10:00 - 12:00)."
        ),
    },
}

# ==============================================================================
# Built-in multilingual waste knowledge catalogue
# Known materials are matched conservatively; unfamiliar items trigger a clarification request.
# ==============================================================================
KNOWLEDGE_BASE = {
    "wet": {
        "keywords": [
            "banana", "banana peel", "fruit", "vegetable", "food", "leftover",
            "leaf", "leaves", "dry leaves", "grass", "garden", "tea", "coffee",
            "egg", "eggshell", "bread", "rice", "coconut", "meat", "fish", "bone",
            "केला", "सब्जी", "फल", "छिलका", "ಕಸ", "ಹಸಿ", "गीला", "गीले",
        ],
        "category": {
            "en": "Wet Waste (Biodegradable)",
            "hi": "गीला कचरा (जैवनिम्नीकरणीय)",
            "kn": "ಹಸಿ ಕಸ (ಜೈವಿಕ ವಿಘಟನೀಯ)",
        },
        "badge_class": "cat-wet",
        "icon": "🌱",
        "days": {
            "en": "Monday, Wednesday, Friday (7:00 AM - 9:00 AM)",
            "hi": "सोमवार, बुधवार, शुक्रवार (सुबह 7:00 - 9:00)",
            "kn": "ಸೋಮವಾರ, ಬುಧವಾರ, ಶುಕ್ರವಾರ (ಬೆಳಿಗ್ಗೆ 7:00 - 9:00)",
        },
        "instructions": {
            "en": "Place in the green bin without plastic bags. Keep covered and compost where supported.",
            "hi": "प्लास्टिक बैग के बिना हरे गीले कचरे के डिब्बे में डालें। खाद बनाने के लिए उपयुक्त।",
            "kn": "ಪ್ಲಾಸ್ಟಿಕ್ ಚೀಲವಿಲ್ಲದೆ ಹಸಿರು ಕಸದ ಬುಟ್ಟಿಗೆ ಹಾಕಿ. ಗೊಬ್ಬರ ತಯಾರಿಸಲು ಸೂಕ್ತ.",
        },
    },
    "dry": {
        "keywords": [
            "paper", "cardboard", "plastic", "polyethylene", "polypropylene", "hdpe",
            "ldpe", "pet", "bottle", "can", "tin", "metal", "steel", "aluminium",
            "aluminum", "copper", "brass", "glass", "textile", "clothes", "shoes",
            "wood", "plywood", "rubber", "tyre", "tire", "jute", "milk packet",
            "tetra pak", "tetrapak", "xylophone", "कागज", "प्लास्टिक", "ಕಾಗದ", "ಪ್ಲಾಸ್ಟಿಕ್",
        ],
        "category": {
            "en": "Dry Waste (Recyclable)",
            "hi": "सूखा कचरा (पुनर्चक्रण योग्य)",
            "kn": "ಒಣ ಕಸ (ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ)",
        },
        "badge_class": "cat-dry",
        "icon": "♻️",
        "days": {
            "en": "Tuesday and Saturday (9:00 AM - 11:00 AM)",
            "hi": "मंगलवार और शनिवार (सुबह 9:00 - 11:00)",
            "kn": "ಮಂಗಳವಾರ ಮತ್ತು ಶನಿವಾರ (ಬೆಳಿಗ್ಗೆ 9:00 - 11:00)",
        },
        "instructions": {
            "en": "Empty, rinse clean, and dry completely. Keep intact and place in the blue dry-waste bin.",
            "hi": "साफ और पूरी तरह सुखाकर नीले सूखे कचरे के डिब्बे में डालें।",
            "kn": "ತೊಳೆದು ಸಂಪೂರ್ಣ ಒಣಗಿಸಿ ನೀಲಿ ಒಣ ಕಸದ ಬುಟ್ಟಿಗೆ ಹಾಕಿ.",
        },
    },
    "hazardous": {
        "keywords": [
            "computer", "laptop", "desktop", "phone", "mobile", "smartphone", "tablet",
            "monitor", "tv", "printer", "keyboard", "mouse", "charger", "laptop charger",
            "cable", "router", "battery", "batteries", "power bank", "li-ion",
            "bulb", "cfl", "tubelight", "tube light", "thermometer", "mercury",
            "paint", "chemical", "solvent", "pesticide", "acid", "bleach", "lead",
            "medicine", "syringe", "needle", "blade", "e-waste", "ewaste", "electronic",
            "कंप्यूटर", "लैपटॉप", "बैटरी", "मोबाइल", "ಕಂಪ್ಯೂಟರ್", "ಲ್ಯಾಪ್ಟಾಪ್", "ಬ್ಯಾಟರಿ",
        ],
        "category": {
            "en": "Hazardous Waste",
            "hi": "खतरनाक कचरा",
            "kn": "ಅಪಾಯಕಾರಿ ಕಸ",
        },
        "badge_class": "cat-haz",
        "icon": "⚠️",
        "days": {
            "en": "Thursday (10:00 AM - 12:00 PM)",
            "hi": "गुरुवार (सुबह 10:00 - दोपहर 12:00)",
            "kn": "ಗುರುವಾರ (ಬೆಳಿಗ್ಗೆ 10:00 - ಮಧ್ಯಾಹ್ನ 12:00)",
        },
        "instructions": {
            "en": "Do not put in regular bins. Keep intact, tape battery terminals, and hand over to authorized hazardous/e-waste collection on Thursdays.",
            "hi": "सामान्य डिब्बे में न डालें। सुरक्षित पैक करके गुरुवार को अधिकृत खतरनाक/ई-वेस्ट संग्रह कर्मी को सौंपें।",
            "kn": "ಸಾಮಾನ್ಯ ಬುಟ್ಟಿಗೆ ಹಾಕಬೇಡಿ. ಸುರಕ್ಷಿತವಾಗಿ ಇಟ್ಟು ಗುರುವಾರ ಅಧಿಕೃತ ಅಪಾಯಕಾರಿ/ಇ-ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹಕಾರರಿಗೆ ನೀಡಿ.",
        },
    },
    "non_recyclable": {
        "keywords": [
            "broken glass", "mirror", "broken mirror", "borosilicate", "pyrex",
            "styrofoam", "thermocol", "diaper", "sanitary", "tissue", "mask",
            "ceramic", "porcelain", "cigarette", "cooking oil", "oil", "silicone",
            "pvc", "chip packet", "laminated", "brick", "cement", "concrete", "asbestos",
        ],
        "category": {
            "en": "Non-Recyclable / Sanitary Waste",
            "hi": "गैर-पुनर्चक्रण योग्य / सैनिटरी कचरा",
            "kn": "ಮರುಬಳಕೆ ಮಾಡಲಾಗದ / ಸ್ಯಾನಿಟರಿ ಕಸ",
        },
        "badge_class": "cat-non",
        "icon": "🗑️",
        "days": {
            "en": "Follow local municipal reject / special-waste schedule.",
            "hi": "स्थानीय नगर निगम के नॉन-रीसाइक्लेबल संग्रह नियम का पालन करें।",
            "kn": "ಸ್ಥಳೀಯ ಪುರಸಭೆಯ ಮರುಬಳಕೆ ಮಾಡಲಾಗದ ಕಸ ಸಂಗ್ರಹ ನಿಯಮ ಪಾಲಿಸಿ.",
        },
        "instructions": {
            "en": "Keep separate from wet compost and dry recyclables. Wrap sharp or contaminated items thickly before disposal.",
            "hi": "गीले और सूखे कचरे से अलग रखें। नुकीली या संदूषित वस्तुओं को मोटे कागज में सुरक्षित लपेटें।",
            "kn": "ಹಸಿ ಮತ್ತು ಒಣ ಕಸದಿಂದ ಪ್ರತ್ಯೇಕಿಸಿ. ಚೂಪಾದ ಅಥವಾ ಕೊಳೆತ ವಸ್ತುಗಳನ್ನು ದಪ್ಪ ಕಾಗದದಲ್ಲಿ ಸುರಕ್ಷಿತವಾಗಿ ಸುತ್ತಿಡಿ.",
        },
    },
}

ITEM_SPECIFIC_TIPS = {
    "broken glass": "Wrap loose broken glass inside thick newspaper or cardboard, tape securely, and label 'Broken Glass / Sharp'.",
    "broken mirror": "Wrap thickly in newspaper/cardboard, seal with tape, and label 'Sharp' before non-recyclable disposal.",
    "mirror": "Mirrors have a reflective coating and cannot be melted with bottle glass. Wrap thickly and dispose as Non-Recyclable.",
    "cooking oil": "Never pour used cooking oil down drains. Cool it, seal in a bottle, and send to biodiesel or special oil collection.",
    "greasy cardboard": "Tear off any clean lid for dry recycling; greasy/food-soaked cardboard belongs in Non-Recyclable or compostable scraps.",
    "computer": "E-Waste: back up and wipe personal data, keep components intact, and deliver to authorized Thursday e-waste collection.",
    "laptop": "E-Waste: back up and wipe personal data, keep the battery intact, and hand over to authorized Thursday e-waste collection.",
    "battery": "Tape exposed terminals to prevent short circuits, store dry, and hand over strictly on Thursday hazardous collection.",
    "banana peel": "Place banana peel directly in the green wet-waste bin without plastic bags, or add to compost.",
    "milk packet": "Cut open, rinse thoroughly with water, dry completely, and place in the blue dry-waste bin.",
    "silicone": "Silicone is a synthetic elastomer not processed in standard recycling; reuse or dispose as Non-Recyclable waste.",
    "borosilicate": "Heat-resistant borosilicate/Pyrex glass cannot be recycled with bottle glass. Wrap safely as Non-Recyclable.",
}

EWASTE_TERMS = {
    "computer", "laptop", "desktop", "phone", "mobile", "smartphone", "tablet",
    "battery", "batteries", "charger", "laptop charger", "printer", "monitor",
    "keyboard", "mouse", "router", "tv", "e-waste", "ewaste", "electronic",
    "कंप्यूटर", "लैपटॉप", "मोबाइल", "बैटरी", "ಕಂಪ್ಯೂಟರ್", "ಲ್ಯಾಪ್ಟಾಪ್", "ಬ್ಯಾಟರಿ",
}

MULTI_ITEM_SEED_MARKERS = (
    "greasy cardboard box", "greasy cardboard", "banana peel", "broken glass",
    "broken mirror", "cooking oil", "dry leaves", "old shoes", "milk packet",
    "tetra pak", "laptop charger", "computer", "laptop", "desktop", "phone",
    "mobile", "battery", "batteries", "clothes", "shoes", "cardboard", "plastic",
    "bottle", "glass", "paper", "paint", "thermocol", "diaper", "silicone",
    "polyethylene", "ಕಂಪ್ಯೂಟರ್", "ಲ್ಯಾಪ್ಟಾಪ್", "ಕಂಪ್ಯೂಟರ್",
)


PROFESSIONAL_CATEGORY_RULES = {
    "hazardous": (
        "battery", "lithium", "power bank", "mobile", "phone", "smartphone", "tablet",
        "computer", "laptop", "charger", "cable", "printer", "monitor", "router", "tv",
        "bulb", "cfl", "tube light", "thermometer", "mercury", "paint", "varnish",
        "thinner", "chemical", "acid", "bleach", "pesticide", "insecticide", "medicine",
        "expired pill", "syringe", "needle", "blade", "razor", "ink cartridge", "toner",
        "aerosol", "spray", "motor oil", "engine oil", "petrol", "diesel", "kerosene",
    ),
    "wet": (
        "banana", "fruit", "vegetable", "food", "meal", "leftover", "peel", "rice",
        "bread", "egg", "eggshell", "tea leaves", "coffee grounds", "meat", "fish",
        "bone", "leaf", "leaves", "grass", "garden waste", "flower", "coconut shell",
        "organic", "compost", "kitchen waste",
    ),
    "dry": (
        "paper", "newspaper", "notebook", "book", "cardboard", "carton", "tetra pak",
        "plastic bottle", "plastic bag", "plastic container", "milk packet", "polythene",
        "pet bottle", "can", "tin", "metal", "aluminium", "aluminum", "steel", "iron",
        "copper", "glass bottle", "glass jar", "textile", "cloth", "clothes", "shirt",
        "jeans", "shoe", "wood", "furniture", "rubber", "tire", "tyre", "bicycle",
    ),
    "non_recyclable": (
        "diaper", "sanitary pad", "tampon", "tissue", "wet wipe", "n95", "mask",
        "bandage", "cotton swab", "ceramic", "porcelain", "mirror", "broken glass",
        "thermocol", "styrofoam", "foam", "chip packet", "snack wrapper", "laminated",
        "paper cup", "coffee cup", "cigarette", "ash", "toothpaste tube", "cooking oil",
        "used oil", "silicone", "brick", "cement", "concrete", "tile", "asbestos",
    ),
}

NON_WASTE_TERMS = (
    "hello", "hi there", "who are you", "what are you", "good morning", "thank you",
    "schedule", "collection", "pickup", "request", "login", "register", "account",
    "password", "address", "offline", "composting", "weather", "joke", "song",
)

ITEM_SPECIFIC_PRO_GUIDANCE = {
    "battery": "Tape both terminals with non-conductive tape, keep the battery dry and undamaged, and deliver it to an authorized hazardous/e-waste collection point.",
    "computer": "Back up and erase personal data, do not dismantle or smash components, and hand the complete device to an authorized Thursday e-waste collection service.",
    "laptop": "Back up and securely wipe the drive, remove no internal battery, and place the complete laptop with authorized Thursday e-waste collection.",
    "phone": "Back up and factory-reset personal data, keep the battery installed, and hand the intact phone to an authorized e-waste collection point.",
    "medicine": "Do not flush or throw medicines loosely in bins. Keep in original labeled packaging and hand them to a pharmacist or municipal hazardous-waste service.",
    "plastic bottle": "Empty and rinse it, remove any paper label if required locally, allow it to dry, and place it intact or compacted in the blue dry-waste bin.",
    "milk packet": "Cut open, rinse thoroughly, let it dry completely, and place it in the blue dry-waste bin or authorized plastic recycling stream.",
    "broken glass": "Do not bare-hand it. Wrap all pieces in thick paper/cardboard, seal with tape, and label the parcel 'Broken Glass—Sharp' for special non-recyclable collection.",
    "cooking oil": "Cool the oil, strain if needed, seal it in a leak-proof container, and use an authorized used-cooking-oil or biodiesel collection service; never pour it down a drain.",
    "banana peel": "Place the peel directly in the green wet-waste bin without a plastic bag, or use a supported home/community compost system.",
    "cardboard": "Remove plastic tape and food contamination. Flatten and keep clean dry cardboard for the blue dry-waste/bin or recycling pickup.",
}


def _professional_heuristic_category(query: str) -> tuple[str | None, str]:
    """Returns a category and item-specific guidance key using ordered, safety-first rules."""
    q = _normalize(query)
    if not q:
        return None, ""

    normalized_words = set(re.findall(r"[a-z0-9]+", q))
    for term in ITEM_SPECIFIC_PRO_GUIDANCE:
        if re.search(r"(?:^|\b)" + re.escape(term) + r"(?:\b|$)", q):
            cat = "hazardous" if term in PROFESSIONAL_CATEGORY_RULES["hazardous"] else (
                "wet" if term in PROFESSIONAL_CATEGORY_RULES["wet"] else (
                    "dry" if term in PROFESSIONAL_CATEGORY_RULES["dry"] else "non_recyclable"
                )
            )
            return cat, term

    for cat_key in ("hazardous", "non_recyclable", "wet", "dry"):
        for term in PROFESSIONAL_CATEGORY_RULES[cat_key]:
            if re.search(r"(?:^|\b)" + re.escape(term) + r"(?:\b|$)", q):
                return cat_key, term

    # Material inference for mixed or unusual wording.
    if normalized_words & {"chemical", "poison", "toxic", "flammable", "corrosive", "sharp", "battery", "electric", "electronic"}:
        return "hazardous", ""
    if normalized_words & {"food", "fruit", "vegetable", "organic", "compost", "peel", "kitchen"}:
        return "wet", ""
    if normalized_words & {"paper", "plastic", "metal", "glass", "cardboard", "textile", "cloth", "clean", "dry"}:
        return "dry", ""
    if normalized_words & {"ceramic", "sanitary", "diaper", "foam", "ash", "oil", "mirror", "broken"}:
        return "non_recyclable", ""
    return None, ""




def _normalize_lang(lang: str | None) -> str:
    value = str(lang or "en").strip().lower()
    return value if value in ("en", "hi", "kn") else "en"


def _normalize(text: str | None) -> str:
    cleaned = str(text or "").lower().strip()
    cleaned = cleaned.replace("e-waste", "ewaste").replace("e waste", "ewaste")
    cleaned = (cleaned.replace("lapt0p", "laptop").replace("labtop", "laptop")
               .replace("computr", "computer").replace("batery", "battery")
               .replace("laptopcharger", "laptop charger"))
    cleaned = re.sub(r"[^\w\s\-\u0900-\u097f\u0c80-\u0cff]", " ", cleaned)
    return " ".join(cleaned.split())


def _display_name(text: str | None) -> str:
    words = str(text or "").strip().split()
    return " ".join(word.capitalize() for word in words) if words else "Unknown Item"


def _match_seed_category(query: str) -> tuple[str | None, str]:
    if not query:
        return None, ""
    if "broken mirror" in query or "mirror" in query:
        return "non_recyclable", "broken mirror" if "broken mirror" in query else "mirror"
    if "broken glass" in query:
        return "non_recyclable", "broken glass"
    if any(term in query for term in ("cooking oil", "vegetable oil", "frying oil", "used oil")):
        return "non_recyclable", "cooking oil"
    if any(term in query for term in ("motor oil", "engine oil")):
        return "hazardous", ""
    if "greasy" in query and any(term in query for term in ("cardboard", "pizza box", "paper", "box")):
        return "non_recyclable", "greasy cardboard"
    if any(term in query for term in ("silicone", "borosilicate", "pyrex")):
        return "non_recyclable", "silicone" if "silicone" in query else "borosilicate"

    for category in ("hazardous", "non_recyclable", "wet", "dry"):
        for keyword in KNOWLEDGE_BASE[category]["keywords"]:
            pattern = (r"(?:^|\b)" + re.escape(keyword) + r"s?(?:\b|$)" if keyword.isascii() else re.escape(keyword))
            if re.search(pattern, query):
                return category, keyword if keyword in ITEM_SPECIFIC_TIPS else ""
    return None, ""


LOCALIZED_TIPS = {
    "hi": {
        "battery": "बैटरी के खुले सिरों को गैर-चालक टेप से ढकें, सूखी और सुरक्षित जगह रखें और अधिकृत खतरनाक कचरा संग्रह केंद्र को दें।",
        "computer": "व्यक्तिगत डेटा का बैकअप लेकर सुरक्षित रूप से मिटाएं। उपकरण को न तोड़ें और अधिकृत ई-कचरा संग्रह केंद्र को दें।",
        "laptop": "अपने डेटा का बैकअप लेकर सुरक्षित रूप से मिटाएं। लैपटॉप को न खोलें या बैटरी न निकालें; अधिकृत ई-कचरा संग्रह केंद्र को दें।",
        "phone": "व्यक्तिगत डेटा का बैकअप लेकर फोन रीसेट करें। बैटरी को सुरक्षित रखें और अधिकृत ई-कचरा संग्रह केंद्र को दें।",
        "banana peel": "केले के छिलके को प्लास्टिक बैग के बिना हरे गीले-कचरे के डिब्बे में डालें या खाद बनाएं।",
        "milk packet": "पैकेट काटकर अच्छी तरह धोएं, पूरी तरह सुखाएं और नीले सूखे-कचरे के डिब्बे में डालें।",
        "broken glass": "कांच को हाथ से न उठाएं। मोटे कागज या गत्ते में लपेटकर टेप लगाएं और 'टूटा कांच—नुकीला' लिखें।",
        "cooking oil": "तेल ठंडा होने दें और बंद, रिसाव-रोधी बोतल में रखें। नाली में कभी न डालें; अधिकृत तेल संग्रह सेवा को दें।",
        "cardboard": "कार्डबोर्ड से टेप और भोजन के दाग हटाएं, सूखा रखें और नीले सूखे-कचरे के डिब्बे में दें।",
    },
    "kn": {
        "battery": "ಬ್ಯಾಟರಿಯ ತೆರೆದ ತುದಿಗಳನ್ನು ವಿದ್ಯುತ್ ಹರಿಯದ ಟೇಪ್‌ನಿಂದ ಮುಚ್ಚಿ, ಒಣ ಸ್ಥಳದಲ್ಲಿ ಇಟ್ಟು ಅಧಿಕೃತ ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೇಂದ್ರಕ್ಕೆ ನೀಡಿ.",
        "computer": "ವೈಯಕ್ತಿಕ ಮಾಹಿತಿಯನ್ನು ಬ್ಯಾಕಪ್ ಮಾಡಿ ಸುರಕ್ಷಿತವಾಗಿ ಅಳಿಸಿ. ಸಾಧನವನ್ನು ಒಡೆಯದೆ ಅಧಿಕೃತ ಇ-ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೇಂದ್ರಕ್ಕೆ ನೀಡಿ.",
        "laptop": "ನಿಮ್ಮ ಮಾಹಿತಿಯನ್ನು ಬ್ಯಾಕಪ್ ಮಾಡಿ ಸುರಕ್ಷಿತವಾಗಿ ಅಳಿಸಿ. ಲ್ಯಾಪ್‌ಟಾಪ್ ತೆರೆಯಬೇಡಿ ಅಥವಾ ಬ್ಯಾಟರಿ ತೆಗೆಯಬೇಡಿ; ಅಧಿಕೃತ ಇ-ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೇಂದ್ರಕ್ಕೆ ನೀಡಿ.",
        "phone": "ವೈಯಕ್ತಿಕ ಮಾಹಿತಿಯನ್ನು ಬ್ಯಾಕಪ್ ಮಾಡಿ ಫೋನ್ ಮರುಹೊಂದಿಸಿ. ಬ್ಯಾಟರಿಯನ್ನು ಸುರಕ್ಷಿತವಾಗಿರಿಸಿ ಅಧಿಕೃತ ಇ-ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೇಂದ್ರಕ್ಕೆ ನೀಡಿ.",
        "banana peel": "ಬಾಳೆಹಣ್ಣಿನ ಸಿಪ್ಪೆಯನ್ನು ಪ್ಲಾಸ್ಟಿಕ್ ಚೀಲವಿಲ್ಲದೆ ಹಸಿ ಕಸದ ಹಸಿರು ಬುಟ್ಟಿಗೆ ಹಾಕಿ ಅಥವಾ ಗೊಬ್ಬರ ಮಾಡಿ.",
        "milk packet": "ಪ್ಯಾಕೆಟ್ ಕತ್ತರಿಸಿ ಚೆನ್ನಾಗಿ ತೊಳೆದು ಸಂಪೂರ್ಣ ಒಣಗಿಸಿ ನೀಲಿ ಒಣ ಕಸದ ಬುಟ್ಟಿಗೆ ಹಾಕಿ.",
        "broken glass": "ಗಾಜನ್ನು ಕೈಯಿಂದ ಮುಟ್ಟಬೇಡಿ. ದಪ್ಪ ಕಾಗದ ಅಥವಾ ಕಾರ್ಡ್‌ಬೋರ್ಡ್‌ನಲ್ಲಿ ಸುತ್ತಿ ಟೇಪ್ ಹಾಕಿ 'ಒಡೆದ ಗಾಜು—ಚೂಪಾಗಿದೆ' ಎಂದು ಗುರುತಿಸಿ.",
        "cooking oil": "ಎಣ್ಣೆಯನ್ನು ತಣ್ಣಗಾಗಿಸಿ ಸೋರಿಕೆಯಾಗದ ಮುಚ್ಚಿದ ಬಾಟಲಿಯಲ್ಲಿ ಇಡಿ. ಚರಂಡಿಗೆ ಸುರಿಯಬೇಡಿ; ಅಧಿಕೃತ ಎಣ್ಣೆ ಸಂಗ್ರಹ ಸೇವೆಗೆ ನೀಡಿ.",
        "cardboard": "ಕಾರ್ಡ್‌ಬೋರ್ಡ್‌ನಲ್ಲಿರುವ ಟೇಪ್ ಮತ್ತು ಆಹಾರದ ಕಲೆಗಳನ್ನು ತೆಗೆದು ಒಣಗಿಸಿ ನೀಲಿ ಒಣ ಕಸದ ಬುಟ್ಟಿಗೆ ನೀಡಿ.",
    },
}


def _build_classification_payload(item_display: str, category_key: str, lang: str,
                                  instructions_override: str = "", tip_key: str = "",
                                  confidence: float = 0.9, provider: str = "rule-based") -> dict:
    profile = KNOWLEDGE_BASE.get(category_key, KNOWLEDGE_BASE["non_recyclable"])
    category = profile["category"].get(lang, profile["category"]["en"])
    days = profile["days"].get(lang, profile["days"]["en"])
    instructions = instructions_override.strip() or ITEM_SPECIFIC_TIPS.get(tip_key, "")
    if lang != "en" and not instructions_override:
        instructions = LOCALIZED_TIPS.get(lang, {}).get(tip_key, "")
    if not instructions:
        instructions = profile["instructions"].get(lang, profile["instructions"]["en"])

    lower = item_display.lower()
    expert_category = category
    reason = "ಈ ವಸ್ತುವಿನ ವಸ್ತು ಸಂಯೋಜನೆ ಮತ್ತು ಸುರಕ್ಷಿತ ವಿಲೇವಾರಿ ನಿಯಮಗಳ ಆಧಾರದ ಮೇಲೆ ವರ್ಗೀಕರಿಸಲಾಗಿದೆ." if lang == "kn" else (
        "वस्तु की सामग्री और सुरक्षित निपटान नियमों के आधार पर वर्गीकृत किया गया है।" if lang == "hi" else
        "Classified using the item's material and safe disposal requirements."
    )
    reuse_tip = ""
    if any(term in lower for term in ("laptop", "computer", "phone", "mobile", "tablet", "monitor", "tv", "printer", "router", "charger", "e-waste", "ewaste")):
        expert_category = "E-Waste (Hazardous Electronic Waste)" if lang == "en" else category
        reason = {"en": "Contains electronic components and may contain hazardous metals or batteries.",
                  "hi": "इसमें इलेक्ट्रॉनिक पुर्जे और हानिकारक धातुएं या बैटरी हो सकती हैं।",
                  "kn": "ಇದರಲ್ಲಿ ಎಲೆಕ್ಟ್ರಾನಿಕ್ ಭಾಗಗಳು ಮತ್ತು ಹಾನಿಕಾರಕ ಲೋಹಗಳು ಅಥವಾ ಬ್ಯಾಟರಿಗಳು ಇರಬಹುದು."}[lang]
        reuse_tip = {"en": "If it still works, consider repair, donation or trade-in before recycling.",
                     "hi": "यदि यह काम करता है, तो रीसाइक्लिंग से पहले मरम्मत या दान पर विचार करें।",
                     "kn": "ಇದು ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದರೆ ಮರುಬಳಕೆಗೆ ಮೊದಲು ದುರಸ್ತಿ ಅಥವಾ ದಾನ ಮಾಡುವುದನ್ನು ಪರಿಗಣಿಸಿ."}[lang]
    elif category_key == "wet":
        reason = "ಜೈವಿಕ ವಸ್ತುಗಳು ಸಹಜವಾಗಿ ಕೊಳೆಯುತ್ತವೆ." if lang == "kn" else ("जैविक सामग्री प्राकृतिक रूप से विघटित होती है।" if lang == "hi" else "Organic material breaks down naturally and can often be composted.")
        reuse_tip = "Home or community composting may be suitable." if lang == "en" else "घरेलू या सामुदायिक खाद बनाना उपयुक्त हो सकता है।" if lang == "hi" else "ಮನೆ ಅಥವಾ ಸಮುದಾಯದಲ್ಲಿ ಗೊಬ್ಬರ ಮಾಡಬಹುದು."
    elif category_key == "dry":
        reason = {"en": "Clean, dry material can often be sorted and recycled.",
                  "hi": "साफ और सूखी सामग्री को अलग करके अक्सर रीसायकल किया जा सकता है।",
                  "kn": "ಸ್ವಚ್ಛ ಮತ್ತು ಒಣ ವಸ್ತುಗಳನ್ನು ವಿಂಗಡಿಸಿ ಮರುಬಳಕೆ ಮಾಡಬಹುದು."}[lang]
        reuse_tip = {"en": "Reuse or donate usable items before recycling.",
                     "hi": "रीसाइक्लिंग से पहले उपयोगी वस्तुओं का दोबारा उपयोग करें या दान करें।",
                     "kn": "ಮರುಬಳಕೆಗೆ ಮೊದಲು ಉಪಯುಕ್ತ ವಸ್ತುಗಳನ್ನು ಮತ್ತೆ ಬಳಸಿ ಅಥವಾ ದಾನ ಮಾಡಿ."}[lang]
    elif category_key == "hazardous":
        reason = {"en": "This material may be toxic, reactive, flammable or harmful if mixed with household waste.",
                  "hi": "यह सामग्री विषैली, प्रतिक्रियाशील, ज्वलनशील या घरेलू कचरे में मिलाने पर हानिकारक हो सकती है।",
                  "kn": "ಈ ವಸ್ತು ವಿಷಕಾರಿ, ಪ್ರತಿಕ್ರಿಯಾಶೀಲ, ಸುಲಭವಾಗಿ ಬೆಂಕಿ ಹಿಡಿಯುವ ಅಥವಾ ಮನೆಯ ಕಸದೊಂದಿಗೆ ಬೆರೆತರೆ ಹಾನಿಕಾರಕವಾಗಿರಬಹುದು."}[lang]
    elif category_key == "non_recyclable":
        reason = {"en": "Soiled, composite or non-recoverable material should be kept separate from clean recyclables.",
                  "hi": "गंदी, मिश्रित या पुनर्प्राप्त न की जा सकने वाली सामग्री को साफ रीसाइक्लिंग योग्य कचरे से अलग रखें।",
                  "kn": "ಮಲಿನ, ಮಿಶ್ರ ಅಥವಾ ಮರುಪಡೆಯಲಾಗದ ವಸ್ತುಗಳನ್ನು ಸ್ವಚ್ಛ ಮರುಬಳಕೆ ವಸ್ತುಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ ಇಡಿ."}[lang]

    clarification = ""
    if lower in ("glass", "oil", "box", "cup", "bag", "bottle"):
        clarification = {"en": "If it is broken, food-soiled or chemically contaminated, handling may change.",
                         "hi": "यदि यह टूटा हुआ, भोजन से गंदा या रसायन से दूषित है, तो निपटान का तरीका बदल सकता है।",
                         "kn": "ಇದು ಒಡೆದಿದ್ದರೆ, ಆಹಾರದಿಂದ ಮಲಿನವಾಗಿದ್ದರೆ ಅಥವಾ ರಾಸಾಯನಿಕದಿಂದ ಕಲುಷಿತವಾಗಿದ್ದರೆ ವಿಲೇವಾರಿ ವಿಧಾನ ಬದಲಾಗಬಹುದು."}[lang]
    return {
        "found": True, "item": item_display, "category": category,
        "expert_category": expert_category, "category_key": category_key,
        "badge_class": profile["badge_class"], "icon": profile["icon"],
        "days": days, "collection_window": days, "instructions": instructions,
        "reason": reason, "reuse_tip": reuse_tip, "clarifying_question": clarification,
        "local_guidance_note": "Follow your local municipal rules if they differ from this project's configured schedule.",
        "confidence": confidence, "provider": provider,
    }


def _uncertain_result(item: str, lang: str) -> dict:
    messages = {
        "en": "I cannot identify this item confidently from the description. Please tell me what it is made of (food, paper, plastic, metal, glass, electronic, chemical) and whether it is clean, broken or contaminated.",
        "hi": "मैं इस विवरण से वस्तु की सही पहचान नहीं कर पा रहा हूँ। कृपया बताएं कि यह किस सामग्री से बनी है (खाद्य, कागज, प्लास्टिक, धातु, कांच, इलेक्ट्रॉनिक या रसायन) और क्या यह साफ, टूटी या दूषित है।",
        "kn": "ಈ ವಿವರಣೆಯಿಂದ ವಸ್ತುವನ್ನು ಖಚಿತವಾಗಿ ಗುರುತಿಸಲು ಸಾಧ್ಯವಾಗುತ್ತಿಲ್ಲ. ಅದು ಯಾವ ವಸ್ತುವಿನಿಂದ ಮಾಡಲಾಗಿದೆ (ಆಹಾರ, ಕಾಗದ, ಪ್ಲಾಸ್ಟಿಕ್, ಲೋಹ, ಗಾಜು, ಎಲೆಕ್ಟ್ರಾನಿಕ್ ಅಥವಾ ರಾಸಾಯನಿಕ) ಮತ್ತು ಅದು ಸ್ವಚ್ಛವಾಗಿದೆಯೇ, ಒಡೆದಿದೆಯೇ ಅಥವಾ ಮಲಿನವಾಗಿದೆಯೇ ತಿಳಿಸಿ.",
    }
    return {"found": False, "item": str(item or "").strip() or "Unknown Item",
            "category": "Needs More Detail" if lang == "en" else "ಹೆಚ್ಚಿನ ವಿವರ ಅಗತ್ಯ" if lang == "kn" else "अधिक जानकारी आवश्यक",
            "category_key": "unknown", "badge_class": "cat-non", "icon": "❔",
            "days": "Check local guidance", "collection_window": "Check local guidance",
            "instructions": messages[lang], "confidence": 0.0, "provider": "rule-based"}


def classify_waste_item(item: str, lang: str = "en", provider: str | None = None) -> dict:
    """Deterministic, offline-first waste classification. No model or network calls."""
    lang = _normalize_lang(lang)
    query = _normalize(item)
    if not query or not re.search(r"[a-zA-Z0-9\u0900-\u097f\u0c80-\u0cff]", query):
        return _uncertain_result(item, lang)
    category, tip = _match_seed_category(query)
    if not category:
        category, tip = _professional_heuristic_category(query)
    if not category:
        return _uncertain_result(item, lang)
    return _build_classification_payload(_display_name(item), category, lang,
                                         tip_key=tip, confidence=0.92 if tip else 0.82)


def classify_waste_image(image_b64: str, filename: str = "", lang: str = "en", provider: str | None = None) -> dict:
    """No image model is bundled. A recognizable filename may be classified; image pixels are not analyzed."""
    lang = _normalize_lang(lang)
    cleaned_name = _normalize(re.sub(r"\.[^/.]+$", "", str(filename or "")).replace("_", " ").replace("-", " "))
    if cleaned_name:
        result = classify_waste_item(cleaned_name, lang=lang)
        if result.get("found"):
            # Prefer the recognized waste keyword rather than returning camera suffixes
            # such as "photo" or "scan" as part of the displayed item name.
            category = result.get("category_key")
            for keyword in sorted(KNOWLEDGE_BASE.get(category, {}).get("keywords", []), key=len, reverse=True):
                pattern = (r"(?:^|\b)" + re.escape(keyword) + r"(?:\b|$)" if keyword.isascii() else re.escape(keyword))
                if re.search(pattern, cleaned_name):
                    result["item"] = _display_name(keyword)
                    break
            result["provider"] = "filename-rule"
            result["image_analysis"] = False
            result["instructions"] = result["instructions"] + (" Image pixels are not analysed; this result is based only on the filename." if lang == "en" else " छवि के पिक्सेल का विश्लेषण नहीं किया गया; यह परिणाम केवल फ़ाइल नाम पर आधारित है।" if lang == "hi" else " ಚಿತ್ರದ ಪಿಕ್ಸೆಲ್‌ಗಳನ್ನು ವಿಶ್ಲೇಷಿಸಲಾಗಿಲ್ಲ; ಈ ಫಲಿತಾಂಶ ಕಡತದ ಹೆಸರಿನ ಆಧಾರಿತವಾಗಿದೆ.")
            return result
    messages = {
        "en": "Automatic image recognition is not included in the free rule-based assistant. Please type the item's name or material in the chat/classifier for disposal guidance.",
        "hi": "मुफ्त नियम-आधारित सहायक में स्वचालित छवि पहचान उपलब्ध नहीं है। निपटान मार्गदर्शन के लिए वस्तु का नाम या सामग्री लिखें।",
        "kn": "ಉಚಿತ ನಿಯಮಾಧಾರಿತ ಸಹಾಯಕದಲ್ಲಿ ಸ್ವಯಂಚಾಲಿತ ಚಿತ್ರ ಗುರುತಿಸುವಿಕೆ ಇಲ್ಲ. ವಿಲೇವಾರಿ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ ವಸ್ತುವಿನ ಹೆಸರು ಅಥವಾ ವಸ್ತುವಿನ ವಿವರವನ್ನು ಟೈಪ್ ಮಾಡಿ.",
    }
    return {"found": False, "is_waste": False, "item": "Photo Scan Result",
            "category": "Text description required", "category_key": "unknown",
            "badge_class": "cat-non", "icon": "❔", "days": "Not available",
            "collection_window": "Not available", "instructions": messages[lang],
            "provider": "rule-based", "image_analysis": False}


def _format_structured_reply(result: dict, lang: str = "en") -> str:
    item, category = result["item"], result["category"]
    instructions, window = result["instructions"], result["collection_window"]
    icon = result.get("icon", "♻️")
    if lang == "hi":
        return f"{icon} **{item}** — यह **{category}** की श्रेणी में आता है।\n\n📌 **निपटान निर्देश:** {instructions}\n⏰ **संग्रह समय:** {window}"
    if lang == "kn":
        return f"{icon} **{item}** — ಇದು **{category}** ವರ್ಗಕ್ಕೆ ಸೇರುತ್ತದೆ.\n\n📌 **ವಿಲೇವಾರಿ ಸೂಚನೆ:** {instructions}\n⏰ **ಸಂಗ್ರಹ ಅವಧಿ:** {window}"
    lines = [f"{icon} **{item}** belongs to **{category}**.", result.get("reason", "")]
    lines.append(f"• **Disposal Instructions:** {instructions}")
    lines.append(f"• **Collection Window:** {window}")
    if result.get("reuse_tip"):
        lines.append(f"• **Reuse / eco tip:** {result['reuse_tip']}")
    if result.get("clarifying_question"):
        lines.append(f"• **Note:** {result['clarifying_question']}")
    return "\n".join(line for line in lines if line)


def _reply(text: str, status: str = "conversation", suggestions: list[str] | None = None) -> dict:
    return {"reply": text, "status": status, "provider": "rule-based", "found": True,
            "suggestions": suggestions or []}


def _schedule_reply(lang: str) -> str:
    if lang == "hi":
        return "📅 **संग्रह समय**\n• गीला कचरा: सोमवार, बुधवार और शुक्रवार — सुबह 7:00 से 9:00 बजे।\n• सूखा कचरा: मंगलवार और शनिवार — सुबह 9:00 से 11:00 बजे।\n• खतरनाक / ई-कचरा: गुरुवार — सुबह 10:00 से दोपहर 12:00 बजे।\nये इस परियोजना में निर्धारित समय हैं; स्थानीय नियम अलग हो सकते हैं।"
    if lang == "kn":
        return "📅 **ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿ**\n• ಹಸಿ ಕಸ: ಸೋಮವಾರ, ಬುಧವಾರ ಮತ್ತು ಶುಕ್ರವಾರ — ಬೆಳಿಗ್ಗೆ 7:00 ರಿಂದ 9:00.\n• ಒಣ ಕಸ: ಮಂಗಳವಾರ ಮತ್ತು ಶನಿವಾರ — ಬೆಳಿಗ್ಗೆ 9:00 ರಿಂದ 11:00.\n• ಅಪಾಯಕಾರಿ / ಇ-ತ್ಯಾಜ್ಯ: ಗುರುವಾರ — ಬೆಳಿಗ್ಗೆ 10:00 ರಿಂದ ಮಧ್ಯಾಹ್ನ 12:00.\nಇವು ಈ ಯೋಜನೆಯಲ್ಲಿ ಹೊಂದಿಸಿರುವ ಸಮಯಗಳು; ಸ್ಥಳೀಯ ನಿಯಮಗಳು ಬೇರೆಯಾಗಿರಬಹುದು."
    return "📅 **Configured collection schedule**\n• Wet waste: Monday, Wednesday and Friday — 7:00–9:00 AM.\n• Dry waste: Tuesday and Saturday — 9:00–11:00 AM.\n• Hazardous / e-waste: Thursday — 10:00 AM–12:00 PM.\nThese are the project's configured windows; local municipal rules may differ."


def process_ai_chat(message: str, provider: str | None = None, lang: str = "en",
                    history: list[dict] | None = None, user_context: dict | None = None) -> dict:
    """Free deterministic conversational waste helper; works without internet or API keys."""
    lang = _normalize_lang(lang)
    raw = str(message or "").strip()
    if not raw:
        return _reply({"en": "Please enter a waste item or question.", "hi": "कृपया कचरे की वस्तु या प्रश्न लिखें।", "kn": "ದಯವಿಟ್ಟು ತ್ಯಾಜ್ಯದ ವಸ್ತು ಅಥವಾ ಪ್ರಶ್ನೆಯನ್ನು ಬರೆಯಿರಿ."}[lang], "empty")
    query = _normalize(raw)
    if len(raw) > 1000:
        return _reply({"en": "Please keep your question under 1000 characters.", "hi": "कृपया अपना प्रश्न 1000 अक्षरों से कम रखें।", "kn": "ದಯವಿಟ್ಟು ನಿಮ್ಮ ಪ್ರಶ್ನೆಯನ್ನು 1000 ಅಕ್ಷರಗಳೊಳಗೆ ಇರಿಸಿ."}[lang], "invalid")

    greetings = r"(?:hi|hello|hey|hii+|namaste|namaskara|good morning|good afternoon|good evening|ನಮಸ್ಕಾರ|ಹಾಯ್|ನಮಸ್ತೆ|नमस्ते|नमस्कार|हाय)"
    if re.fullmatch(greetings + r"[\s!.,?]*", query):
        return _reply({"en": "Hello! I'm your Waste Segregation Assistant. Tell me a waste item or ask about segregation, safe disposal, recycling or collection schedules.",
                       "hi": "नमस्ते! मैं आपका कचरा पृथक्करण सहायक हूँ। किसी वस्तु का नाम बताएं या अलग करने, सुरक्षित निपटान, रीसाइक्लिंग और संग्रह समय के बारे में पूछें।",
                       "kn": "ನಮಸ್ಕಾರ! ನಾನು ನಿಮ್ಮ ತ್ಯಾಜ್ಯ ವಿಂಗಡಣೆ ಸಹಾಯಕ. ವಸ್ತುವಿನ ಹೆಸರನ್ನು ತಿಳಿಸಿ ಅಥವಾ ವಿಂಗಡಣೆ, ಸುರಕ್ಷಿತ ವಿಲೇವಾರಿ, ಮರುಬಳಕೆ ಮತ್ತು ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿಯ ಬಗ್ಗೆ ಕೇಳಿ."}[lang])
    if re.search(r"\b(thank you|thanks|thank u|thx)\b|ಧನ್ಯವಾದ|ಧನ್ಯವಾದಗಳು|धन्यवाद", query):
        return _reply({"en": "You're welcome! Ask me whenever you need help with waste segregation or collection.",
                       "hi": "आपका स्वागत है! कचरा अलग करने या संग्रह के बारे में सहायता चाहिए तो पूछें।",
                       "kn": "ಸ್ವಾಗತ! ತ್ಯಾಜ್ಯ ವಿಂಗಡಣೆ ಅಥವಾ ಸಂಗ್ರಹದ ಬಗ್ಗೆ ಸಹಾಯ ಬೇಕಾದರೆ ಕೇಳಿ."}[lang])
    if re.fullmatch(r"(?:bye|goodbye|see you|take care|good night|ವಿದಾಯ|ಬೈ|अलविदा|बाय)[\s!.,?]*", query):
        return _reply({"en": "Goodbye! Thank you for helping keep the community clean.", "hi": "अलविदा! समुदाय को स्वच्छ रखने में सहयोग के लिए धन्यवाद।", "kn": "ವಿದಾಯ! ಸಮುದಾಯವನ್ನು ಸ್ವಚ್ಛವಾಗಿಡಲು ಸಹಕರಿಸಿದ್ದಕ್ಕಾಗಿ ಧನ್ಯವಾದಗಳು."}[lang])

    if re.search(r"\b(how are you|how r u|how is it going)\b", query):
        return _reply({"en": "I'm ready to help with waste segregation, safe disposal, recycling and collection schedules.", "hi": "मैं कचरा पृथक्करण, सुरक्षित निपटान, रीसाइक्लिंग और संग्रह समय में मदद के लिए तैयार हूँ।", "kn": "ತ್ಯಾಜ್ಯ ವಿಂಗಡಣೆ, ಸುರಕ್ಷಿತ ವಿಲೇವಾರಿ, ಮರುಬಳಕೆ ಮತ್ತು ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿಯಲ್ಲಿ ಸಹಾಯ ಮಾಡಲು ಸಿದ್ಧನಿದ್ದೇನೆ."}[lang])
    if re.search(r"\b(i have a doubt|have a doubt|can i ask|ask you something)\b|ನನಗೆ ಒಂದು ಸಂದೇಹ|एक सवाल", query):
        return _reply({"en": "Of course. Ask about a waste item, segregation, safe packing, recycling or collection timing.", "hi": "बिल्कुल। किसी वस्तु, कचरा अलग करने, सुरक्षित पैकिंग, रीसाइक्लिंग या संग्रह समय के बारे में पूछें।", "kn": "ಖಂಡಿತ. ತ್ಯಾಜ್ಯ ವಸ್ತು, ವಿಂಗಡಣೆ, ಸುರಕ್ಷಿತ ಪ್ಯಾಕಿಂಗ್, ಮರುಬಳಕೆ ಅಥವಾ ಸಂಗ್ರಹ ಸಮಯದ ಬಗ್ಗೆ ಕೇಳಿ."}[lang])
    if any(term in query for term in ("compost", "composting", "ಗೊಬ್ಬರ", "खाद")):
        return _reply(FAQ_RESPONSES["compost"][lang], "guidance")
    if any(term in query for term in ("offline", "sync", "buffer", "ಆಫ್‌ಲೈನ್", "ಸಿಂಕ್", "ऑफ़लाइन", "सिंक")):
        return _reply(FAQ_RESPONSES["offline"][lang], "guidance")
    if any(term in query for term in ("request collection", "book pickup", "book collection", "how to request", "pickup request", "ಸಂಗ್ರಹ ಕೇಳುವುದು", "कलेक्शन अनुरोध")):
        return _reply(FAQ_RESPONSES["pickup"][lang], "guidance")

    if any(term in query for term in ("schedule", "timing", "collection day", "pickup day", "when is collection", "collected", "ಕಲೆಕ್ಷನ್", "ವೇಳಾಪಟ್ಟಿ", "ಸಂಗ್ರಹ ಸಮಯ", "ಸಂಗ್ರಹ", "ಯಾವಾಗ", "समय", "कब", "कलेक्शन")):
        if any(term in query for term in ("wet", "organic", "ಹಸಿ", "गीला")):
            return _reply(FAQ_RESPONSES["schedule"][lang] if lang != "en" else "Wet waste is collected Monday, Wednesday and Friday, 7:00–9:00 AM.", "schedule")
        if any(term in query for term in ("dry", "ಒಣ", "सूखा")):
            return _reply({"en": "Dry waste is collected Tuesday and Saturday, 9:00–11:00 AM.", "hi": "सूखा कचरा मंगलवार और शनिवार, सुबह 9:00–11:00 बजे एकत्र किया जाता है।", "kn": "ಒಣ ಕಸವನ್ನು ಮಂಗಳವಾರ ಮತ್ತು ಶನಿವಾರ ಬೆಳಿಗ್ಗೆ 9:00–11:00 ಗಂಟೆಗೆ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ."}[lang], "schedule")
        if any(term in query for term in ("hazard", "battery", "e-waste", "ewaste", "ಅಪಾಯಕಾರಿ", "बैटरी", "खतरनाक")):
            return _reply({"en": "Hazardous and e-waste are collected Thursday, 10:00 AM–12:00 PM.", "hi": "खतरनाक और ई-कचरा गुरुवार, सुबह 10:00–दोपहर 12:00 बजे एकत्र किया जाता है।", "kn": "ಅಪಾಯಕಾರಿ ಮತ್ತು ಇ-ತ್ಯಾಜ್ಯವನ್ನು ಗುರುವಾರ ಬೆಳಿಗ್ಗೆ 10:00–ಮಧ್ಯಾಹ್ನ 12:00 ಗಂಟೆಗೆ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ."}[lang], "schedule")
        return _reply(_schedule_reply(lang), "schedule")

    if re.search(r"\b(who are you|what can you do|how can you help|help me|your name)\b|ನೀವು ಏನು|आप क्या कर", query):
        return _reply({"en": "I can classify common household waste, explain safe segregation and disposal, suggest reuse/recycling steps, and share the collection schedule. I use a built-in rule-based catalogue, so I may ask for more detail when an item is unfamiliar.",
                       "hi": "मैं सामान्य घरेलू कचरे का वर्गीकरण, सुरक्षित पृथक्करण और निपटान, पुन: उपयोग/रीसाइक्लिंग के सुझाव तथा संग्रह समय बता सकता हूँ। मैं नियम-आधारित सूची का उपयोग करता हूँ और अपरिचित वस्तु पर अधिक जानकारी पूछ सकता हूँ।",
                       "kn": "ನಾನು ಸಾಮಾನ್ಯ ಮನೆಯ ತ್ಯಾಜ್ಯವನ್ನು ವರ್ಗೀಕರಿಸಿ, ಸುರಕ್ಷಿತ ವಿಂಗಡಣೆ ಮತ್ತು ವಿಲೇವಾರಿ, ಮರುಬಳಕೆ ಸಲಹೆಗಳು ಹಾಗೂ ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿಯನ್ನು ತಿಳಿಸಬಹುದು. ಪರಿಚಯವಿಲ್ಲದ ವಸ್ತುವಿನ ಬಗ್ಗೆ ಹೆಚ್ಚಿನ ವಿವರ ಕೇಳಬಹುದು."}[lang])

    if re.search(r"\b(my request|request status|my pickup|my collection status|when is my collection)\b", query):
        if user_context and user_context.get("authenticated"):
            requests = user_context.get("recent_requests") or []
            if not requests:
                return _reply({"en": "You do not have any collection requests yet. Open Request Collection from the website to submit one.", "hi": "आपने अभी तक कोई संग्रह अनुरोध नहीं किया है। वेबसाइट पर Request Collection खोलकर अनुरोध भेजें।", "kn": "ನೀವು ಇನ್ನೂ ಯಾವುದೇ ಸಂಗ್ರಹ ವಿನಂತಿ ಸಲ್ಲಿಸಿಲ್ಲ. ವೆಬ್‌ಸೈಟ್‌ನಲ್ಲಿ Request Collection ತೆರೆಯಿರಿ."}[lang], "app_aware")
            latest = requests[0]
            return _reply({"en": f"Your latest request is {latest.get('waste_type', 'waste')} for {latest.get('collection_date', 'an unspecified date')}, {latest.get('scheduled_time') or 'standard time'}. Current status: {latest.get('status', 'Unknown')}.",
                            "hi": f"आपका नवीनतम अनुरोध {latest.get('waste_type', 'कचरा')} के लिए {latest.get('collection_date', 'निर्धारित तारीख')} को है। समय: {latest.get('scheduled_time') or 'सामान्य समय'}। स्थिति: {latest.get('status', 'अज्ञात')}।",
                            "kn": f"ನಿಮ್ಮ ಇತ್ತೀಚಿನ ವಿನಂತಿ {latest.get('waste_type', 'ತ್ಯಾಜ್ಯ')} ಗಾಗಿ {latest.get('collection_date', 'ನಿಗದಿತ ದಿನಾಂಕ')} ರಂದು ಇದೆ. ಸಮಯ: {latest.get('scheduled_time') or 'ಸಾಮಾನ್ಯ ಸಮಯ'}. ಸ್ಥಿತಿ: {latest.get('status', 'ಗೊತ್ತಿಲ್ಲ')}."}[lang], "app_aware")
        return _reply({"en": "Please sign in to your resident account to view your personal collection request status.", "hi": "अपने संग्रह अनुरोध की स्थिति देखने के लिए कृपया अपने निवासी खाते में लॉगिन करें।", "kn": "ನಿಮ್ಮ ಸಂಗ್ರಹ ವಿನಂತಿಯ ಸ್ಥಿತಿಯನ್ನು ನೋಡಲು ದಯವಿಟ್ಟು ನಿಮ್ಮ ನಿವಾಸಿ ಖಾತೆಗೆ ಲಾಗಿನ್ ಮಾಡಿ."}[lang], "app_aware")

    if re.search(r"\b(mix wet and dry|mix waste|same bin|one bin|together)\b", query):
        return _reply({"en": "Do not mix wet and dry waste. Food moisture contaminates paper and cardboard, while plastic can spoil compost. Keep wet waste in the green bin and clean, dry recyclables in the blue bin.",
                       "hi": "गीले और सूखे कचरे को न मिलाएं। भोजन की नमी कागज और गत्ते को खराब करती है तथा प्लास्टिक खाद को दूषित कर सकता है। गीला कचरा हरे और साफ सूखा पुनर्चक्रण योग्य कचरा नीले डिब्बे में रखें।",
                       "kn": "ಹಸಿ ಮತ್ತು ಒಣ ಕಸವನ್ನು ಮಿಶ್ರಣ ಮಾಡಬೇಡಿ. ಆಹಾರದ ತೇವಾಂಶ ಕಾಗದ ಮತ್ತು ಕಾರ್ಡ್‌ಬೋರ್ಡ್ ಹಾಳುಮಾಡುತ್ತದೆ. ಹಸಿ ಕಸವನ್ನು ಹಸಿರು ಬುಟ್ಟಿಯಲ್ಲಿ ಮತ್ತು ಸ್ವಚ್ಛ ಒಣ ಮರುಬಳಕೆ ವಸ್ತುಗಳನ್ನು ನೀಲಿ ಬುಟ್ಟಿಯಲ್ಲಿ ಇಡಿ."}[lang])

    if re.search(r"\b(what is wet waste|wet waste examples|what goes in green bin)\b|ಹಸಿ ಕಸ ಎಂದರೇನು|गीला कचरा क्या", query):
        return _reply({"en": "Wet waste includes fruit and vegetable peels, leftover food, tea leaves, coffee grounds, eggshells and garden waste. Put it in the green bin without a plastic bag; collection is Monday, Wednesday and Friday, 7:00–9:00 AM.",
                       "hi": "गीले कचरे में फल-सब्जियों के छिलके, बचा हुआ भोजन, चायपत्ती, कॉफी के अवशेष, अंडे के छिलके और बगीचे का कचरा शामिल है। इसे बिना प्लास्टिक बैग के हरे डिब्बे में डालें। संग्रह सोमवार, बुधवार और शुक्रवार सुबह 7–9 बजे है।",
                       "kn": "ಹಸಿ ಕಸದಲ್ಲಿ ಹಣ್ಣು-ತರಕಾರಿ ಸಿಪ್ಪೆ, ಉಳಿದ ಆಹಾರ, ಚಹಾ ಎಲೆ, ಕಾಫಿ ಪುಡಿ, ಮೊಟ್ಟೆ ಚಿಪ್ಪು ಮತ್ತು ತೋಟದ ಕಸ ಸೇರಿವೆ. ಪ್ಲಾಸ್ಟಿಕ್ ಚೀಲವಿಲ್ಲದೆ ಹಸಿರು ಬುಟ್ಟಿಗೆ ಹಾಕಿ. ಸಂಗ್ರಹ ಸೋಮ, ಬುಧ, ಶುಕ್ರ ಬೆಳಿಗ್ಗೆ 7–9 ಗಂಟೆ."}[lang])
    if re.search(r"\b(what is dry waste|dry waste examples|what goes in blue bin)\b|ಒಣ ಕಸ ಎಂದರೇನು|सूखा कचरा क्या", query):
        return _reply({"en": "Dry waste includes clean, dry paper, cardboard, plastic bottles, metal cans, glass jars and textiles. Rinse containers and let them dry before placing them in the blue bin. Collection is Tuesday and Saturday, 9:00–11:00 AM.",
                       "hi": "सूखे कचरे में साफ और सूखा कागज, गत्ता, प्लास्टिक बोतलें, धातु के डिब्बे, कांच के जार और कपड़े शामिल हैं। कंटेनर धोकर सुखाएं और नीले डिब्बे में डालें। संग्रह मंगलवार और शनिवार सुबह 9–11 बजे है।",
                       "kn": "ಒಣ ಕಸದಲ್ಲಿ ಸ್ವಚ್ಛ ಕಾಗದ, ಕಾರ್ಡ್‌ಬೋರ್ಡ್, ಪ್ಲಾಸ್ಟಿಕ್ ಬಾಟಲಿ, ಲೋಹದ ಡಬ್ಬಿ, ಗಾಜಿನ ಜಾರ್ ಮತ್ತು ಬಟ್ಟೆಗಳು ಸೇರಿವೆ. ತೊಳೆದು ಒಣಗಿಸಿ ನೀಲಿ ಬುಟ್ಟಿಗೆ ಹಾಕಿ. ಸಂಗ್ರಹ ಮಂಗಳವಾರ ಮತ್ತು ಶನಿವಾರ ಬೆಳಿಗ್ಗೆ 9–11 ಗಂಟೆ."}[lang])

    # Resolve short follow-up prompts from the recent conversation without a model.
    if history and re.search(r"\b(it|this|that|more|examples|why|how about|what about|can i|when)\b", query):
        prior = " ".join(str(turn.get("text", "")) for turn in history[-4:] if isinstance(turn, dict)).lower()
        if "wet waste" in prior or "ಹಸಿ ಕಸ" in prior or "गीला कचरा" in prior:
            if re.search(r"\b(example|examples|more)\b", query):
                follow = {"en": "Examples of wet waste include fruit and vegetable peels, leftover cooked food, tea leaves, coffee grounds and eggshells. Keep them out of plastic bags and use the green bin.", "hi": "गीले कचरे के उदाहरण हैं फल-सब्जियों के छिलके, बचा हुआ भोजन, चायपत्ती, कॉफी के अवशेष और अंडे के छिलके। इन्हें प्लास्टिक बैग से निकालकर हरे डिब्बे में डालें।", "kn": "ಹಸಿ ಕಸದ ಉದಾಹರಣೆಗಳು ಹಣ್ಣು-ತರಕಾರಿ ಸಿಪ್ಪೆ, ಉಳಿದ ಆಹಾರ, ಚಹಾ ಎಲೆ, ಕಾಫಿ ಪುಡಿ ಮತ್ತು ಮೊಟ್ಟೆ ಚಿಪ್ಪು. ಪ್ಲಾಸ್ಟಿಕ್ ಚೀಲವಿಲ್ಲದೆ ಹಸಿರು ಬುಟ್ಟಿಗೆ ಹಾಕಿ."}[lang]
                return _reply(follow, "context_followup")
            if re.search(r"\b(compost|paper bag|plastic bag|how)\b", query):
                follow = {"en": "Yes, most fruit and vegetable scraps can be composted. Remove any plastic bag first; a small amount of clean paper may be compostable, depending on your compost system.", "hi": "हाँ, अधिकांश फल-सब्जियों के अवशेषों से खाद बनाई जा सकती है। पहले प्लास्टिक बैग हटा दें; साफ कागज की थोड़ी मात्रा आपके कम्पोस्ट सिस्टम के अनुसार डाली जा सकती है।", "kn": "ಹೌದು, ಹೆಚ್ಚಿನ ಹಣ್ಣು-ತರಕಾರಿ ಅವಶೇಷಗಳಿಂದ ಗೊಬ್ಬರ ಮಾಡಬಹುದು. ಮೊದಲು ಪ್ಲಾಸ್ಟಿಕ್ ಚೀಲ ತೆಗೆದುಹಾಕಿ; ಸ್ವಚ್ಛ ಕಾಗದವನ್ನು ನಿಮ್ಮ ಗೊಬ್ಬರ ವ್ಯವಸ್ಥೆಯ ನಿಯಮದಂತೆ ಸ್ವಲ್ಪ ಸೇರಿಸಬಹುದು."}[lang]
                return _reply(follow, "context_followup")
        if "dry waste" in prior or "ಒಣ ಕಸ" in prior or "सूखा कचरा" in prior:
            follow = {"en": "Examples of dry waste include clean paper, flattened cardboard, rinsed plastic bottles, metal cans and glass jars. Keep them clean and dry for recycling.", "hi": "सूखे कचरे के उदाहरण हैं साफ कागज, चपटा गत्ता, धुली प्लास्टिक बोतलें, धातु के डिब्बे और कांच के जार। इन्हें साफ और सूखा रखें।", "kn": "ಒಣ ಕಸದ ಉದಾಹರಣೆಗಳು ಸ್ವಚ್ಛ ಕಾಗದ, ಚಪ್ಪಟೆ ಮಾಡಿದ ಕಾರ್ಡ್‌ಬೋರ್ಡ್, ತೊಳೆದ ಪ್ಲಾಸ್ಟಿಕ್ ಬಾಟಲಿ, ಲೋಹದ ಡಬ್ಬಿ ಮತ್ತು ಗಾಜಿನ ಜಾರ್. ಸ್ವಚ್ಛವಾಗಿ ಒಣಗಿಸಿ ಇಡಿ."}[lang]
            return _reply(follow, "context_followup")
        if "hazardous" in prior or "e-waste" in prior or "ಅಪಾಯಕಾರಿ" in prior or "खतरनाक" in prior:
            follow = {"en": "Keep batteries, electronics, bulbs, chemicals and medicines separate from household bins. Use an authorized hazardous/e-waste collection point; never dismantle or burn them.", "hi": "बैटरी, इलेक्ट्रॉनिक्स, बल्ब, रसायन और दवाइयों को सामान्य कचरे से अलग रखें। अधिकृत खतरनाक/ई-कचरा संग्रह केंद्र को दें; इन्हें न तोड़ें या जलाएं नहीं।", "kn": "ಬ್ಯಾಟರಿ, ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್, ಬಲ್ಬ್, ರಾಸಾಯನಿಕ ಮತ್ತು ಔಷಧಿಗಳನ್ನು ಸಾಮಾನ್ಯ ಕಸದೊಂದಿಗೆ ಮಿಶ್ರಣ ಮಾಡಬೇಡಿ. ಅಧಿಕೃತ ಅಪಾಯಕಾರಿ/ಇ-ತ್ಯಾಜ್ಯ ಕೇಂದ್ರಕ್ಕೆ ನೀಡಿ."}[lang]
            return _reply(follow, "context_followup")

    result = classify_waste_item(raw, lang=lang)
    if result.get("found"):
        return _reply(_format_structured_reply(result, lang), "classified", _suggestions(lang))
    return _reply(result["instructions"], "clarification", _suggestions(lang))


def _suggestions(lang: str) -> list[str]:
    if lang == "hi":
        return ["इसे कैसे अलग करें?", "संग्रह का दिन क्या है?", "इसे सुरक्षित कैसे रखें?"]
    if lang == "kn":
        return ["ಇದನ್ನು ಹೇಗೆ ವಿಂಗಡಿಸಬೇಕು?", "ಸಂಗ್ರಹದ ದಿನ ಯಾವುದು?", "ಇದನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಹೇಗೆ ಇಡಬೇಕು?"]
    return ["How should I prepare it?", "When is collection day?", "How do I dispose of it safely?"]
