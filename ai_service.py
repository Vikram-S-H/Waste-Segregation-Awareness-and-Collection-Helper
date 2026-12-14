import json
import os
import re
import urllib.error
import urllib.request

from config import (
    AI_PROVIDER,
    CLAUDE_API_KEY,
    GEMINI_API_KEY,
    LOCAL_AI_MODEL,
    LOCAL_AI_URL,
    OPENAI_API_KEY,
)

# ==============================================================================
# Application & Process FAQs (routed first only when clearly process/app queries)
# ==============================================================================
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
# Compact Built-in EcoBot Seed & Offline Fallback
# (AI handles general/novel classification; this small seed guarantees known items
# and offline resilience without maintaining a bloated manual catalog.)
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


def _normalize_lang(lang: str | None) -> str:
    val = str(lang or "en").strip().lower()
    return val if val in ("en", "hi", "kn") else "en"


def _normalize(text: str | None) -> str:
    cleaned = str(text or "").lower().strip()
    cleaned = cleaned.replace("e-waste", "ewaste").replace("e waste", "ewaste")
    cleaned = (
        cleaned.replace("lapt0p", "laptop")
        .replace("labtop", "laptop")
        .replace("computr", "computer")
        .replace("batery", "battery")
        .replace("laptopcharger", "laptop charger")
    )
    cleaned = re.sub(r"[^\w\s\-\u0900-\u097f\u0c80-\u0cff]", " ", cleaned)
    return " ".join(cleaned.split())


def _display_name(text: str | None) -> str:
    words = str(text or "").strip().split()
    return " ".join(word.capitalize() for word in words) if words else "Unknown Item"


def _effective_provider(requested: str | None) -> str:
    req = str(requested or "").strip().lower()
    if req in ("local", "ollama", "hybrid", "auto", "claude", "openai", "chatgpt", "gemini"):
        return req
    cfg = str(AI_PROVIDER or "local").strip().lower()
    return cfg if cfg in ("local", "ollama", "hybrid", "auto", "claude", "openai", "chatgpt", "gemini") else "local"


def _extract_concrete_items(query: str) -> list[str]:
    """Finds known concrete waste items in natural-language text (avoiding schedule-FAQ hijack)."""
    found: list[str] = []
    remaining = query
    for marker in MULTI_ITEM_SEED_MARKERS:
        pattern = (
            r"(?:^|\b)" + re.escape(marker) + r"(?:\b|$)"
            if marker.isascii()
            else re.escape(marker)
        )
        if re.search(pattern, remaining):
            found.append(marker)
            remaining = re.sub(pattern, " ", remaining)
    return found


def _faq_answer(message: str, lang: str) -> str | None:
    """
    Routes clearly application/process questions to FAQs.
    Concrete waste items must NOT be swallowed by collection-schedule FAQ matching.
    """
    query = _normalize(message)
    if not query:
        return None

    # App workflow / process questions take precedence even if a word like 'book' appears.
    if re.search(r"\b(book\s+(a\s+)?(pickup|collection|slot|request)|request\s+(a\s+)?(pickup|collection)|how\s+to\s+request|cancel\s+request)\b", query):
        return FAQ_RESPONSES["pickup"].get(lang, FAQ_RESPONSES["pickup"]["en"])

    if re.search(r"\b(how\s+to\s+(make\s+)?compost|composting\s+tips|make\s+compost)\b", query):
        return FAQ_RESPONSES["compost"].get(lang, FAQ_RESPONSES["compost"]["en"])

    if re.search(r"\b(offline|sync|buffer)\b", query) and not _extract_concrete_items(query):
        return FAQ_RESPONSES["offline"].get(lang, FAQ_RESPONSES["offline"]["en"])

    # Collection-schedule FAQ ONLY when no concrete waste item is being asked about.
    if _extract_concrete_items(query):
        return None

    if any(
        term in query
        for term in (
            "schedule", "timing", "timings", "when is", "when are", "collection window",
            "collected", "कब", "वक्त", "समय", "ವೇಳಾಪಟ್ಟಿ", "ಸಂಗ್ರಹ", "ಕಬ",
        )
    ):
        return FAQ_RESPONSES["schedule"].get(lang, FAQ_RESPONSES["schedule"]["en"])

    return None


def _match_seed_category(query: str) -> tuple[str | None, str]:
    """Matches known seed waste items and modifiers; returns (category_key | None, matched_tip_key)."""
    if not query:
        return None, ""

    if any(term in query for term in ("broken mirror", "mirror")):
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
        tip = "silicone" if "silicone" in query else ("pyrex" if "pyrex" in query else "borosilicate")
        return "non_recyclable", tip

    for cat_key in ("hazardous", "non_recyclable", "wet", "dry"):
        for kw in KNOWLEDGE_BASE[cat_key]["keywords"]:
            pattern = (
                r"(?:^|\b)" + re.escape(kw) + r"s?(?:\b|$)"
                if kw.isascii()
                else re.escape(kw)
            )
            if re.search(pattern, query):
                tip_key = kw if kw in ITEM_SPECIFIC_TIPS else ""
                return cat_key, tip_key

    return None, ""


def _build_classification_payload(
    item_display: str,
    category_key: str,
    lang: str,
    instructions_override: str = "",
    tip_key: str = "",
    confidence: float = 0.9,
    provider: str = "ecobot-local",
) -> dict:
    if category_key not in KNOWLEDGE_BASE:
        category_key = "dry"
    profile = KNOWLEDGE_BASE[category_key]
    category_label = profile["category"].get(lang, profile["category"]["en"])
    days = profile["days"].get(lang, profile["days"]["en"])
    instructions = (
        instructions_override.strip()
        or ITEM_SPECIFIC_TIPS.get(tip_key, "")
        or profile["instructions"].get(lang, profile["instructions"]["en"])
    )

    q_lower = item_display.lower()
    expert_subcategory = category_label
    reason = "Classified based on material composition and municipal waste-handling safety."
    reuse_tip = ""
    clarifying_question = ""

    if any(t in q_lower for t in ("laptop", "computer", "phone", "mobile", "tablet", "monitor", "tv", "printer", "router", "charger", "e-waste", "ewaste")):
        expert_subcategory = "E-Waste (Hazardous Electronic Waste)"
        reason = "Contains circuit boards, heavy metals, or lithium batteries that leach toxins in landfills."
        reuse_tip = "If still working, consider donating, repairing, or trading in before recycling."
    elif any(t in q_lower for t in ("diaper", "sanitary", "pad", "tampon", "wet wipe", "mask")):
        expert_subcategory = "Sanitary / Hygiene Waste"
        reason = "Contaminated hygiene items cannot be composted or recycled safely and require sealed disposal."
    elif any(t in q_lower for t in ("medicine", "syringe", "needle", "bandage", "biomedical")):
        expert_subcategory = "Biomedical / Pharmaceutical Waste"
        reason = "Poses infection, sharps-injury, or chemical-contamination risks to sanitation workers."
    elif category_key == "wet":
        reason = "Organic, biodegradable material that breaks down naturally into nutrient-rich compost."
        reuse_tip = "Ideal for home or community composting instead of landfilling."
    elif category_key == "dry":
        expert_subcategory = "Dry Recyclable Waste"
        reason = "Clean, dry material that can be sorted and reprocessed into new products."
        reuse_tip = "Clean containers or wearable items can also be reused or donated."
    elif category_key == "hazardous":
        reason = "Contains toxic, flammable, corrosive, or reactive substances requiring authorized handling."
    elif category_key == "non_recyclable":
        expert_subcategory = "Non-Recyclable / Residual Waste"
        reason = "Composite, soiled, or non-recoverable material that contaminates recycling or compost streams."

    if q_lower in ("glass", "oil", "box", "cup", "bag", "bottle"):
        clarifying_question = (
            f"Note: If your '{item_display}' is broken, food-soiled, or contaminated with chemicals, handling changes—let me know its exact condition."
        )

    return {
        "found": True,
        "item": item_display,
        "category": category_label,
        "expert_category": expert_subcategory,
        "category_key": category_key,
        "badge_class": profile["badge_class"],
        "icon": profile["icon"],
        "days": days,
        "collection_window": days,
        "instructions": instructions,
        "reason": reason,
        "reuse_tip": reuse_tip,
        "clarifying_question": clarifying_question,
        "local_guidance_note": "Follow local municipal segregation rules if your ward specifies a separate drop-off bin.",
        "confidence": confidence,
        "provider": provider,
    }


def _resolve_ollama_model(host: str) -> str:
    configured = (LOCAL_AI_MODEL or os.getenv("OLLAMA_MODEL", "")).strip()
    if configured:
        return configured
    try:
        req = urllib.request.Request(f"{host}/api/tags", method="GET")
        with urllib.request.urlopen(req, timeout=0.6) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            models = data.get("models") or []
            if models and isinstance(models[0], dict) and models[0].get("name"):
                return str(models[0]["name"])
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError, OSError):
        pass
    return "llama3.2"


def _build_ai_system_prompt(lang: str) -> str:
    language_names = {"en": "English", "hi": "Hindi", "kn": "natural Kannada"}
    language_name = language_names.get(_normalize_lang(lang), "English")
    return (
        "You are Waste Helper's senior municipal waste-management expert. Give accurate, practical, safety-first guidance for residents. "
        f"Reply only in {language_name}. For Kannada, use correct everyday Kannada script and grammar, not English words with Kannada-like spelling. "
        "Use this structure when applicable: (1) category, (2) preparation steps, (3) disposal or reuse steps, (4) exact collection window, "
        "and (5) one short follow-up question if important information is missing. Never guess uncertain facts; explain uncertainty briefly. "
        "When a waste item is mixed or contaminated, state how to separate it safely. Do not encourage dumping, burning, drains, or loose household-bin disposal for hazardous or sanitary waste. "
        "Classify items into exactly one municipal stream: wet (green); dry (blue); hazardous/e-waste (Thursday); or non-recyclable/special waste. "
        "Use local project schedules: Wet Waste Monday, Wednesday and Friday 7:00-9:00 AM; Dry Waste Tuesday and Saturday 9:00-11:00 AM; "
        "Hazardous/E-Waste Thursday 10:00 AM-12:00 PM. If local municipal rules may differ, say to confirm with the local collector."
    )


def _expert_suggestions(lang: str, item: str = "") -> list[str]:
    lang = _normalize_lang(lang)
    if lang == "kn":
        return [
            "ಇದನ್ನು ಹೇಗೆ ಬೇರ್ಪಡಿಸುವುದು?",
            "ಇದಕ್ಕಾಗಿ ಸಂಗ್ರಹಣಾ ದಿನ ಯಾವುದು?",
            "ಸುರಕ್ಷಿತವಾಗಿ ಪ್ಯಾಕ್ ಮಾಡುವ ವಿಧಾನ",
        ]
    if lang == "hi":
        return [
            "इसे अलग कैसे करें?",
            "इसके लिए संग्रह का दिन कौन-सा है?",
            "इसे सुरक्षित तरीके से पैक करें",
        ]
    return [
        "How should I prepare this?",
        "When is collection day?",
        "How do I pack it safely?",
    ]


def _smart_suggestions(message: str, lang: str) -> list[str]:
    lang = _normalize_lang(lang)
    q = _normalize(message)
    if lang == "kn":
        if re.search(r"battery|batteries|ಬ್ಯಾಟರಿ", q):
            return ["ಬ್ಯಾಟರಿಯನ್ನು ಹೇಗೆ ಪ್ಯಾಕ್ ಮಾಡುವುದು?", "ಸಂಗ್ರಹಣೆ ದಿನ ಯಾವುದು?", "ಸುರಕ್ಷಿತ ವಿಲೇವಾರಿ ಕೇಂದ್ರ ಎಲ್ಲಿ?"]
        if re.search(r"plastic|bottle|ಪ್ಲಾಸ್ಟಿಕ್|ಬಾಟಲ್", q):
            return ["ಬಾಟಲ್‌ಗಳನ್ನು ತೊಳೆಯುವುದು ಹೇಗೆ?", "ಲೇಬಲ್ ಅಥವಾ ಮುಚ್ಚಳ ಬೇರ್ಪಡಿಸುವುದೇ?", "ಒಣ ಕಸ ಸಂಗ್ರಹ ದಿನ ಯಾವುದು?"]
        if re.search(r"food|kitchen|banana|ಹಣ್ಣು|ಆಹಾರ|ಅಡುಗೆ", q):
            return ["ಗೊಬ್ಬರ ತಯಾರಿಸಬಹುದೇ?", "ಪ್ಲಾಸ್ಟಿಕ್ ಚೀಲ ಬಳಸಬಹುದೇ?", "ಹಸಿ ಕಸ ಸಂಗ್ರಹ ಸಮಯ ಯಾವುದು?"]
        if re.search(r"computer|phone|mobile|laptop|ಕಂಪ್ಯೂಟರ್|ಮೊಬೈಲ್|ಲ್ಯಾಪ್ಟಾಪ್", q):
            return ["ಡೇಟಾ ಅಳಿಸಬೇಕೇ?", "ಬ್ಯಾಟರಿ ತೆಗೆಯಬೇಕೇ?", "ಇ-ತ್ಯಾಜ್ಯ ವಿಲೇವಾರಿ ಹೇಗೆ?"]
        return ["ಈ ವಸ್ತುವನ್ನು ಹೇಗೆ ಬೇರ್ಪಡಿಸುವುದು?", "ಸಂಗ್ರಹಣೆ ದಿನ ಯಾವುದು?", "ಸುರಕ್ಷಿತವಾಗಿ ಪ್ಯಾಕ್ ಮಾಡುವ ವಿಧಾನ"]
    if lang == "hi":
        if re.search(r"battery|बैटरी", q):
            return ["बैटरी को सुरक्षित पैक कैसे करें?", "संग्रह का दिन कौन-सा है?", "सूजी हुई बैटरी में क्या करें?"]
        if re.search(r"plastic|bottle|प्लास्टिक|बोतल", q):
            return ["बोतल धोकर सुखाएं?", "ढक्कन अलग करना है?", "सूखा-कचरा संग्रह कब है?"]
        if re.search(r"food|kitchen|खाना|किचन", q):
            return ["क्या इसे कंपोस्ट कर सकते हैं?", "प्लास्टिक बैग हटाना है?", "गीला-कचरा समय क्या है?"]
        return ["इस वस्तु को अलग कैसे करें?", "संग्रह का दिन कौन-सा है?", "इसे सुरक्षित तरीके से पैक करें"]
    if re.search(r"battery|batteries", q):
        return ["How should I pack the battery?", "When should I hand it over?", "What if the battery is swollen?"]
    if re.search(r"plastic|bottle|cardboard|milk packet", q):
        return ["Should I rinse and dry it?", "Should labels or caps be removed?", "What is the dry-waste collection day?"]
    if re.search(r"food|kitchen|banana|organic|compost", q):
        return ["Can I compost this at home?", "Should I use a plastic bag?", "What is the wet-waste collection time?"]
    if re.search(r"computer|phone|mobile|laptop|e-waste", q):
        return ["Should personal data be wiped?", "Should the battery be removed?", "How is e-waste handed over?"]
    return ["How should I prepare this item?", "When is collection day?", "How do I pack it safely?"]


def _call_ollama(message: str, lang: str, system_prompt: str | None = None, images: list[str] | None = None, history: list[dict] | None = None) -> str | None:
    host = (os.getenv("OLLAMA_HOST") or LOCAL_AI_URL or "http://127.0.0.1:11434").rstrip("/")
    model = (os.getenv("OLLAMA_VISION_MODEL", "").strip() if images else "") or _resolve_ollama_model(host)
    user_msg: dict = {"role": "user", "content": f"Language={lang}; Query={message}"}
    if images:
        user_msg["images"] = images

    conversation_messages = [{"role": "system", "content": system_prompt or _build_ai_system_prompt(lang)}]
    for turn in (history or [])[-8:]:
        role = turn.get("role") if isinstance(turn, dict) else None
        text = str(turn.get("text", "") if isinstance(turn, dict) else "").strip()
        if role in ("user", "bot") and text:
            conversation_messages.append({"role": "user" if role == "user" else "assistant", "content": text[:800]})
    conversation_messages.append(user_msg)

    payload = json.dumps({
        "model": model,
        "stream": False,
        "messages": conversation_messages,
    }).encode("utf-8")

    req = urllib.request.Request(
        f"{host}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=1.5) as response:
            data = json.loads(response.read().decode("utf-8"))
            content = data.get("message", {}).get("content", "")
            return content.strip() or None
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError, OSError):
        return None


def _call_cloud_ai(message: str, lang: str, provider: str, history: list[dict] | None = None) -> tuple[str | None, str]:
    """Optional cloud AI fallbacks when keys are explicitly configured."""
    claude_key = os.getenv("CLAUDE_API_KEY") or CLAUDE_API_KEY
    openai_key = os.getenv("OPENAI_API_KEY") or OPENAI_API_KEY
    gemini_key = os.getenv("GEMINI_API_KEY") or GEMINI_API_KEY

    if provider in ("claude", "hybrid", "auto") and claude_key:
        try:
            payload = json.dumps({
                "model": "claude-3-5-haiku-latest",
                "max_tokens": 280,
                "system": _build_ai_system_prompt(lang),
                "messages": [{"role": "user", "content": message}],
            }).encode("utf-8")
            req = urllib.request.Request(
                "https://api.anthropic.com/v1/messages",
                data=payload,
                headers={
                    "Content-Type": "application/json",
                    "x-api-key": claude_key,
                    "anthropic-version": "2023-06-01",
                },
            )
            with urllib.request.urlopen(req, timeout=4) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                text = data.get("content", [{}])[0].get("text", "").strip()
                if text:
                    return text, "claude"
        except Exception:
            pass

    if provider in ("openai", "chatgpt", "hybrid", "auto") and openai_key:
        try:
            payload = json.dumps({
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": _build_ai_system_prompt(lang)},
                    {"role": "user", "content": message},
                ],
                "max_tokens": 280,
            }).encode("utf-8")
            req = urllib.request.Request(
                "https://api.openai.com/v1/chat/completions",
                data=payload,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {openai_key}",
                },
            )
            with urllib.request.urlopen(req, timeout=4) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                text = data.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
                if text:
                    return text, "openai"
        except Exception:
            pass

    if provider in ("gemini", "hybrid", "auto") and gemini_key:
        try:
            model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={gemini_key}"
            prompt = f"{_build_ai_system_prompt(lang)}\n\nUser query: {message}"
            payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=4) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                text = data.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "").strip()
                if text:
                    return text, "gemini"
        except Exception:
            pass

    return None, ""


def _parse_json_block(raw_text: str | None) -> dict | None:
    if not raw_text:
        return None
    match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if not match:
        return None
    try:
        parsed = json.loads(match.group(0))
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        return None


def classify_waste_item(item: str, lang: str = "en", provider: str | None = None) -> dict:
    """
    AI-first waste classifier:
    - Known EcoBot seed items are grounded so they are never misclassified or marked novel.
    - Unlisted materials/items delegate to Local Ollama AI (and optional cloud fallback),
      with EcoBot's built-in local classification as the final offline fallback.
    """
    lang = _normalize_lang(lang)
    query = _normalize(item)
    if not query or not re.search(r"[a-zA-Z0-9\u0900-\u097f\u0c80-\u0cff]", query):
        return {
            "found": False,
            "item": str(item or "").strip() or "Item",
            "category": "Input Check Required",
            "category_key": "non_recyclable",
            "icon": "🤖",
            "badge_class": "cat-non",
            "days": "Refer to Weekly Schedule",
            "collection_window": "Refer to Weekly Schedule",
            "instructions": "Please enter a valid waste item or material name.",
            "confidence": 0.0,
            "provider": "ecobot-built-in",
        }

    item_name = _display_name(item)
    matched_cat, tip_key = _match_seed_category(query)
    if matched_cat:
        return _build_classification_payload(
            item_name,
            matched_cat,
            lang,
            tip_key=tip_key,
            confidence=0.92,
            provider="ecobot-local",
        )

    # Item/material is not in the compact seed -> ask AI (Ollama offline-first, then optional cloud)
    eff_provider = _effective_provider(provider)
    json_prompt = (
        f"Classify this waste item/material: '{item}'. Reply ONLY with valid JSON: "
        '{"category_key": "wet|dry|hazardous|non_recyclable", "instructions": "<concise disposal tip in '
        + lang
        + '>"}'
    )
    if eff_provider in ("local", "ollama", "hybrid", "auto"):
        ai_raw = _call_ollama(json_prompt, lang, system_prompt="Return only strict JSON for municipal waste segregation.")
        parsed = _parse_json_block(ai_raw)
        if parsed and parsed.get("category_key") in KNOWLEDGE_BASE:
            return _build_classification_payload(
                item_name,
                parsed["category_key"],
                lang,
                instructions_override=str(parsed.get("instructions", "")),
                confidence=0.85,
                provider="ollama",
            )

    if eff_provider in ("hybrid", "auto", "claude", "openai", "chatgpt", "gemini"):
        cloud_raw, cloud_name = _call_cloud_ai(json_prompt, lang, eff_provider)
        parsed = _parse_json_block(cloud_raw)
        if parsed and parsed.get("category_key") in KNOWLEDGE_BASE:
            return _build_classification_payload(
                item_name,
                parsed["category_key"],
                lang,
                instructions_override=str(parsed.get("instructions", "")),
                confidence=0.85,
                provider=cloud_name,
            )

    # Final online/offline professional fallback: classify by material rules, but never
    # invent a waste category for greetings or unrelated text.
    heuristic_cat, heuristic_tip = _professional_heuristic_category(query)
    if heuristic_cat:
        specific_tip = ITEM_SPECIFIC_PRO_GUIDANCE.get(heuristic_tip, "")
        return _build_classification_payload(
            item_name,
            heuristic_cat,
            lang,
            instructions_override=specific_tip,
            tip_key=heuristic_tip,
            confidence=0.72,
            provider="ecobot-professional",
        )

    if _is_non_waste_query(query):
        return {
            "found": False,
            "is_waste": False,
            "item": item_name,
            "category": "No Waste Item Detected",
            "category_key": "non_recyclable",
            "icon": "💬",
            "badge_class": "cat-non",
            "days": "No pickup scheduled",
            "collection_window": "No pickup scheduled",
            "instructions": "This does not appear to be a waste item. Enter a material or object name (for example, 'battery', 'banana peel', or 'plastic bottle') for disposal guidance.",
            "confidence": 0.95,
            "provider": "ecobot-professional",
        }

    return {
        "found": False,
        "is_waste": False,
        "item": item_name,
        "category": "Item Needs More Information",
        "category_key": "non_recyclable",
        "icon": "🔎",
        "badge_class": "cat-non",
        "days": "Refer to municipal guidance",
        "collection_window": "Refer to municipal guidance",
        "instructions": "I could not identify this item confidently. Add the material, condition, size, or whether it is electronic, sharp, soiled, or liquid.",
        "confidence": 0.25,
        "provider": "ecobot-professional",
    }


def classify_waste_image(image_b64: str, filename: str = "", lang: str = "en", provider: str | None = None) -> dict:
    """
    Image-based waste classification:
    - Uses local Ollama vision model when available.
    - Falls back to strict known-item filename recognition; never invents waste on empty/random photos.
    """
    lang = _normalize_lang(lang)
    clean_b64 = re.sub(r"^data:image/[a-zA-Z0-9.+-]+;base64,", "", str(image_b64 or "").strip())
    eff_provider = _effective_provider(provider)

    if clean_b64 and eff_provider in ("local", "ollama", "hybrid", "auto"):
        vision_prompt = (
            "Inspect this image. If it contains waste or a recyclable/disposable item, reply ONLY with JSON: "
            '{"is_waste": true, "item": "<short name>", "category_key": "wet|dry|hazardous|non_recyclable", '
            f'"instructions": "<concise tip in {lang}>"}}. '
            'If there is NO waste item to classify, reply ONLY with {"is_waste": false}.'
        )
        ai_raw = _call_ollama(
            vision_prompt,
            lang,
            system_prompt="You are a waste-inspection vision assistant. Respond only with JSON.",
            images=[clean_b64],
        )
        parsed = _parse_json_block(ai_raw)
        if parsed is not None:
            if not parsed.get("is_waste"):
                return {
                    "found": False,
                    "is_waste": False,
                    "item": "Photo Scan Result",
                    "category": "No Waste Detected",
                    "badge_class": "cat-non",
                    "icon": "❓",
                    "days": "No pickup scheduled",
                    "collection_window": "No pickup scheduled",
                    "instructions": "The uploaded image does not appear to contain waste material.",
                    "provider": "ollama-vision",
                }
            cat_key = parsed.get("category_key")
            if cat_key in KNOWLEDGE_BASE:
                return _build_classification_payload(
                    _display_name(parsed.get("item") or "Scanned Waste Item"),
                    cat_key,
                    lang,
                    instructions_override=str(parsed.get("instructions", "")),
                    confidence=0.9,
                    provider="ollama-vision",
                )

    # Built-in offline fallback: strictly check known waste keywords in filename
    cleaned_name = _normalize(re.sub(r"\.[^/.]+$", "", str(filename or "")).replace("_", " ").replace("-", " "))
    matched_cat, tip_key = _match_seed_category(cleaned_name)
    if matched_cat:
        items = _extract_concrete_items(cleaned_name)
        label = _display_name(items[0] if items else cleaned_name)
        return _build_classification_payload(
            label,
            matched_cat,
            lang,
            tip_key=tip_key,
            confidence=0.8,
            provider="ecobot-built-in",
        )

    return {
        "found": False,
        "is_waste": False,
        "item": "Photo Scan Result",
        "category": "No Waste Detected",
        "badge_class": "cat-non",
        "icon": "❓",
        "days": "No pickup scheduled",
        "collection_window": "No pickup scheduled",
        "instructions": "No recognizable waste detected. Use a clear photo with a local vision model or enter the item name.",
        "provider": "ecobot-built-in",
    }


def _format_structured_reply(result: dict, lang: str = "en") -> str:
    item = result["item"]
    category = result["category"]
    expert_cat = result.get("expert_category") or category
    instructions = result["instructions"]
    window = result["collection_window"]
    icon = result.get("icon", "♻️")
    reason = result.get("reason", "")
    reuse_tip = result.get("reuse_tip", "")
    clarifying = result.get("clarifying_question", "")

    if lang == "hi":
        return (
            f"{icon} **{item}** — यह **{category}** की श्रेणी में आता है।\n\n"
            f"📌 **निपटान निर्देश:** {instructions}\n"
            f"⏰ **संग्रह समय:** {window}"
        )
    if lang == "kn":
        return (
            f"{icon} **{item}** — ಇದು **{category}** ವರ್ಗಕ್ಕೆ ಸೇರುತ್ತದೆ.\n\n"
            f"📌 **ವಿಲೇವಾರಿ ಸೂಚನೆ:** {instructions}\n"
            f"⏰ **ಸಂಗ್ರಹ ಅವಧಿ:** {window}"
        )

    if "Hazardous" in category and any(t in item.lower() for t in EWASTE_TERMS):
        display_cat = f"{category} / E-Waste"
    else:
        display_cat = expert_cat if category.lower() in expert_cat.lower() else f"{category} ({expert_cat})"

    lines = [f"{icon} **{item}** belongs to **{display_cat}**."]
    if reason:
        lines.append(reason)
    lines.append(f"• **Disposal Instructions:** {instructions}")
    lines.append(f"• **Collection Window:** {window}")
    if reuse_tip:
        lines.append(f"• **Reuse / eco tip:** {reuse_tip}")
    if clarifying:
        lines.append(f"• **Note:** {clarifying}")
    return "\n".join(lines)


def _conversational_and_context_reply(
    query: str,
    lang: str,
    history: list[dict] | None = None,
    user_context: dict | None = None,
) -> dict | None:
    """Handles natural conversation, follow-up context from history, and authenticated app queries."""
    # 1. Natural greetings, thanks, goodbyes, and capabilities
    if re.fullmatch(r"(hi|hello|hey|hii+|hola|namaste|namaskara|good\s+(morning|afternoon|evening))[\s!.,?]*", query):
        replies = {
            "en": "Hello! Welcome to Waste Collection Assistant. How can I help you manage or segregate your waste today?",
            "hi": "नमस्ते! वेस्ट कलेक्शन असिस्टेंट में आपका स्वागत है। आज मैं कचरा अलग करने या संग्रह में आपकी क्या मदद कर सकता हूँ?",
            "kn": "ನಮಸ್ಕಾರ! ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಸಹಾಯಕಕ್ಕೆ ಸ್ವಾಗತ. ಇಂದು ಕಸ ವಿಂಗಡಣೆ ಅಥವಾ ಸಂಗ್ರಹದ ಬಗ್ಗೆ ನಾನು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಲಿ?",
        }
        return {"reply": replies.get(lang, replies["en"]), "status": "conversation", "provider": "ecobot-expert", "found": True}

    if re.search(r"\b(how are you|how r u|how is it going|how's it going)\b", query):
        replies = {
            "en": "I'm doing great! I'm ready to help you with waste segregation, recycling tips, collection schedules, and pickup requests.",
            "hi": "मैं बिल्कुल ठीक हूँ! मैं कचरा अलग करने, रीसाइक्लिंग और संग्रह समय में आपकी मदद के लिए तैयार हूँ।",
            "kn": "ನಾನು ಚೆನ್ನಾಗಿದ್ದೇನೆ! ತ್ಯಾಜ್ಯ ವಿಂಗಡಣೆ, ಮರುಬಳಕೆ ಮತ್ತು ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿಯ ಬಗ್ಗೆ ನಿಮಗೆ ಸಹಾಯ ಮಾಡಲು ಸಿದ್ಧನಿದ್ದೇನೆ.",
        }
        return {"reply": replies.get(lang, replies["en"]), "status": "conversation", "provider": "ecobot-expert", "found": True}

    if re.search(r"\b(thank you|thanks|thank u|thx|dhanyawad|dhanyavaad)\b", query):
        replies = {
            "en": "You're welcome! Feel free to ask me anything else about waste management or collection requests.",
            "hi": "आपका स्वागत है! कचरा प्रबंधन से जुड़ा कोई भी प्रश्न पूछने के लिए बेझिझक लिखें।",
            "kn": "ನಿಮಗೆ ಸ್ವಾಗತ! ತ್ಯಾಜ್ಯ ನಿರ್ವಹಣೆ ಬಗ್ಗೆ ಯಾವುದೇ ಪ್ರಶ್ನೆ ಇದ್ದರೆ ಕೇಳಿ.",
        }
        return {"reply": replies.get(lang, replies["en"]), "status": "conversation", "provider": "ecobot-expert", "found": True}

    if re.fullmatch(r"(bye|goodbye|see you|take care|good night)[\s!.,?]*", query):
        return {
            "reply": "Goodbye! Thank you for keeping your community clean and green.",
            "status": "conversation",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.fullmatch(r"(ok|okay|got it|cool|nice|great|alright|fine|awesome|good)[\s!.,?]*", query):
        return {
            "reply": "Great! Let me know if you have another waste item to classify or any question about collection schedules.",
            "status": "conversation",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\b(bin color|which bin|green bin|blue bin|red bin|why segregate|benefits of segregation|3rs|reduce reuse recycle)\b", query):
        return {
            "reply": (
                "♻️ **Waste Bin Color & Segregation Guide:**\n"
                "• **Green Bin (Wet Waste):** Kitchen scraps, fruit/vegetable peels, garden leaves (compostable).\n"
                "• **Blue Bin (Dry Waste):** Clean paper, cardboard, rinsed plastic bottles, cans, glass jars (recyclable).\n"
                "• **Hazardous / E-Waste (Separate):** Batteries, bulbs, electronics, medicines, chemicals (Thursday pickup).\n"
                "Segregating at source prevents landfill contamination and increases recycling recovery!"
            ),
            "status": "expert",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\b(i have a doubt|have a doubt|doubt|can i ask|ask you something)\b", query):
        return {
            "reply": (
                "Of course! Please go ahead and ask your doubt. You can tell me any waste item name "
                "(like batteries, vegetable peels, broken glass, or old clothes), or ask about collection days, "
                "safe packing, or booking a pickup."
            ),
            "status": "conversation",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\b(mix wet and dry|mix waste|same bin|one bin|together)\b", query):
        return {
            "reply": (
                "It's best **not** to mix wet and dry waste together. Food moisture and grease contaminate paper, "
                "cardboard, and plastics so they can no longer be recycled, and plastic mixed into wet waste ruins composting. "
                "Keeping a separate **Green Bin (Wet)** and **Blue Bin (Dry)** makes both recycling and composting work smoothly!"
            ),
            "status": "expert",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\b(miss|missed|postpone|late|reschedule)\b", query) and re.search(r"\b(pickup|collection|request|slot)\b", query):
        return {
            "reply": (
                "No worries! If a pending request isn't approved before collection day, the system automatically "
                "postpones it to the next valid collection window for that waste type and notifies you on your dashboard. "
                "You can also cancel a Pending/Postponed request and submit a new one anytime."
            ),
            "status": "app_aware",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\b(what can you do|who are you|your name|help me|how can you help)\b", query):
        return {
            "reply": (
                "I can identify waste items across wet, dry, recyclable, e-waste, sanitary, biomedical, hazardous, "
                "and residual categories; explain safe disposal and reuse; share collection schedules; and guide you "
                "through submitting or checking your collection requests."
            ),
            "status": "conversation",
            "provider": "ecobot-expert",
            "found": True,
        }

    # 2. Application-aware queries (verified user data only)
    if re.search(r"\b(my request|request status|my pickup|my collection status|when is my collection)\b", query):
        if user_context and user_context.get("authenticated"):
            reqs = user_context.get("recent_requests") or []
            if not reqs:
                return {
                    "reply": (
                        f"Hi {user_context.get('name', 'Resident')}, you don't have any collection requests yet. "
                        "Visit Request Collection (/request) to schedule one."
                    ),
                    "status": "app_aware",
                    "provider": "ecobot-expert",
                    "found": True,
                }
            latest = reqs[0]
            return {
                "reply": (
                    f"Your latest request is **{latest['waste_type']}** scheduled for **{latest['collection_date']}** "
                    f"({latest.get('scheduled_time') or 'standard window'}) — Current status: **{latest['status']}**."
                ),
                "status": "app_aware",
                "provider": "ecobot-expert",
                "found": True,
            }
        return {
            "reply": (
                "Please log in at **Resident Login** (`/user-login`) to view your personal collection request status. "
                "General weekly schedule: Wet Waste (Mon/Wed/Fri 7–9 AM), Dry Waste (Tue/Sat 9–11 AM), Hazardous/E-Waste (Thu 10 AM–12 PM)."
            ),
            "status": "app_aware",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\b(select.*location|pickup location|google map|gps|pin.*location)\b", query):
        return {
            "reply": (
                "On the **Request Collection** (`/request`) page, click **Detect My Current Location** to use GPS, "
                "or click/drag the marker on the map to your exact house. Check the displayed address and click "
                "**Confirm This Collection Location** before submitting."
            ),
            "status": "app_aware",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\bwhat is wet waste\b", query):
        return {
            "reply": (
                "🌱 **Wet Waste (Biodegradable)** includes organic kitchen and garden materials that decompose naturally, "
                "such as vegetable peels, fruit scraps, leftover food, tea leaves, and dry leaves. Put it in the green bin "
                "without plastic bags (collected Mon, Wed, Fri 7:00–9:00 AM)."
            ),
            "status": "expert",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\bwhat is dry waste\b", query):
        return {
            "reply": (
                "♻️ **Dry Waste (Recyclable)** includes clean, dry paper, cardboard, plastic bottles, metal cans, glass jars, "
                "and textiles. Rinse and dry items before placing them in the blue bin (collected Tue & Sat 9:00–11:00 AM)."
            ),
            "status": "expert",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\b(e-?waste|electronic waste)\b", query) and re.search(r"\b(what happens|what is|explain)\b", query):
        return {
            "reply": (
                "💻 **E-Waste** (phones, laptops, chargers, batteries, bulbs) contains toxic metals and recoverable components. "
                "Authorized recyclers safely extract metals/plastics and prevent toxic contamination. Keep intact and hand over "
                "during Thursday Hazardous/E-Waste collection (10:00 AM–12:00 PM)."
            ),
            "status": "expert",
            "provider": "ecobot-expert",
            "found": True,
        }

    if re.search(r"\bhow do i segregate\b|\bsegregate household waste\b", query):
        return {
            "reply": (
                "♻️ **Household Waste Segregation Guide:**\n"
                "• **Green Bin (Wet Waste):** Food scraps, peels, tea leaves, garden waste.\n"
                "• **Blue Bin (Dry Recyclable):** Clean paper, cardboard, rinsed plastic bottles, cans, glass jars.\n"
                "• **Hazardous / E-Waste (Thursday):** Batteries, bulbs, electronics, paint, expired medicines.\n"
                "• **Sanitary / Reject Waste:** Wrap diapers, masks, and broken glass securely and mark clearly."
            ),
            "status": "expert",
            "provider": "ecobot-expert",
            "found": True,
        }

    # 3. Context-aware follow-up handling using recent conversation history
    if history and re.search(r"\b(example|examples|give me|more|when is it|what about it|can it be recycled|how do i dispose|why)\b", query):
        recent_text = " ".join(str(t.get("text", "")).lower() for t in history[-4:] if isinstance(t, dict))
        if "wet waste" in recent_text or "biodegradable" in recent_text:
            return {
                "reply": (
                    "Here are five common **Wet Waste** examples: vegetable peels, fruit scraps, leftover cooked food, "
                    "tea leaves/coffee grounds, and eggshells. Place them in the green bin without plastic bags (Mon/Wed/Fri 7–9 AM)."
                ),
                "status": "context_followup",
                "provider": "ecobot-expert",
                "found": True,
            }
        if "dry waste" in recent_text or "recyclable" in recent_text:
            return {
                "reply": (
                    "Here are five common **Dry Recyclable Waste** examples: clean newspapers, flattened cardboard boxes, "
                    "rinsed plastic bottles, aluminium cans, and clean glass jars (collected Tue & Sat 9–11 AM)."
                ),
                "status": "context_followup",
                "provider": "ecobot-expert",
                "found": True,
            }
        if "hazardous" in recent_text or "e-waste" in recent_text or "battery" in recent_text:
            return {
                "reply": (
                    "Common **Hazardous & E-Waste** examples include batteries, CFL/LED bulbs, old phones/chargers, "
                    "expired medicines, and leftover paint. Keep them separate and hand over on Thursdays (10 AM–12 PM)."
                ),
                "status": "context_followup",
                "provider": "ecobot-expert",
                "found": True,
            }
        if "sanitary" in recent_text or "diaper" in recent_text:
            return {
                "reply": (
                    "**Sanitary Waste** includes diapers, sanitary pads, wet wipes, bandages, and used masks. "
                    "Wrap securely in newspaper/paper bag with a red cross ('X') and never mix with wet or dry bins."
                ),
                "status": "context_followup",
                "provider": "ecobot-expert",
                "found": True,
            }

    return None


def process_ai_chat(
    message: str,
    provider: str | None = None,
    lang: str = "en",
    history: list[dict] | None = None,
    user_context: dict | None = None,
) -> dict:
    """
    Expert waste-management chat entry point.
    Routes greetings/context/FAQs and concrete items first, then uses conversational Ollama/cloud AI,
    and finally returns a conservative built-in fallback.
    """
    lang = _normalize_lang(lang)
    query = _normalize(message)
    suggestions = _smart_suggestions(message, lang)
    if not query:
        return {
            "reply": "Please enter a waste item or question." if lang == "en" else (
                "कृपया कचरे की वस्तु या प्रश्न लिखें।" if lang == "hi" else "ದಯವಿಟ್ಟು ತ್ಯಾಜ್ಯದ ವಸ್ತು ಅಥವಾ ಪ್ರಶ್ನೆಯನ್ನು ಬರೆಯಿರಿ."
            ),
            "status": "empty",
            "provider": "ecobot-built-in",
            "found": False,
            "suggestions": suggestions,
        }

    conv = _conversational_and_context_reply(query, lang, history=history, user_context=user_context)
    if conv:
        conv["suggestions"] = suggestions
        return conv

    faq = _faq_answer(query, lang)
    if faq:
        return {"reply": faq, "status": "faq", "provider": "ecobot-built-in", "found": True, "suggestions": suggestions}

    eff_provider = _effective_provider(provider)
    concrete_items = _extract_concrete_items(query)

    if len(concrete_items) > 1:
        parts = [_format_structured_reply(classify_waste_item(item, lang=lang, provider=eff_provider), lang) for item in concrete_items]
        return {"reply": "\n\n".join(parts), "status": "classified", "provider": "ecobot-local", "found": True, "suggestions": suggestions}

    if concrete_items:
        result = classify_waste_item(concrete_items[0], lang=lang, provider=eff_provider)
        return {"reply": _format_structured_reply(result, lang), "status": "classified", "provider": result["provider"], "found": True, "suggestions": suggestions}

    expert_context = "Recent conversation:\n" + "\n".join(
        f"{'Resident' if turn.get('role') == 'user' else 'EcoBot'}: {str(turn.get('text', ''))[:500]}"
        for turn in (history or [])[-6:] if isinstance(turn, dict)
    )
    expert_message = f"{expert_context}\n\nNew resident question: {message}" if history else message

    if eff_provider in ("local", "ollama", "hybrid", "auto"):
        local_reply = _call_ollama(expert_message, lang, history=history)
        if local_reply:
            return {"reply": local_reply, "status": "expert", "provider": "ollama", "found": True, "suggestions": suggestions}

    if eff_provider in ("hybrid", "auto", "claude", "openai", "chatgpt", "gemini"):
        cloud_reply, cloud_name = _call_cloud_ai(expert_message, lang, eff_provider, history=history)
        if cloud_reply:
            return {"reply": cloud_reply, "status": "expert", "provider": cloud_name, "found": True, "suggestions": suggestions}

    result = classify_waste_item(query, lang=lang, provider="local")
    if not result.get("found") and lang == "en":
        return {
            "reply": (
                "I'd love to help with that! Could you share the exact **waste item or material** you're asking about "
                "(for example: *battery, vegetable peels, milk packet, broken glass, or old medicine*)? "
                "I'll tell you what category it belongs to, how to dispose of it safely, and its collection schedule."
            ),
            "status": "conversation",
            "provider": "ecobot-expert",
            "found": True,
            "suggestions": suggestions,
        }
    return {"reply": _format_structured_reply(result, lang), "status": "fallback", "provider": "ecobot-built-in", "found": True, "suggestions": suggestions}


# Extended professional waste taxonomy. These rules are intentionally conservative:
# ambiguous or non-waste queries must not be guessed as recyclable waste.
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


def _is_non_waste_query(query: str) -> bool:
    q = _normalize(query)
    if any(re.search(r"(?:^|\b)" + re.escape(term) + r"(?:\b|$)", q) for term in NON_WASTE_TERMS):
        return True
    # Common greeting/general conversation, not a household waste object.
    if re.fullmatch(r"(?:hello|hi|hey|thanks?|good morning|good evening)", q):
        return True
    return False