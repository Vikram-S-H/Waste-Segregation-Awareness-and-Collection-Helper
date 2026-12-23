// Multi-language Translation Dictionary (English, Hindi, Kannada)
const TRANSLATIONS = {
  en: {
    app_title: "Waste Segregation & Collection Helper",
    app_subtitle: "Building a cleaner, greener community together",
    nav_home: "Home",
    nav_awareness: "Awareness",
    nav_classification: "Classification",
    nav_schedules: "Schedules",
    nav_request: "♻ Request Collection",
    nav_login: "Login",
    nav_register: "Register",
    nav_dashboard: "Dashboard",
    nav_logout: "Logout",
    
    // Status
    status_online: "Online",
    status_offline: "Offline Buffer Active",
    status_syncing: "Syncing Buffer...",
    sync_now: "Sync Now",
    buffered_items: "requests buffered",
    
    // Hero
    hero_title: "Smart Community Waste Management",
    hero_desc: "Learn proper waste segregation, find responsible collection timings, and submit pickup requests seamlessly—even when offline!",
    learn_more: "Explore Guides",
    submit_request_now: "Submit Request Now",
    
    // Cards
    card_awareness_title: "🌱 Waste Awareness",
    card_awareness_desc: "Understand the vital importance of source segregation, composting, and circular recycling.",
    card_class_title: "♻️ Waste Classification",
    card_class_desc: "Search any household item to find its correct bin category and proper disposal guidelines.",
    card_schedule_title: "🚛 Collection Helper",
    card_schedule_desc: "View scheduled pickup days for wet, dry, and hazardous waste in your neighborhood.",
    
    // Forms
    form_request_title: "Submit Waste Collection Request",
    form_request_note: "Your request is saved immediately. If offline, it buffers locally and auto-uploads once you're reconnected.",
    label_waste_type: "Type of Waste",
    select_waste_type: "-- Select Waste Type --",
    wet_waste: "Wet Waste (Biodegradable)",
    dry_waste: "Dry Waste (Recyclable)",
    hazardous_waste: "Hazardous Waste",
    label_date: "Preferred Collection Date",
    label_instructions: "Special Instructions / Notes",
    placeholder_instructions: "E.g., 2 bags kept near front gate, ring bell...",
    btn_submit_request: "Submit Collection Request",
    
    // Classification Search
    class_search_title: "Instant Waste Item Classifier",
    class_search_subtitle: "Type any waste item name to view instant disposal instructions (works 100% offline!)",
    search_placeholder: "E.g., Banana peel, battery, milk pouch, cardboard...",
    btn_classify: "Identify & Classify",
    result_category: "Category:",
    result_instructions: "Disposal Instructions:",
    result_timing: "Standard Pickup Day:",
    
    // Schedules
    sched_title: "Weekly Waste Collection Timings",
    sched_subtitle: "Ensure waste is separated and placed out during designated hours",
    wet_waste_timing: "Monday, Wednesday & Friday (7:00 AM – 9:00 AM)",
    dry_waste_timing: "Tuesday & Saturday (9:00 AM – 11:00 AM)",
    hazardous_timing: "Thursday (10:00 AM – 12:00 PM)",
    
    // Waste Assistant
    ai_title: "EcoBot Waste Assistant",
    ai_subtitle: "Get rule-based waste sorting and disposal guidance",
    ai_placeholder: "Ask EcoBot about a waste item...",
    ai_send: "Send",
    quick_q1: "How to dispose batteries?",
    quick_q2: "When is dry waste collected?",
    quick_q3: "How does offline sync work?",
    
    // Auth & Dashboard
    user_login_title: "Resident Portal Sign In",
    admin_login_title: "Administrator Security Portal",
    reg_title: "Register Resident Account",
    full_name: "Full Name",
    phone_number: "10-Digit Mobile Number",
    address: "Complete Address",
    username: "Username",
    password: "Password (Min 8 Characters)",
    login_btn: "Secure Sign In",
    register_btn: "Create Secure Account",
    four_step_badge: "4-Step Cryptographic Lock Protection Active",
    
    footer_text: "Waste Segregation Awareness and Community Collection Helper"
  },

  hi: {
    app_title: "कचरा पृथक्करण एवं संग्रह सहायक",
    app_subtitle: "एक स्वच्छ और हरित समाज का निर्माण मिलकर करें",
    nav_home: "होम",
    nav_awareness: "जागरूकता",
    nav_classification: "वर्गीकरण",
    nav_schedules: "समय सारणी",
    nav_request: "♻ संग्रह अनुरोध",
    nav_login: "लॉग इन",
    nav_register: "पंजीकरण",
    nav_dashboard: "डैशबोर्ड",
    nav_logout: "लॉग आउट",
    
    // Status
    status_online: "ऑनलाइन",
    status_offline: "ऑफ़लाइन बफर सक्रिय",
    status_syncing: "सिंक हो रहा है...",
    sync_now: "अभी सिंक करें",
    buffered_items: "अनुरोध सुरक्षित",
    
    // Hero
    hero_title: "स्मार्ट सामुदायिक कचरा प्रबंधन",
    hero_desc: "कचरे का सही अलगाव सीखें, सही संग्रह समय जानें, और ऑफ़लाइन होने पर भी बिना किसी रुकावट के पिकअप अनुरोध भेजें!",
    learn_more: "मार्गदर्शिका देखें",
    submit_request_now: "अभी अनुरोध भेजें",
    
    // Cards
    card_awareness_title: "🌱 कचरा जागरूकता",
    card_awareness_desc: "कचरा अलग करने, खाद बनाने और पुनर्चक्रण के महत्व को विस्तार से समझें।",
    card_class_title: "♻️ कचरा वर्गीकरण",
    card_class_desc: "किसी भी घरेलू वस्तु का सही डिब्बा और निपटान नियम तुरंत खोजें।",
    card_schedule_title: "🚛 संग्रह सहायक",
    card_schedule_desc: "अपने क्षेत्र में गीले, सूखे और खतरनाक कचरे के संग्रह का समय देखें।",
    
    // Forms
    form_request_title: "कचरा संग्रह अनुरोध भेजें",
    form_request_note: "आपका अनुरोध तुरंत सहेजा जाता है। यदि ऑफ़लाइन हैं, तो इंटरनेट आने पर यह स्वतः अपलोड हो जाएगा।",
    label_waste_type: "कचरे का प्रकार",
    select_waste_type: "-- कचरे का प्रकार चुनें --",
    wet_waste: "गीला कचरा (जैवनिम्नीकरणीय)",
    dry_waste: "सूखा कचरा (पुनर्चक्रण योग्य)",
    hazardous_waste: "खतरनाक कचरा",
    label_date: "पसंदीदा संग्रह तिथि",
    label_instructions: "विशेष निर्देश या पता विवरण",
    placeholder_instructions: "उदा. गेट के पास 2 थैले रखे हैं, घंटी बजाएं...",
    btn_submit_request: "अनुरोध दर्ज करें",
    
    // Classification Search
    class_search_title: "कचरा वस्तु पहचानकर्ता",
    class_search_subtitle: "किसी भी कचरे का नाम लिखें और तुरंत निपटान निर्देश प्राप्त करें (100% ऑफ़लाइन काम करता है!)",
    search_placeholder: "उदा. केले का छिलका, बैटरी, दूध की थैली, गत्ता...",
    btn_classify: "पहचानें और वर्गीकृत करें",
    result_category: "श्रेणी:",
    result_instructions: "निपटान निर्देश:",
    result_timing: "संग्रह का दिन:",
    
    // Schedules
    sched_title: "साप्ताहिक कचरा संग्रह समय सारणी",
    sched_subtitle: "कृपया कचरा अलग करके निर्धारित समय पर ही बाहर रखें",
    wet_waste_timing: "सोमवार, बुधवार और शुक्रवार (सुबह 7:00 – 9:00)",
    dry_waste_timing: "मंगलवार और शनिवार (सुबह 9:00 – 11:00)",
    hazardous_timing: "गुरुवार (सुबह 10:00 – दोपहर 12:00)",
    
    // Waste Assistant
    ai_title: "इकोबॉट कचरा सहायक",
    ai_subtitle: "कचरे से संबंधित कोई भी प्रश्न पूछें या तत्काल मार्गदर्शन प्राप्त करें",
    ai_placeholder: "इकोबॉट से कुछ भी पूछें...",
    ai_send: "भेजें",
    quick_q1: "बैटरी का निपटान कैसे करें?",
    quick_q2: "सूखा कचरा कब लिया जाता है?",
    quick_q3: "ऑफ़लाइन सिंक कैसे काम करता है?",
    
    // Auth & Dashboard
    user_login_title: "नागरिक पोर्टल प्रवेश",
    admin_login_title: "प्रशासक सुरक्षा पोर्टल",
    reg_title: "नया नागरिक खाता बनाएं",
    full_name: "पूरा नाम",
    phone_number: "10 अंकों का मोबाइल नंबर",
    address: "पूरा पता",
    username: "उपयोगकर्ता नाम",
    password: "पासवर्ड (न्यूनतम 8 अक्षर)",
    login_btn: "सुरक्षित प्रवेश",
    register_btn: "सुरक्षित खाता बनाएं",
    four_step_badge: "4-चरणीय सुरक्षा लॉक सक्रिय",
    
    footer_text: "कचरा पृथक्करण जागरूकता एवं सामुदायिक संग्रह सहायक"
  },

  kn: {
    app_title: "ತ್ಯಾಜ್ಯ ವಿಂಗಡಣೆ ಮತ್ತು ಸಂಗ್ರಹಣಾ ಸಹಾಯಕ",
    app_subtitle: "ಸ್ವಚ್ಛ ಮತ್ತು ಹಸಿರು ಸಮುದಾಯವನ್ನು ಒಟ್ಟಾಗಿ ನಿರ್ಮಿಸೋಣ",
    nav_home: "ಮುಖಪುಟ",
    nav_awareness: "ಜಾಗೃತಿ",
    nav_classification: "ವಿಂಗಡಣೆ",
    nav_schedules: "ವೇಳಾಪಟ್ಟಿ",
    nav_request: "♻ ಸಂಗ್ರಹಣಾ ವಿನಂತಿ",
    nav_login: "ಲಾಗಿನ್",
    nav_register: "ನೋಂದಣಿ",
    nav_dashboard: "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
    nav_logout: "ಲಾಗ್‌ಔಟ್",
    
    // Status
    status_online: "ಆನ್‌ಲೈನ್",
    status_offline: "ಆಫ್‌ಲೈನ್ ಬಫರ್ ಸಕ್ರಿಯ",
    status_syncing: "ಸಿಂಕ್ ಆಗುತ್ತಿದೆ...",
    sync_now: "ಈಗಲೇ ಸಿಂಕ್ ಮಾಡಿ",
    buffered_items: "ವಿನಂತಿಗಳು ಉಳಿಸಲಾಗಿದೆ",
    
    // Hero
    hero_title: "ಸ್ಮಾರ್ಟ್ ಸಮುದಾಯ ತ್ಯಾಜ್ಯ ನಿರ್ವಹಣೆ",
    hero_desc: "ಕಸದ ಸರಿಯಾದ ವಿಂಗಡಣೆ ಕಲಿಯಿರಿ, ನಿಗದಿತ ಸಂಗ್ರಹ ಸಮಯ ತಿಳಿಯಿರಿ, ಮತ್ತು ಇಂಟರ್ನೆಟ್ ಇಲ್ಲದಿದ್ದರೂ ಸಂಗ್ರಹಣಾ ವಿನಂತಿ ಸಲ್ಲಿಸಿ!",
    learn_more: "ಮಾರ್ಗದರ್ಶಿ ನೋಡಿ",
    submit_request_now: "ಈಗಲೇ ವಿನಂತಿ ಸಲ್ಲಿಸಿ",
    
    // Cards
    card_awareness_title: "🌱 ತ್ಯಾಜ್ಯ ಜಾಗೃತಿ",
    card_awareness_desc: "ಮೂಲದಲ್ಲೇ ಕಸ ವಿಂಗಡಣೆ, ಗೊಬ್ಬರ ತಯಾರಿಕೆ ಮತ್ತು ಮರುಬಳಕೆಯ ಮಹತ್ವವನ್ನು ತಿಳಿಯಿರಿ.",
    card_class_title: "♻️ ತ್ಯಾಜ್ಯ ವರ್ಗೀಕರಣ",
    card_class_desc: "ಯಾವುದೇ ವಸ್ತುವಿನ ಹೆಸರು ಟೈಪ್ ಮಾಡಿ ಸರಿಯಾದ ಕಸದ ಬುಟ್ಟಿ ಮತ್ತು ವಿಲೇವಾರಿ ವಿಧಾನ ಕಂಡುಕೊಳ್ಳಿ.",
    card_schedule_title: "🚛 ಸಂಗ್ರಹಣಾ ಸಹಾಯಕ",
    card_schedule_desc: "ಹಸಿ, ಒಣ ಮತ್ತು ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹಿಸುವ ದಿನಗಳು ಮತ್ತು ಸಮಯ ತಿಳಿಯಿರಿ.",
    
    // Forms
    form_request_title: "ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹಣಾ ವಿನಂತಿ ಸಲ್ಲಿಸಿ",
    form_request_note: "ನಿಮ್ಮ ವಿನಂತಿ ತಕ್ಷಣ ಸೇವ್ ಆಗುತ್ತದೆ. ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿದ್ದರೆ, ಇಂಟರ್ನೆಟ್ ಬಂದ ತಕ್ಷಣ ತಾನಾಗಿಯೇ ಅಪ್‌ಲೋಡ್ ಆಗುತ್ತದೆ.",
    label_waste_type: "ತ್ಯಾಜ್ಯದ ವಿಧ",
    select_waste_type: "-- ತ್ಯಾಜ್ಯದ ವಿಧ ಆಯ್ಕೆಮಾಡಿ --",
    wet_waste: "ಹಸಿ ಕಸ (ಜೈವಿಕ ವಿಘಟನೀಯ)",
    dry_waste: "ಒಣ ಕಸ (ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ)",
    hazardous_waste: "ಅಪಾಯಕಾರಿ ಕಸ",
    label_date: "ಆದ್ಯತೆಯ ಸಂಗ್ರಹಣಾ ದಿನಾಂಕ",
    label_instructions: "ಹೆಚ್ಚುವರಿ ಸೂಚನೆಗಳು / ವಿವರ",
    placeholder_instructions: "ಉದಾ: ಗೇಟ್ ಬಳಿ 2 ಚೀಲ ಇಡಲಾಗಿದೆ, ಕರೆಗಂಟೆ ಬಾರಿಸಿ...",
    btn_submit_request: "ವಿನಂತಿ ಸಲ್ಲಿಸಿ",
    
    // Classification Search
    class_search_title: "ತ್ವರಿತ ತ್ಯಾಜ್ಯ ವಿಂಗಡಕ",
    class_search_subtitle: "ಯಾವುದೇ ವಸ್ತುವನ್ನು ಹುಡುಕಿ ಮತ್ತು ತಕ್ಷಣ ವಿಲೇವಾರಿ ನಿಯಮ ತಿಳಿಯಿರಿ (100% ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತದೆ!)",
    search_placeholder: "ಉದಾ: ಬಾಳೆಹಣ್ಣಿನ ಸಿಪ್ಪೆ, ಬ್ಯಾಟರಿ, ಪ್ಲಾಸ್ಟಿಕ್ ಬಾಟಲ್...",
    btn_classify: "ಗುರುತಿಸಿ ಮತ್ತು ವಿಂಗಡಿಸಿ",
    result_category: "ವರ್ಗ:",
    result_instructions: "ವಿಲೇವಾರಿ ನಿಯಮಗಳು:",
    result_timing: "ಸಂಗ್ರಹಣಾ ದಿನ:",
    
    // Schedules
    sched_title: "ಸಾಪ್ತಾಹಿಕ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹಣಾ ವೇಳಾಪಟ್ಟಿ",
    sched_subtitle: "ಕಸವನ್ನು ವಿಂಗಡಿಸಿ ನಿಗದಿತ ಸಮಯದಲ್ಲಿ ಮಾತ್ರ ಹೊರಗಿಡಿ",
    wet_waste_timing: "ಸೋಮವಾರ, ಬುಧವಾರ ಮತ್ತು ಶುಕ್ರವಾರ (ಬೆಳಿಗ್ಗೆ 7:00 – 9:00)",
    dry_waste_timing: "ಮಂಗಳವಾರ ಮತ್ತು ಶನಿವಾರ (ಬೆಳಿಗ್ಗೆ 9:00 – 11:00)",
    hazardous_timing: "ಗುರುವಾರ (ಬೆಳಿಗ್ಗೆ 10:00 – ಮಧ್ಯಾಹ್ನ 12:00)",
    
    // Waste Assistant
    ai_title: "ಇಕೋಬಾಟ್ ತ್ಯಾಜ್ಯ ಸಹಾಯಕ",
    ai_subtitle: "ತ್ಯಾಜ್ಯ ವಿಲೇವಾರಿ ಬಗ್ಗೆ ಯಾವುದೇ ಪ್ರಶ್ನೆ ಕೇಳಿ ತಕ್ಷಣ ಉತ್ತರ ಪಡೆಯಿರಿ",
    ai_placeholder: "ಇಕೋಬಾಟ್ ಬಳಿ ಪ್ರಶ್ನೆ ಕೇಳಿ...",
    ai_send: "ಕಳುಹಿಸಿ",
    quick_q1: "ಬ್ಯಾಟರಿಗಳನ್ನು ಹೇಗೆ ವಿಲೇವಾರಿ ಮಾಡುವುದು?",
    quick_q2: "ಒಣ ಕಸವನ್ನು ಯಾವಾಗ ಸಂಗ್ರಹಿಸುತ್ತಾರೆ?",
    quick_q3: "ಆಫ್‌ಲೈನ್ ಸಿಂಕ್ ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ?",
    
    // Auth & Dashboard
    user_login_title: "ನಾಗರಿಕ ಪೋರ್ಟಲ್ ಲಾಗಿನ್",
    admin_login_title: "ನಿರ್ವಾಹಕ ಭದ್ರತಾ ಪೋರ್ಟಲ್",
    reg_title: "ಹೊಸ ನಾಗರಿಕ ಖಾತೆ ರಚಿಸಿ",
    full_name: "ಪೂರ್ಣ ಹೆಸರು",
    phone_number: "10 ಅಂಕಿಗಳ ಮೊಬೈಲ್ ಸಂಖ್ಯೆ",
    address: "ಸಂಪೂರ್ಣ ವಿಳಾಸ",
    username: "ಬಳಕೆದಾರ ಹೆಸರು",
    password: "ಪಾಸ್‌ವರ್ಡ್ (ಕನಿಷ್ಠ 8 ಅಕ್ಷರಗಳು)",
    login_btn: "ಸುರಕ್ಷಿತ ಲಾಗಿನ್",
    register_btn: "ಖಾತೆ ರಚಿಸಿ",
    four_step_badge: "4-ಹಂತದ ಭದ್ರತಾ ಲಾಕ್ ಸಕ್ರಿಯವಾಗಿದೆ",
    
    footer_text: "ತ್ಯಾಜ್ಯ ವಿಂಗಡಣೆ ಜಾಗೃತಿ ಮತ್ತು ಸಮುದಾಯ ಸಂಗ್ರಹಣಾ ಸಹಾಯಕ"
  }
};

const EXTRA_TRANSLATIONS = {
  en: {
    language_label: 'Language', schedule_eyebrow: 'RESIDENT COLLECTION GUIDE', today_pickup: "Today's pickup",
    schedule_wet_bin: 'GREEN BIN · BIODEGRADABLE', schedule_wet_title: 'Wet & organic waste',
    schedule_wet_desc: 'Food scraps, fruit and vegetable peels, flowers, and garden clippings. Keep plastics out so organics can be composted.',
    collection_window: 'Collection window', preparation: 'Preparation',
    schedule_wet_prep: 'Drain excess liquid, remove packaging, and place directly in the green bin.',
    book_wet_pickup: 'Request wet-waste collection', schedule_dry_bin: 'BLUE BIN · RECYCLABLE',
    schedule_dry_title: 'Dry recyclable waste', schedule_dry_desc: 'Paper, flattened cardboard, clean plastic bottles, rinsed milk packets, metal containers, and glass jars.',
    schedule_dry_prep: 'Empty, rinse, and dry containers. Flatten cardboard and keep materials free of food residue.',
    book_dry_pickup: 'Request dry-waste collection', schedule_hazard_bin: 'SEPARATE · SPECIALIST HANDLING',
    schedule_hazard_title: 'Household hazardous waste', schedule_hazard_desc: 'Batteries, paint and aerosol containers, fluorescent lamps, and expired medicines. Hand directly to authorized operators.',
    schedule_hazard_prep: 'Keep chemicals sealed and labelled. Tape exposed battery terminals; never mix with household bins.',
    book_hazard_pickup: 'Request hazardous-waste collection', schedule_ewaste_bin: 'E-WASTE · AUTHORIZED RECYCLER',
    schedule_ewaste_title: 'Electronics & e-waste', schedule_ewaste_desc: 'Phones, computers, chargers, cables, and small electrical appliances need specialist recovery.',
    schedule_ewaste_prep: 'Back up and erase personal data where possible. Keep devices intact and batteries undamaged.',
    book_ewaste_pickup: 'Request e-waste collection', schedule_residual_bin: 'RESIDUAL · WRAP SAFELY',
    schedule_residual_title: 'Sanitary & other rejects', schedule_residual_desc: 'Soiled hygiene items, broken ceramics, and materials not accepted in standard recycling.',
    schedule_residual_window: 'Follow local reject-waste instructions; no separate request type is available here.',
    schedule_residual_prep: 'Seal soiled hygiene waste. Wrap sharp glass or ceramics in sturdy cardboard and mark it clearly.',
    review_reject_guidance: 'Review disposal guidance', schedule_protocol_eyebrow: 'BEFORE COLLECTION',
    schedule_protocol_title: 'A few simple preparation steps',
    schedule_protocol_one: 'Place separated waste outside about 15 minutes before the collection window.',
    schedule_protocol_two: 'Keep hazardous items apart from food waste and recyclable materials.',
    schedule_protocol_three: 'If a pickup is missed, submit a collection request through this portal.',
    schedule_protocol_four: 'Requests saved offline sync when internet access returns.',
    admin_title: 'Waste Helper · Administrator Control Center', admin_authority: 'Sole Admin Authority',
    admin_export: 'Export CSV Report',
    admin_change_password: 'Change Password', admin_sign_out: 'Administrator Sign Out',
    admin_registered_users: 'Registered Users', admin_total_requests: 'Total Requests',
    admin_pending_approvals: 'Pending Approvals', admin_scheduled_approved: 'Scheduled / Approved',
    admin_completed_pickups: 'Completed Pickups', admin_analytics: 'Community Waste Stream Analytics & Environmental Impact',
    admin_segregation_ratio: 'Waste Category Segregation Ratio', admin_registered_residents: 'Registered Residents',
    admin_offline_syncs: 'Offline Buffer Syncs', admin_requests_heading: 'Community Waste Collection Requests',
    admin_auto_completed: 'Auto-completed when collection date passes', admin_search: 'Search resident, phone, or address...',
    admin_all_statuses: 'All Statuses', admin_all_streams: 'All Waste Streams',
    admin_resident: 'Resident', admin_contact: 'Contact', admin_stream: 'Waste Stream', admin_address: 'Address',
    admin_location: 'Location', admin_pickup_date: 'Pickup Date', admin_notes: 'Notes', admin_sync_source: 'Sync Source',
    admin_status_actions: 'Status & Actions', admin_registered_address: 'Registered Address',
    admin_offline_buffer: 'Offline Buffer', admin_direct_cloud: 'Direct Cloud', admin_approve: 'Approve Request',
    admin_postpone: 'Postpone', admin_no_requests: 'No collection requests submitted yet.',
    admin_audit_title: 'Admin Dashboard Audit Logs (Latest 10 Events)', admin_timestamp: 'Timestamp',
    admin_security_event: 'Security Event', admin_user_account: 'User Account', admin_origin_ip: 'Origin IP Address',
    admin_details: 'Details', admin_anonymous: 'Anonymous', admin_postpone_title: 'Postpone Request',
    admin_postpone_help: 'Choose a later scheduled collection date. The resident will be notified.',
    admin_new_date: 'New collection date', admin_collection_time: 'Collection time',
    admin_postpone_reason: 'Reason for postponement', admin_optional_note: 'Optional note for the resident',
    cancel: 'Cancel', admin_confirm_postpone: 'Confirm Postponement', admin_password_title: 'Change Admin Password',
    admin_password_help: 'Use at least 12 characters with uppercase, lowercase, a number, and a symbol.',
    admin_current_password: 'Current password', admin_new_password: 'New password',
    admin_confirm_password: 'Confirm new password', admin_save_password: 'Save New Password',
    admin_login_badge: 'Single Admin Authority', admin_login_title: 'Administrator Portal',
    admin_login_subtitle: 'Restricted municipal control center. Separate authentication zone.',
    admin_username: 'Admin Username', admin_login_password: 'Admin Password',
    admin_authenticate: 'Authenticate Administrator', admin_security_notice: 'Security Notice:',
    admin_security_copy: 'This separate endpoint is strictly monitored. Only the single verified system administrator is permitted. All authentication sessions and access attempts are cryptographically verified and logged into the security audit ledger.',
    nav_menu_open: 'Open menu', nav_menu_close: 'Close menu', network_status: 'Network connection status',
    network_syncing: 'Syncing...', network_offline_buffer: 'Offline Buffer', network_sync: 'Sync',
    sync_success_count: '✅ Successfully synced {count} request(s) to the cloud!', offline_saved_title: 'Saved in Offline Buffer!',
    offline_tracking_id: 'Temporary Tracking ID:', offline_auto_sync: 'Auto-Sync Enabled:',
    offline_auto_sync_copy: 'As soon as this device reconnects to the internet, your request and coordinates will automatically upload to the community server.',
    offline_dashboard_link: 'Go to User Dashboard', offline_queued_requests: 'Offline Queued Requests', offline_sync_all: 'Sync All Now',
    offline_queued_copy: 'These requests were submitted while offline and will automatically upload when internet is detected.',
    offline_date_label: 'Date:', offline_note_label: 'Note:', none: 'None',
    network_restored: 'Internet connection restored. Auto-syncing buffer...', network_lost: 'You are offline. Offline Buffer is active.',
    no_account: "Don't have an account?", already_registered: 'Already registered?', back_home: '← Back to Home',
    account_created: 'Account created successfully! Please sign in with your credentials.',
    login_description: 'Access your collection history and raise pickup requests',
    register_description: 'Create an account to submit and monitor waste pickup requests',
    confirm_password_label: 'Confirm Password', registration_hint_phone: 'Enter a valid 10-digit mobile number starting with 6–9',
    registration_hint_address: 'Currently restricted to Mosale Hosahalli (PIN: 573212)',
    registration_hint_username: '3–30 characters; letters, numbers, dots, underscores, or hyphens',
    registration_hint_password: 'Use 10+ characters with uppercase, lowercase, number, and special character',
    gps_use_location: 'Use my GPS location', request_offline_notice: 'Offline-First Buffer:',
    request_offline_copy: 'Even if your internet disconnects right now, you can safely submit your request. It will be buffered locally and uploaded automatically upon reconnection.',
    resident_details: 'Resident Details (Verified Account)', pickup_location: 'Pickup Location',
    request_pickup_days: 'Please select a waste type first to unlock designated pickup dates.',
    date_select_type: 'Please select a waste type first.', date_available_days: 'Available pickup days:',
    date_time_label: 'Time:', date_auto_postpone: '(Requests unapproved 1 day prior auto-postpone).',
    date_mismatch: 'The selected date does not match the pickup schedule for this waste type. Please choose a valid collection day.',
    date_available_template: 'Available pickup days: {days} • Time: {time} (Requests unapproved 1 day prior auto-postpone).',
    request_option_wet: '🌱 Wet Waste (Biodegradable - Mon, Wed, Fri)', request_option_dry: '♻️ Dry Waste (Recyclable - Tue, Sat)',
    request_option_hazard: '⚠️ Hazardous Waste (Batteries/Chemicals - Thu)',
    classification_voice: '🎙️ Voice', classification_photo: '📸 Photo Scan', classification_quick: 'Quick Picks:',
    classification_preview_alt: 'Scanned waste preview',
    classification_photo_scan: 'Photo Scan', classification_scanned: 'Scanned image:', classification_matching: 'Visual waste classifier matching...',
    classification_empty: 'Please enter an item name.', classification_invalid_image: 'Please select a valid image file (JPG, PNG, WEBP, etc.).',
    classification_listening: '🔴 Listening...', classification_no_speech: 'Speech recognition is not supported in this browser.',
    classifier_title: 'Waste Item Classifier', awareness_heading: 'Explore the waste streams',
    awareness_dialog_close: 'Close category guide', awareness_view_schedules: 'View collection schedules',
    dashboard_welcome: 'Welcome,', dashboard_track: 'Track your submitted waste collection requests and monitor municipal pickup status.',
    dashboard_title: 'My Resident Dashboard | Waste Helper',
    dashboard_more_options: 'More Options', dashboard_total: 'Total Requests', dashboard_pending: 'Pending',
    dashboard_approved: 'Approved', dashboard_completed: 'Completed', dashboard_account: 'Account:',
    dashboard_mobile: 'Mobile:', dashboard_address: 'Address:', dashboard_notifications: 'Platform Notifications',
    dashboard_mark_read: 'Mark All Read', dashboard_requests: 'My Collection Requests', dashboard_total_label: 'Total:',
    dashboard_pickup_date: 'Pickup Date:', dashboard_time: 'Time:', dashboard_postponed_from: 'Postponed from',
    dashboard_note: 'Note:', dashboard_synced: 'Synced from Offline Buffer', dashboard_submitted: 'Submitted',
    dashboard_pending_review: 'Pending Review', dashboard_cancel: 'Cancel', dashboard_confirmed: 'Approved & Confirmed',
    dashboard_empty: 'You have not submitted any collection requests yet.', dashboard_first_request: 'Raise Your First Request',
    dashboard_profile_title: 'Update Contact Details', dashboard_profile_help: 'Changes apply to your account and future requests. Existing requests keep the details submitted with them.',
    dashboard_mobile_label: 'Mobile number', dashboard_address_label: 'Complete address',
    dashboard_service_area: 'Address service is currently limited to Mosale Hosahalli (573212).',
    dashboard_save: 'Save Changes', request_submitted: 'Collection request submitted successfully! You will receive confirmation and schedule updates here.',
    request_canceled: 'Collection request cancelled successfully.',
    awareness_rules: 'Golden Rules of Everyday Waste Reduction', awareness_reduce: 'Reduce:', awareness_reuse: 'Reuse:',
    awareness_rinse: 'Rinse & Dry:', awareness_compost: 'Compost at Home:',
    classifier_search_voice: 'Voice search item', classifier_back: 'Back to Home'
  },
  hi: {
    language_label: 'भाषा', schedule_eyebrow: 'निवासी संग्रह मार्गदर्शिका', today_pickup: 'आज का संग्रह',
    schedule_wet_bin: 'हरा डिब्बा · जैव अपघटनीय', schedule_wet_title: 'गीला और जैविक कचरा',
    schedule_wet_desc: 'भोजन के अवशेष, फल-सब्जियों के छिलके, फूल और बगीचे की कतरनें। खाद बनाने के लिए प्लास्टिक अलग रखें।',
    collection_window: 'संग्रह का समय', preparation: 'तैयारी',
    schedule_wet_prep: 'अतिरिक्त तरल निकालें, पैकेजिंग हटाएँ और सीधे हरे डिब्बे में रखें।',
    book_wet_pickup: 'गीले कचरे का अनुरोध करें', schedule_dry_bin: 'नीला डिब्बा · पुनर्चक्रण योग्य',
    schedule_dry_title: 'सूखा पुनर्चक्रण योग्य कचरा', schedule_dry_desc: 'कागज़, चपटा गत्ता, साफ़ प्लास्टिक बोतलें, धुले दूध के पैकेट, धातु के डिब्बे और काँच की बोतलें।',
    schedule_dry_prep: 'डिब्बे खाली करके धोएँ और सुखाएँ। गत्ता चपटा करें और भोजन के अवशेष हटाएँ।',
    book_dry_pickup: 'सूखे कचरे का अनुरोध करें', schedule_hazard_bin: 'अलग रखें · विशेषज्ञ संभाल',
    schedule_hazard_title: 'घरेलू खतरनाक कचरा', schedule_hazard_desc: 'बैटरियाँ, पेंट और एयरोसोल डिब्बे, ट्यूबलाइट तथा अवधि समाप्त दवाएँ। अधिकृत कर्मियों को ही दें।',
    schedule_hazard_prep: 'रसायनों को बंद और लेबल सहित रखें। बैटरी के खुले सिरों पर टेप लगाएँ; इन्हें घरेलू कचरे में न मिलाएँ।',
    book_hazard_pickup: 'खतरनाक कचरे का अनुरोध करें', schedule_ewaste_bin: 'ई-कचरा · अधिकृत पुनर्चक्रक',
    schedule_ewaste_title: 'इलेक्ट्रॉनिक्स और ई-कचरा', schedule_ewaste_desc: 'फोन, कंप्यूटर, चार्जर, केबल और छोटे विद्युत उपकरणों के लिए विशेषज्ञ पुनर्प्राप्ति आवश्यक है।',
    schedule_ewaste_prep: 'जहाँ संभव हो डेटा का बैकअप लेकर मिटाएँ। उपकरण साबुत और बैटरियाँ सुरक्षित रखें।',
    book_ewaste_pickup: 'ई-कचरा संग्रह का अनुरोध करें', schedule_residual_bin: 'अवशिष्ट · सुरक्षित लपेटें',
    schedule_residual_title: 'स्वच्छता और अन्य अस्वीकृत कचरा', schedule_residual_desc: 'गंदे स्वच्छता उत्पाद, टूटे सिरेमिक और सामान्य पुनर्चक्रण में स्वीकार न होने वाली वस्तुएँ।',
    schedule_residual_window: 'स्थानीय निर्देशों का पालन करें; यहाँ अलग अनुरोध प्रकार उपलब्ध नहीं है।',
    schedule_residual_prep: 'गंदे स्वच्छता कचरे को सील करें। नुकीले काँच या सिरेमिक को मजबूत गत्ते में लपेटकर स्पष्ट निशान लगाएँ।',
    review_reject_guidance: 'निपटान निर्देश देखें', schedule_protocol_eyebrow: 'संग्रह से पहले',
    schedule_protocol_title: 'तैयारी के कुछ आसान कदम',
    schedule_protocol_one: 'अलग किया हुआ कचरा संग्रह समय से लगभग 15 मिनट पहले बाहर रखें।',
    schedule_protocol_two: 'खतरनाक वस्तुओं को भोजन और पुनर्चक्रण योग्य सामग्री से अलग रखें।',
    schedule_protocol_three: 'संग्रह छूटने पर इस पोर्टल से अनुरोध दर्ज करें।',
    schedule_protocol_four: 'ऑफ़लाइन सहेजे गए अनुरोध इंटरनेट लौटने पर सिंक हो जाते हैं।',
    admin_title: 'वेस्ट हेल्पर · प्रशासक नियंत्रण केंद्र', admin_authority: 'एकमात्र प्रशासक',
    admin_export: 'CSV रिपोर्ट निर्यात करें',
    admin_change_password: 'पासवर्ड बदलें', admin_sign_out: 'प्रशासक साइन आउट',
    admin_registered_users: 'पंजीकृत उपयोगकर्ता', admin_total_requests: 'कुल अनुरोध', admin_pending_approvals: 'लंबित स्वीकृतियाँ',
    admin_scheduled_approved: 'निर्धारित / स्वीकृत', admin_completed_pickups: 'पूर्ण संग्रह',
    admin_analytics: 'सामुदायिक कचरा विश्लेषण और पर्यावरणीय प्रभाव', admin_segregation_ratio: 'कचरा श्रेणी पृथक्करण अनुपात',
    admin_registered_residents: 'पंजीकृत निवासी', admin_offline_syncs: 'ऑफ़लाइन बफर सिंक',
    admin_requests_heading: 'सामुदायिक कचरा संग्रह अनुरोध', admin_auto_completed: 'संग्रह तिथि बीतने पर स्वतः पूर्ण',
    admin_search: 'निवासी, फ़ोन या पता खोजें...', admin_all_statuses: 'सभी स्थितियाँ', admin_all_streams: 'सभी कचरा प्रकार',
    admin_resident: 'निवासी', admin_contact: 'संपर्क', admin_stream: 'कचरा प्रकार', admin_address: 'पता', admin_location: 'स्थान',
    admin_pickup_date: 'संग्रह तिथि', admin_notes: 'टिप्पणियाँ', admin_sync_source: 'सिंक स्रोत', admin_status_actions: 'स्थिति और कार्य',
    admin_registered_address: 'पंजीकृत पता', admin_offline_buffer: 'ऑफ़लाइन बफर', admin_direct_cloud: 'सीधा क्लाउड',
    admin_approve: 'अनुरोध स्वीकृत करें', admin_postpone: 'स्थगित करें', admin_no_requests: 'अभी तक कोई संग्रह अनुरोध नहीं।',
    admin_audit_title: 'प्रशासक डैशबोर्ड ऑडिट लॉग (नवीनतम 10 घटनाएँ)', admin_timestamp: 'समय',
    admin_security_event: 'सुरक्षा घटना', admin_user_account: 'उपयोगकर्ता खाता', admin_origin_ip: 'मूल IP पता', admin_details: 'विवरण',
    admin_anonymous: 'अज्ञात', admin_postpone_title: 'अनुरोध स्थगित करें',
    admin_postpone_help: 'बाद की निर्धारित संग्रह तिथि चुनें। निवासी को सूचना दी जाएगी।', admin_new_date: 'नई संग्रह तिथि',
    admin_collection_time: 'संग्रह समय', admin_postpone_reason: 'स्थगन का कारण', admin_optional_note: 'निवासी के लिए वैकल्पिक टिप्पणी',
    cancel: 'रद्द करें', admin_confirm_postpone: 'स्थगन की पुष्टि करें', admin_password_title: 'प्रशासक पासवर्ड बदलें',
    admin_password_help: 'कम से कम 12 अक्षर रखें, जिनमें बड़े-छोटे अक्षर, संख्या और चिह्न हों।',
    admin_current_password: 'वर्तमान पासवर्ड', admin_new_password: 'नया पासवर्ड', admin_confirm_password: 'नए पासवर्ड की पुष्टि करें',
    admin_save_password: 'नया पासवर्ड सहेजें', admin_login_badge: 'एकमात्र प्रशासक', admin_login_title: 'प्रशासक पोर्टल',
    admin_login_subtitle: 'नगरपालिका नियंत्रण केंद्र सीमित है। यह अलग प्रमाणीकरण क्षेत्र है।', admin_username: 'प्रशासक उपयोगकर्ता नाम',
    admin_login_password: 'प्रशासक पासवर्ड', admin_authenticate: 'प्रशासक प्रमाणित करें', admin_security_notice: 'सुरक्षा सूचना:',
    admin_security_copy: 'यह अलग प्रवेश बिंदु कड़ी निगरानी में है। केवल सत्यापित सिस्टम प्रशासक को अनुमति है। प्रमाणीकरण सत्र और पहुँच प्रयास सुरक्षित रूप से सत्यापित होकर ऑडिट लॉग में दर्ज होते हैं।',
    network_status: 'नेटवर्क कनेक्शन स्थिति', network_syncing: 'सिंक हो रहा है...', network_offline_buffer: 'ऑफ़लाइन बफर',
    sync_success_count: '✅ {count} अनुरोध क्लाउड पर सफलतापूर्वक सिंक हुए!', offline_saved_title: 'ऑफ़लाइन बफर में सहेजा गया!',
    offline_tracking_id: 'अस्थायी ट्रैकिंग ID:', offline_auto_sync: 'स्वतः सिंक सक्रिय:',
    offline_auto_sync_copy: 'यह उपकरण इंटरनेट से जुड़ते ही आपका अनुरोध और निर्देशांक सामुदायिक सर्वर पर अपलोड हो जाएँगे।',
    offline_dashboard_link: 'उपयोगकर्ता डैशबोर्ड पर जाएँ', offline_queued_requests: 'ऑफ़लाइन कतार में अनुरोध', offline_sync_all: 'अभी सभी सिंक करें',
    offline_queued_copy: 'ये अनुरोध ऑफ़लाइन भेजे गए थे और इंटरनेट मिलते ही अपने आप अपलोड होंगे।', offline_date_label: 'तिथि:', offline_note_label: 'टिप्पणी:', none: 'कोई नहीं',
    no_account: 'खाता नहीं है?', already_registered: 'पहले से पंजीकृत हैं?', back_home: '← मुखपृष्ठ पर लौटें',
    account_created: 'खाता सफलतापूर्वक बनाया गया! कृपया अपने विवरण से लॉग इन करें।',
    login_description: 'अपना संग्रह इतिहास देखें और पिकअप अनुरोध दर्ज करें',
    register_description: 'कचरा संग्रह अनुरोध भेजने और देखने के लिए खाता बनाएँ', confirm_password_label: 'पासवर्ड की पुष्टि करें',
    registration_hint_phone: '6–9 से शुरू होने वाला मान्य 10 अंकों का मोबाइल नंबर दर्ज करें',
    registration_hint_address: 'अभी केवल मोसले होसाहल्ली (पिन: 573212) के लिए उपलब्ध',
    registration_hint_username: '3–30 अक्षर; अक्षर, अंक, बिंदु, अंडरस्कोर या हाइफ़न',
    registration_hint_password: '10+ अक्षर; बड़े-छोटे अक्षर, संख्या और विशेष चिह्न शामिल करें', gps_use_location: 'मेरी GPS लोकेशन उपयोग करें',
    request_offline_notice: 'ऑफ़लाइन-प्रथम बफर:', request_offline_copy: 'इंटरनेट बंद होने पर भी अनुरोध सुरक्षित रूप से भेजें। यह स्थानीय रूप से सहेजा जाएगा और कनेक्शन लौटने पर अपने आप अपलोड होगा।',
    resident_details: 'निवासी विवरण (सत्यापित खाता)', pickup_location: 'पिकअप स्थान',
    request_pickup_days: 'निर्धारित संग्रह तिथियाँ खोलने के लिए पहले कचरे का प्रकार चुनें।',
    date_select_type: 'कृपया पहले कचरे का प्रकार चुनें।', date_available_days: 'उपलब्ध संग्रह दिन:', date_time_label: 'समय:',
    date_auto_postpone: '(अनुमोदित न हुए अनुरोध एक दिन पहले स्वतः स्थगित होंगे।)',
    date_mismatch: 'चुनी गई तिथि इस कचरे के संग्रह कार्यक्रम से मेल नहीं खाती। कृपया सही दिन चुनें।',
    date_available_template: 'उपलब्ध संग्रह दिन: {days} • समय: {time} (अनुमोदित न हुए अनुरोध एक दिन पहले स्वतः स्थगित होंगे।)',
    request_option_wet: '🌱 गीला कचरा (जैव अपघटनीय - सोम, बुध, शुक्र)', request_option_dry: '♻️ सूखा कचरा (पुनर्चक्रण योग्य - मंगल, शनि)',
    request_option_hazard: '⚠️ खतरनाक कचरा (बैटरियाँ/रसायन - गुरु)',
    classification_voice: '🎙️ आवाज़', classification_photo: '📸 फ़ोटो स्कैन', classification_quick: 'त्वरित विकल्प:',
    classification_preview_alt: 'स्कैन किए गए कचरे का पूर्वावलोकन',
    classification_photo_scan: 'फ़ोटो स्कैन', classification_scanned: 'स्कैन की गई छवि:', classification_matching: 'दृश्य कचरा पहचान मिलान जारी...',
    classification_empty: 'कचरे की वस्तु का नाम दर्ज करें।', classification_invalid_image: 'मान्य छवि फ़ाइल चुनें (JPG, PNG, WEBP आदि)।',
    classification_listening: '🔴 सुन रहा है...', classification_no_speech: 'इस ब्राउज़र में आवाज़ पहचान समर्थित नहीं है।',
    classifier_title: 'कचरा वस्तु वर्गीकरण', awareness_heading: 'कचरे के प्रकार देखें', awareness_dialog_close: 'श्रेणी मार्गदर्शिका बंद करें',
    awareness_view_schedules: 'संग्रह समय-सारणी देखें', dashboard_track: 'अपने कचरा संग्रह अनुरोधों और नगरपालिका पिकअप स्थिति पर नज़र रखें।',
    dashboard_welcome: 'स्वागत है,', dashboard_title: 'मेरा निवासी डैशबोर्ड | वेस्ट हेल्पर',
    dashboard_more_options: 'अन्य विकल्प', dashboard_total: 'कुल अनुरोध', dashboard_pending: 'लंबित', dashboard_approved: 'स्वीकृत',
    dashboard_completed: 'पूर्ण', dashboard_account: 'खाता:', dashboard_mobile: 'मोबाइल:', dashboard_address: 'पता:',
    dashboard_notifications: 'प्लेटफ़ॉर्म सूचनाएँ', dashboard_mark_read: 'सभी पढ़े हुए चिह्नित करें', dashboard_requests: 'मेरे संग्रह अनुरोध',
    dashboard_total_label: 'कुल:', dashboard_pickup_date: 'संग्रह तिथि:', dashboard_time: 'समय:', dashboard_postponed_from: 'से स्थगित',
    dashboard_note: 'टिप्पणी:', dashboard_synced: 'ऑफ़लाइन बफर से सिंक', dashboard_submitted: 'दर्ज',
    dashboard_pending_review: 'समीक्षा लंबित', dashboard_cancel: 'रद्द करें', dashboard_confirmed: 'स्वीकृत और पुष्ट',
    dashboard_empty: 'आपने अभी तक कोई संग्रह अनुरोध नहीं भेजा है।', dashboard_first_request: 'पहला अनुरोध दर्ज करें',
    dashboard_profile_title: 'संपर्क विवरण अपडेट करें', dashboard_profile_help: 'बदलाव आपके खाते और भविष्य के अनुरोधों पर लागू होंगे। पुराने अनुरोधों में पहले के विवरण रहेंगे।',
    dashboard_mobile_label: 'मोबाइल नंबर', dashboard_address_label: 'पूरा पता', dashboard_service_area: 'पता सेवा अभी मोसले होसाहल्ली (573212) तक सीमित है।',
    dashboard_save: 'बदलाव सहेजें', request_submitted: 'संग्रह अनुरोध सफलतापूर्वक भेजा गया! पुष्टि और समय-सारणी अपडेट यहाँ मिलेंगे।',
    request_canceled: 'संग्रह अनुरोध सफलतापूर्वक रद्द किया गया।', awareness_rules: 'रोज़मर्रा में कचरा कम करने के सुनहरे नियम',
    awareness_reduce: 'कम करें:', awareness_reuse: 'पुनः उपयोग करें:', awareness_rinse: 'धोएँ और सुखाएँ:', awareness_compost: 'घर पर खाद बनाएँ:',
    classifier_search_voice: 'वस्तु की आवाज़ से खोज', classifier_back: 'मुखपृष्ठ पर लौटें'
  },
  kn: {
    language_label: 'ಭಾಷೆ', schedule_eyebrow: 'ನಿವಾಸಿ ಸಂಗ್ರಹ ಮಾರ್ಗದರ್ಶಿ', today_pickup: 'ಇಂದಿನ ಸಂಗ್ರಹ',
    schedule_wet_bin: 'ಹಸಿರು ಡಬ್ಬಿ · ಜೈವಿಕವಾಗಿ ವಿಘಟನೀಯ', schedule_wet_title: 'ಹಸಿ ಮತ್ತು ಸಾವಯವ ತ್ಯಾಜ್ಯ',
    schedule_wet_desc: 'ಆಹಾರದ ಉಳಿಕೆ, ಹಣ್ಣು-ತರಕಾರಿ ಸಿಪ್ಪೆ, ಹೂವು ಮತ್ತು ತೋಟದ ಕತ್ತರಿಕೆ. ಗೊಬ್ಬರಕ್ಕಾಗಿ ಪ್ಲಾಸ್ಟಿಕ್ ಅನ್ನು ಬೇರ್ಪಡಿಸಿ.',
    collection_window: 'ಸಂಗ್ರಹ ಸಮಯ', preparation: 'ಸಿದ್ಧತೆ',
    schedule_wet_prep: 'ಹೆಚ್ಚುವರಿ ದ್ರವವನ್ನು ಬಸಿದು, ಪ್ಯಾಕಿಂಗ್ ತೆಗೆದು ಹಸಿರು ಡಬ್ಬಿಗೆ ಹಾಕಿ.',
    book_wet_pickup: 'ಹಸಿ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೋರಿಕೆ', schedule_dry_bin: 'ನೀಲಿ ಡಬ್ಬಿ · ಮರುಬಳಕೆ',
    schedule_dry_title: 'ಒಣ ಮರುಬಳಕೆ ತ್ಯಾಜ್ಯ', schedule_dry_desc: 'ಕಾಗದ, ಮಡಚಿದ ರಟ್ಟಿನ ಪೆಟ್ಟಿಗೆ, ಸ್ವಚ್ಛ ಪ್ಲಾಸ್ಟಿಕ್ ಬಾಟಲಿ, ತೊಳೆದ ಹಾಲಿನ ಪ್ಯಾಕೆಟ್, ಲೋಹದ ಡಬ್ಬಿ ಮತ್ತು ಗಾಜಿನ ಬಾಟಲಿ.',
    schedule_dry_prep: 'ಪಾತ್ರೆಗಳನ್ನು ಖಾಲಿ ಮಾಡಿ, ತೊಳೆದು ಒಣಗಿಸಿ. ರಟ್ಟನ್ನು ಮಡಚಿ; ಆಹಾರದ ಉಳಿಕೆ ಇರದಂತೆ ಮಾಡಿ.',
    book_dry_pickup: 'ಒಣ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೋರಿಕೆ', schedule_hazard_bin: 'ಪ್ರತ್ಯೇಕ · ತಜ್ಞರ ನಿರ್ವಹಣೆ',
    schedule_hazard_title: 'ಮನೆಯ ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ', schedule_hazard_desc: 'ಬ್ಯಾಟರಿ, ಬಣ್ಣ ಮತ್ತು ಏರೋಸಾಲ್ ಡಬ್ಬಿ, ಟ್ಯೂಬ್‌ಲೈಟ್ ಮತ್ತು ಅವಧಿ ಮೀರಿದ ಔಷಧಿ. ಅಧಿಕೃತ ಸಿಬ್ಬಂದಿಗೆ ಮಾತ್ರ ನೀಡಿ.',
    schedule_hazard_prep: 'ರಾಸಾಯನಿಕಗಳನ್ನು ಮುಚ್ಚಿ, ಲೇಬಲ್ ಸಹಿತ ಇಡಿ. ತೆರೆದ ಬ್ಯಾಟರಿ ತುದಿಗೆ ಟೇಪ್ ಹಾಕಿ; ಮನೆಯ ತ್ಯಾಜ್ಯದೊಂದಿಗೆ ಬೆರೆಸಬೇಡಿ.',
    book_hazard_pickup: 'ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೋರಿಕೆ', schedule_ewaste_bin: 'ಇ-ತ್ಯಾಜ್ಯ · ಅಧಿಕೃತ ಮರುಬಳಕೆದಾರ',
    schedule_ewaste_title: 'ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್ ಮತ್ತು ಇ-ತ್ಯಾಜ್ಯ', schedule_ewaste_desc: 'ಫೋನ್, ಕಂಪ್ಯೂಟರ್, ಚಾರ್ಜರ್, ಕೇಬಲ್ ಮತ್ತು ಸಣ್ಣ ವಿದ್ಯುತ್ ಉಪಕರಣಗಳಿಗೆ ತಜ್ಞರ ಮರುಪಡೆಯುವಿಕೆ ಅಗತ್ಯ.',
    schedule_ewaste_prep: 'ಸಾಧ್ಯವಾದರೆ ವೈಯಕ್ತಿಕ ಡೇಟಾವನ್ನು ಬ್ಯಾಕಪ್ ಮಾಡಿ ಅಳಿಸಿ. ಸಾಧನಗಳನ್ನು ಮುರಿಯದೆ, ಬ್ಯಾಟರಿಗಳನ್ನು ಹಾನಿಯಾಗದಂತೆ ಇಡಿ.',
    book_ewaste_pickup: 'ಇ-ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೋರಿಕೆ', schedule_residual_bin: 'ಉಳಿಕೆ · ಸುರಕ್ಷಿತವಾಗಿ ಸುತ್ತಿ',
    schedule_residual_title: 'ನೈರ್ಮಲ್ಯ ಮತ್ತು ಇತರ ತಿರಸ್ಕೃತ ತ್ಯಾಜ್ಯ', schedule_residual_desc: 'ಮಲಿನ ನೈರ್ಮಲ್ಯ ವಸ್ತುಗಳು, ಒಡೆದ ಸೆರಾಮಿಕ್ ಮತ್ತು ಸಾಮಾನ್ಯ ಮರುಬಳಕೆಗೆ ಸ್ವೀಕಾರವಾಗದ ವಸ್ತುಗಳು.',
    schedule_residual_window: 'ಸ್ಥಳೀಯ ಸೂಚನೆ ಅನುಸರಿಸಿ; ಇಲ್ಲಿ ಪ್ರತ್ಯೇಕ ಕೋರಿಕೆ ವಿಧ ಲಭ್ಯವಿಲ್ಲ.',
    schedule_residual_prep: 'ಮಲಿನ ನೈರ್ಮಲ್ಯ ತ್ಯಾಜ್ಯವನ್ನು ಮುಚ್ಚಿ. ಚೂಪಾದ ಗಾಜು ಅಥವಾ ಸೆರಾಮಿಕ್ ಅನ್ನು ಗಟ್ಟಿಯಾದ ರಟ್ಟಿನಲ್ಲಿ ಸುತ್ತಿ ಗುರುತಿಸಿ.',
    review_reject_guidance: 'ವಿಲೇವಾರಿ ಮಾರ್ಗದರ್ಶಿ ನೋಡಿ', schedule_protocol_eyebrow: 'ಸಂಗ್ರಹಕ್ಕೂ ಮೊದಲು',
    schedule_protocol_title: 'ಕೆಲವು ಸರಳ ಸಿದ್ಧತಾ ಹಂತಗಳು',
    schedule_protocol_one: 'ವಿಂಗಡಿಸಿದ ತ್ಯಾಜ್ಯವನ್ನು ಸಂಗ್ರಹ ಸಮಯಕ್ಕಿಂತ ಸುಮಾರು 15 ನಿಮಿಷ ಮೊದಲು ಹೊರಗಿಡಿ.',
    schedule_protocol_two: 'ಅಪಾಯಕಾರಿ ವಸ್ತುಗಳನ್ನು ಆಹಾರ ತ್ಯಾಜ್ಯ ಮತ್ತು ಮರುಬಳಕೆ ವಸ್ತುಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿಡಿ.',
    schedule_protocol_three: 'ಸಂಗ್ರಹ ತಪ್ಪಿದರೆ ಈ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಕೋರಿಕೆ ಸಲ್ಲಿಸಿ.',
    schedule_protocol_four: 'ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಉಳಿಸಿದ ಕೋರಿಕೆಗಳು ಇಂಟರ್ನೆಟ್ ಮರಳಿದಾಗ ಸಿಂಕ್ ಆಗುತ್ತವೆ.',
    admin_title: 'ವೇಸ್ಟ್ ಹೆಲ್ಪರ್ · ನಿರ್ವಾಹಕ ನಿಯಂತ್ರಣ ಕೇಂದ್ರ', admin_authority: 'ಏಕೈಕ ನಿರ್ವಾಹಕ ಅಧಿಕಾರ',
    admin_export: 'CSV ವರದಿ ರಫ್ತು', admin_change_password: 'ಪಾಸ್‌ವರ್ಡ್ ಬದಲಿಸಿ',
    admin_sign_out: 'ನಿರ್ವಾಹಕ ನಿರ್ಗಮಿಸಿ', admin_registered_users: 'ನೋಂದಾಯಿತ ಬಳಕೆದಾರರು', admin_total_requests: 'ಒಟ್ಟು ಕೋರಿಕೆಗಳು',
    admin_pending_approvals: 'ಬಾಕಿ ಅನುಮೋದನೆಗಳು', admin_scheduled_approved: 'ನಿಗದಿತ / ಅನುಮೋದಿತ', admin_completed_pickups: 'ಪೂರ್ಣಗೊಂಡ ಸಂಗ್ರಹಗಳು',
    admin_analytics: 'ಸಮುದಾಯ ತ್ಯಾಜ್ಯ ವಿಶ್ಲೇಷಣೆ ಮತ್ತು ಪರಿಸರದ ಪರಿಣಾಮ', admin_segregation_ratio: 'ತ್ಯಾಜ್ಯ ವರ್ಗ ವಿಂಗಡಣೆ ಪ್ರಮಾಣ',
    admin_registered_residents: 'ನೋಂದಾಯಿತ ನಿವಾಸಿಗಳು', admin_offline_syncs: 'ಆಫ್‌ಲೈನ್ ಬಫರ್ ಸಿಂಕ್‌ಗಳು',
    admin_requests_heading: 'ಸಮುದಾಯ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳು', admin_auto_completed: 'ಸಂಗ್ರಹ ದಿನಾಂಕ ಕಳೆದಾಗ ಸ್ವಯಂ ಪೂರ್ಣಗೊಳ್ಳುತ್ತದೆ',
    admin_search: 'ನಿವಾಸಿ, ಫೋನ್ ಅಥವಾ ವಿಳಾಸ ಹುಡುಕಿ...', admin_all_statuses: 'ಎಲ್ಲಾ ಸ್ಥಿತಿಗಳು', admin_all_streams: 'ಎಲ್ಲಾ ತ್ಯಾಜ್ಯ ವಿಧಗಳು',
    admin_resident: 'ನಿವಾಸಿ', admin_contact: 'ಸಂಪರ್ಕ', admin_stream: 'ತ್ಯಾಜ್ಯ ವಿಧ', admin_address: 'ವಿಳಾಸ', admin_location: 'ಸ್ಥಳ',
    admin_pickup_date: 'ಸಂಗ್ರಹ ದಿನಾಂಕ', admin_notes: 'ಟಿಪ್ಪಣಿಗಳು', admin_sync_source: 'ಸಿಂಕ್ ಮೂಲ', admin_status_actions: 'ಸ್ಥಿತಿ ಮತ್ತು ಕ್ರಮಗಳು',
    admin_registered_address: 'ನೋಂದಾಯಿತ ವಿಳಾಸ', admin_offline_buffer: 'ಆಫ್‌ಲೈನ್ ಬಫರ್', admin_direct_cloud: 'ನೇರ ಕ್ಲೌಡ್',
    admin_approve: 'ಕೋರಿಕೆ ಅನುಮೋದಿಸಿ', admin_postpone: 'ಮುಂದೂಡಿ', admin_no_requests: 'ಇನ್ನೂ ಯಾವುದೇ ಸಂಗ್ರಹ ಕೋರಿಕೆ ಸಲ್ಲಿಸಿಲ್ಲ.',
    admin_audit_title: 'ನಿರ್ವಾಹಕ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಆಡಿಟ್ ದಾಖಲೆಗಳು (ಇತ್ತೀಚಿನ 10 ಘಟನೆಗಳು)', admin_timestamp: 'ಸಮಯ',
    admin_security_event: 'ಭದ್ರತಾ ಘಟನೆ', admin_user_account: 'ಬಳಕೆದಾರ ಖಾತೆ', admin_origin_ip: 'ಮೂಲ IP ವಿಳಾಸ', admin_details: 'ವಿವರಗಳು',
    admin_anonymous: 'ಅನಾಮಧೇಯ', admin_postpone_title: 'ಕೋರಿಕೆಯನ್ನು ಮುಂದೂಡಿ',
    admin_postpone_help: 'ನಂತರದ ನಿಗದಿತ ಸಂಗ್ರಹ ದಿನಾಂಕ ಆಯ್ಕೆಮಾಡಿ. ನಿವಾಸಿಗೆ ಮಾಹಿತಿ ನೀಡಲಾಗುತ್ತದೆ.', admin_new_date: 'ಹೊಸ ಸಂಗ್ರಹ ದಿನಾಂಕ',
    admin_collection_time: 'ಸಂಗ್ರಹ ಸಮಯ', admin_postpone_reason: 'ಮುಂದೂಡುವ ಕಾರಣ', admin_optional_note: 'ನಿವಾಸಿಗೆ ಐಚ್ಛಿಕ ಟಿಪ್ಪಣಿ',
    cancel: 'ರದ್ದುಮಾಡಿ', admin_confirm_postpone: 'ಮುಂದೂಡುವುದನ್ನು ದೃಢೀಕರಿಸಿ', admin_password_title: 'ನಿರ್ವಾಹಕ ಪಾಸ್‌ವರ್ಡ್ ಬದಲಿಸಿ',
    admin_password_help: 'ದೊಡ್ಡ-ಚಿಕ್ಕ ಅಕ್ಷರ, ಸಂಖ್ಯೆ ಮತ್ತು ಚಿಹ್ನೆಯೊಂದಿಗೆ ಕನಿಷ್ಠ 12 ಅಕ್ಷರ ಬಳಸಿ.',
    admin_current_password: 'ಪ್ರಸ್ತುತ ಪಾಸ್‌ವರ್ಡ್', admin_new_password: 'ಹೊಸ ಪಾಸ್‌ವರ್ಡ್', admin_confirm_password: 'ಹೊಸ ಪಾಸ್‌ವರ್ಡ್ ದೃಢೀಕರಿಸಿ',
    admin_save_password: 'ಹೊಸ ಪಾಸ್‌ವರ್ಡ್ ಉಳಿಸಿ', admin_login_badge: 'ಏಕೈಕ ನಿರ್ವಾಹಕ ಅಧಿಕಾರ', admin_login_title: 'ನಿರ್ವಾಹಕ ಪೋರ್ಟಲ್',
    admin_login_subtitle: 'ನಿರ್ಬಂಧಿತ ಪುರಸಭೆ ನಿಯಂತ್ರಣ ಕೇಂದ್ರ. ಪ್ರತ್ಯೇಕ ದೃಢೀಕರಣ ವಲಯ.', admin_username: 'ನಿರ್ವಾಹಕ ಬಳಕೆದಾರ ಹೆಸರು',
    admin_login_password: 'ನಿರ್ವಾಹಕ ಪಾಸ್‌ವರ್ಡ್', admin_authenticate: 'ನಿರ್ವಾಹಕರನ್ನು ದೃಢೀಕರಿಸಿ', admin_security_notice: 'ಭದ್ರತಾ ಸೂಚನೆ:',
    admin_security_copy: 'ಈ ಪ್ರತ್ಯೇಕ ಪ್ರವೇಶ ಬಿಂದುವನ್ನು ಕಟ್ಟುನಿಟ್ಟಾಗಿ ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಲಾಗುತ್ತದೆ. ಪರಿಶೀಲಿತ ಸಿಸ್ಟಮ್ ನಿರ್ವಾಹಕರಿಗೆ ಮಾತ್ರ ಅನುಮತಿ ಇದೆ. ಎಲ್ಲಾ ದೃಢೀಕರಣ ಅವಧಿಗಳು ಮತ್ತು ಪ್ರವೇಶ ಪ್ರಯತ್ನಗಳನ್ನು ಪರಿಶೀಲಿಸಿ ಆಡಿಟ್ ದಾಖಲೆಯಲ್ಲಿ ಉಳಿಸಲಾಗುತ್ತದೆ.',
    network_status: 'ನೆಟ್‌ವರ್ಕ್ ಸಂಪರ್ಕ ಸ್ಥಿತಿ', network_syncing: 'ಸಿಂಕ್ ಆಗುತ್ತಿದೆ...', network_offline_buffer: 'ಆಫ್‌ಲೈನ್ ಬಫರ್',
    sync_success_count: '✅ {count} ಕೋರಿಕೆಗಳು ಕ್ಲೌಡ್‌ಗೆ ಯಶಸ್ವಿಯಾಗಿ ಸಿಂಕ್ ಆಗಿವೆ!', offline_saved_title: 'ಆಫ್‌ಲೈನ್ ಬಫರ್‌ನಲ್ಲಿ ಉಳಿಸಲಾಗಿದೆ!',
    offline_tracking_id: 'ತಾತ್ಕಾಲಿಕ ಟ್ರ್ಯಾಕಿಂಗ್ ID:', offline_auto_sync: 'ಸ್ವಯಂ ಸಿಂಕ್ ಸಕ್ರಿಯ:',
    offline_auto_sync_copy: 'ಈ ಸಾಧನ ಇಂಟರ್ನೆಟ್‌ಗೆ ಮರುಸಂಪರ್ಕವಾದ ತಕ್ಷಣ ನಿಮ್ಮ ಕೋರಿಕೆ ಮತ್ತು ನಿರ್ದೇಶಾಂಕಗಳನ್ನು ಸಮುದಾಯ ಸರ್ವರ್‌ಗೆ ಅಪ್‌ಲೋಡ್ ಮಾಡಲಾಗುತ್ತದೆ.',
    offline_dashboard_link: 'ಬಳಕೆದಾರ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗೆ ಹೋಗಿ', offline_queued_requests: 'ಆಫ್‌ಲೈನ್ ಸರದಿಯ ಕೋರಿಕೆಗಳು', offline_sync_all: 'ಎಲ್ಲವನ್ನೂ ಈಗ ಸಿಂಕ್ ಮಾಡಿ',
    offline_queued_copy: 'ಈ ಕೋರಿಕೆಗಳನ್ನು ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಸಲ್ಲಿಸಲಾಗಿದೆ; ಇಂಟರ್ನೆಟ್ ಕಂಡಾಗ ಸ್ವಯಂ ಅಪ್‌ಲೋಡ್ ಆಗುತ್ತವೆ.', offline_date_label: 'ದಿನಾಂಕ:', offline_note_label: 'ಟಿಪ್ಪಣಿ:', none: 'ಯಾವುದೂ ಇಲ್ಲ',
    no_account: 'ಖಾತೆ ಇಲ್ಲವೇ?', already_registered: 'ಈಗಾಗಲೇ ನೋಂದಾಯಿಸಿದ್ದೀರಾ?', back_home: '← ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ',
    account_created: 'ಖಾತೆ ಯಶಸ್ವಿಯಾಗಿ ಸೃಷ್ಟಿಸಲಾಗಿದೆ! ನಿಮ್ಮ ವಿವರಗಳಿಂದ ಲಾಗಿನ್ ಮಾಡಿ.',
    login_description: 'ನಿಮ್ಮ ಸಂಗ್ರಹ ಇತಿಹಾಸ ನೋಡಿ ಮತ್ತು ಪಿಕಪ್ ಕೋರಿಕೆ ಸಲ್ಲಿಸಿ', register_description: 'ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೋರಿಕೆ ಸಲ್ಲಿಸಲು ಮತ್ತು ಗಮನಿಸಲು ಖಾತೆ ರಚಿಸಿ',
    confirm_password_label: 'ಪಾಸ್‌ವರ್ಡ್ ದೃಢೀಕರಿಸಿ', registration_hint_phone: '6–9ರಿಂದ ಆರಂಭವಾಗುವ ಸರಿಯಾದ 10 ಅಂಕಿಯ ಮೊಬೈಲ್ ಸಂಖ್ಯೆ ನಮೂದಿಸಿ',
    registration_hint_address: 'ಪ್ರಸ್ತುತ ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ (ಪಿನ್: 573212) ಪ್ರದೇಶಕ್ಕೆ ಮಾತ್ರ', registration_hint_username: '3–30 ಅಕ್ಷರಗಳು; ಅಕ್ಷರ, ಸಂಖ್ಯೆ, ಚುಕ್ಕೆ, ಅಂಡರ್‌ಸ್ಕೋರ್ ಅಥವಾ ಹೈಫನ್',
    registration_hint_password: '10+ ಅಕ್ಷರಗಳು; ದೊಡ್ಡ-ಚಿಕ್ಕ ಅಕ್ಷರ, ಸಂಖ್ಯೆ ಮತ್ತು ವಿಶೇಷ ಚಿಹ್ನೆ ಬಳಸಿ', gps_use_location: 'ನನ್ನ GPS ಸ್ಥಳ ಬಳಸಿ',
    request_offline_notice: 'ಆಫ್‌ಲೈನ್-ಮೊದಲ ಬಫರ್:', request_offline_copy: 'ಇಂಟರ್ನೆಟ್ ಕಡಿತವಾದರೂ ಕೋರಿಕೆಯನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಸಲ್ಲಿಸಬಹುದು. ಸ್ಥಳೀಯವಾಗಿ ಉಳಿಸಿ, ಸಂಪರ್ಕ ಮರಳಿದಾಗ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಅಪ್‌ಲೋಡ್ ಮಾಡಲಾಗುತ್ತದೆ.',
    resident_details: 'ನಿವಾಸಿ ವಿವರಗಳು (ಪರಿಶೀಲಿತ ಖಾತೆ)', pickup_location: 'ಪಿಕಪ್ ಸ್ಥಳ',
    request_pickup_days: 'ನಿಗದಿತ ಪಿಕಪ್ ದಿನಾಂಕಗಳನ್ನು ತೆರೆಯಲು ಮೊದಲು ತ್ಯಾಜ್ಯದ ವಿಧ ಆಯ್ಕೆಮಾಡಿ.', date_select_type: 'ಮೊದಲು ತ್ಯಾಜ್ಯದ ವಿಧ ಆಯ್ಕೆಮಾಡಿ.',
    date_available_days: 'ಲಭ್ಯವಿರುವ ಪಿಕಪ್ ದಿನಗಳು:', date_time_label: 'ಸಮಯ:', date_auto_postpone: '(ಅನುಮೋದನೆಯಾಗದ ಕೋರಿಕೆಗಳನ್ನು ಒಂದು ದಿನ ಮೊದಲು ಸ್ವಯಂ ಮುಂದೂಡಲಾಗುತ್ತದೆ.)',
    date_mismatch: 'ಆಯ್ಕೆ ಮಾಡಿದ ದಿನಾಂಕ ಈ ತ್ಯಾಜ್ಯದ ಪಿಕಪ್ ವೇಳಾಪಟ್ಟಿಗೆ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ. ಸರಿಯಾದ ದಿನ ಆಯ್ಕೆಮಾಡಿ.',
    date_available_template: 'ಲಭ್ಯವಿರುವ ಸಂಗ್ರಹ ದಿನಗಳು: {days} • ಸಮಯ: {time} (ಅನುಮೋದನೆಯಾಗದ ಕೋರಿಕೆಗಳನ್ನು ಒಂದು ದಿನ ಮೊದಲು ಸ್ವಯಂ ಮುಂದೂಡಲಾಗುತ್ತದೆ.)',
    request_option_wet: '🌱 ಹಸಿ ತ್ಯಾಜ್ಯ (ಜೈವಿಕವಾಗಿ ವಿಘಟನೀಯ - ಸೋಮ, ಬುಧ, ಶುಕ್ರ)', request_option_dry: '♻️ ಒಣ ತ್ಯಾಜ್ಯ (ಮರುಬಳಕೆ - ಮಂಗಳ, ಶನಿ)',
    request_option_hazard: '⚠️ ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ (ಬ್ಯಾಟರಿ/ರಾಸಾಯನಿಕ - ಗುರು)',
    classification_voice: '🎙️ ಧ್ವನಿ', classification_photo: '📸 ಫೋಟೋ ಸ್ಕ್ಯಾನ್', classification_quick: 'ತ್ವರಿತ ಆಯ್ಕೆಗಳು:',
    classification_preview_alt: 'ಸ್ಕ್ಯಾನ್ ಮಾಡಿದ ತ್ಯಾಜ್ಯದ ಮುನ್ನೋಟ',
    classification_photo_scan: 'ಫೋಟೋ ಸ್ಕ್ಯಾನ್', classification_scanned: 'ಸ್ಕ್ಯಾನ್ ಮಾಡಿದ ಚಿತ್ರ:', classification_matching: 'ಚಿತ್ರದ ತ್ಯಾಜ್ಯ ವರ್ಗ ಹೊಂದಿಸಲಾಗುತ್ತಿದೆ...',
    classification_empty: 'ತ್ಯಾಜ್ಯ ವಸ್ತುವಿನ ಹೆಸರನ್ನು ನಮೂದಿಸಿ.', classification_invalid_image: 'ಸರಿಯಾದ ಚಿತ್ರ ಫೈಲ್ ಆಯ್ಕೆಮಾಡಿ (JPG, PNG, WEBP ಇತ್ಯಾದಿ).',
    classification_listening: '🔴 ಕೇಳುತ್ತಿದೆ...', classification_no_speech: 'ಈ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಧ್ವನಿ ಗುರುತಿಸುವಿಕೆ ಲಭ್ಯವಿಲ್ಲ.',
    classifier_title: 'ತ್ಯಾಜ್ಯ ವಸ್ತು ವರ್ಗೀಕರಣ', awareness_heading: 'ತ್ಯಾಜ್ಯದ ವಿಧಗಳನ್ನು ನೋಡಿ', awareness_dialog_close: 'ವರ್ಗ ಮಾರ್ಗದರ್ಶಿ ಮುಚ್ಚಿ',
    awareness_view_schedules: 'ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿ ನೋಡಿ', dashboard_track: 'ಸಲ್ಲಿಸಿದ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳು ಮತ್ತು ಪುರಸಭೆ ಪಿಕಪ್ ಸ್ಥಿತಿಯನ್ನು ಗಮನಿಸಿ.',
    dashboard_welcome: 'ಸ್ವಾಗತ,', dashboard_title: 'ನನ್ನ ನಿವಾಸಿ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ | ವೇಸ್ಟ್ ಹೆಲ್ಪರ್',
    dashboard_more_options: 'ಹೆಚ್ಚಿನ ಆಯ್ಕೆಗಳು', dashboard_total: 'ಒಟ್ಟು ಕೋರಿಕೆಗಳು', dashboard_pending: 'ಬಾಕಿ', dashboard_approved: 'ಅನುಮೋದಿತ',
    dashboard_completed: 'ಪೂರ್ಣಗೊಂಡಿದೆ', dashboard_account: 'ಖಾತೆ:', dashboard_mobile: 'ಮೊಬೈಲ್:', dashboard_address: 'ವಿಳಾಸ:',
    dashboard_notifications: 'ವೇದಿಕೆ ಸೂಚನೆಗಳು', dashboard_mark_read: 'ಎಲ್ಲವನ್ನೂ ಓದಿದಂತೆ ಗುರುತಿಸಿ', dashboard_requests: 'ನನ್ನ ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳು',
    dashboard_total_label: 'ಒಟ್ಟು:', dashboard_pickup_date: 'ಪಿಕಪ್ ದಿನಾಂಕ:', dashboard_time: 'ಸಮಯ:', dashboard_postponed_from: 'ಇಂದ ಮುಂದೂಡಲಾಗಿದೆ',
    dashboard_note: 'ಟಿಪ್ಪಣಿ:', dashboard_synced: 'ಆಫ್‌ಲೈನ್ ಬಫರ್‌ನಿಂದ ಸಿಂಕ್', dashboard_submitted: 'ಸಲ್ಲಿಸಲಾಗಿದೆ',
    dashboard_pending_review: 'ಪರಿಶೀಲನೆ ಬಾಕಿ', dashboard_cancel: 'ರದ್ದುಮಾಡಿ', dashboard_confirmed: 'ಅನುಮೋದಿಸಿ ದೃಢೀಕರಿಸಲಾಗಿದೆ',
    dashboard_empty: 'ನೀವು ಇನ್ನೂ ಯಾವುದೇ ಸಂಗ್ರಹ ಕೋರಿಕೆ ಸಲ್ಲಿಸಿಲ್ಲ.', dashboard_first_request: 'ಮೊದಲ ಕೋರಿಕೆ ಸಲ್ಲಿಸಿ',
    dashboard_profile_title: 'ಸಂಪರ್ಕ ವಿವರಗಳನ್ನು ನವೀಕರಿಸಿ', dashboard_profile_help: 'ಬದಲಾವಣೆಗಳು ನಿಮ್ಮ ಖಾತೆ ಮತ್ತು ಮುಂದಿನ ಕೋರಿಕೆಗಳಿಗೆ ಅನ್ವಯಿಸುತ್ತವೆ. ಹಳೆಯ ಕೋರಿಕೆಗಳಲ್ಲಿ ಸಲ್ಲಿಸಿದ ವಿವರಗಳೇ ಉಳಿಯುತ್ತವೆ.',
    dashboard_mobile_label: 'ಮೊಬೈಲ್ ಸಂಖ್ಯೆ', dashboard_address_label: 'ಪೂರ್ಣ ವಿಳಾಸ', dashboard_service_area: 'ವಿಳಾಸ ಸೇವೆ ಪ್ರಸ್ತುತ ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ (573212)ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿದೆ.',
    dashboard_save: 'ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಿ', request_submitted: 'ಸಂಗ್ರಹ ಕೋರಿಕೆ ಯಶಸ್ವಿಯಾಗಿ ಸಲ್ಲಿಸಲಾಗಿದೆ! ದೃಢೀಕರಣ ಮತ್ತು ವೇಳಾಪಟ್ಟಿ ನವೀಕರಣಗಳು ಇಲ್ಲಿ ಸಿಗುತ್ತವೆ.',
    request_canceled: 'ಸಂಗ್ರಹ ಕೋರಿಕೆಯನ್ನು ಯಶಸ್ವಿಯಾಗಿ ರದ್ದುಮಾಡಲಾಗಿದೆ.', awareness_rules: 'ದೈನಂದಿನ ತ್ಯಾಜ್ಯ ಕಡಿತದ ಸುವರ್ಣ ನಿಯಮಗಳು',
    awareness_reduce: 'ಕಡಿಮೆ ಮಾಡಿ:', awareness_reuse: 'ಮರುಬಳಸಿ:', awareness_rinse: 'ತೊಳೆದು ಒಣಗಿಸಿ:', awareness_compost: 'ಮನೆಯಲ್ಲಿ ಗೊಬ್ಬರ ಮಾಡಿ:',
    classifier_search_voice: 'ಧ್ವನಿಯಿಂದ ವಸ್ತು ಹುಡುಕಿ', classifier_back: 'ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ'
  }
};

Object.keys(EXTRA_TRANSLATIONS).forEach((lang) => Object.assign(TRANSLATIONS[lang], EXTRA_TRANSLATIONS[lang]));
Object.assign(TRANSLATIONS.en, {
  awareness_page_title: 'Waste Awareness | Waste Helper', register_page_title: 'Resident Registration | Waste Helper',
  classification_page_title: 'Waste Classification | Waste Helper', request_page_title: 'Submit Collection Request | Waste Helper',
  user_login_page_title: 'Resident Login | Waste Helper',
  schedules_page_title: 'Collection Schedules | Waste Helper', admin_dashboard_page_title: 'Administrator Control Center | Waste Helper',
  admin_login_page_title: 'Dedicated Administrator Portal | Waste Helper', blocked_page_title: '403 - Administrator Access Prohibited in Browser',
  blocked_title: 'Admin Browser Access Disabled',
  blocked_copy: 'To keep community records completely safe from unauthorized external access, the Administrator Portal does not open in web browsers.',
  blocked_method: '💻 Authorized Access Method:', blocked_return: 'Return to Resident Home Page',
  stream_wet: 'Wet Waste', stream_dry: 'Dry Waste', stream_hazard: 'Hazardous', admin_previous_date: 'was',
  admin_postponed_label: 'Postponed:', admin_postponed: 'Postponed', admin_approved: 'Approved', admin_completed: 'Completed'
});
Object.assign(TRANSLATIONS.hi, {
  awareness_page_title: 'कचरा जागरूकता | वेस्ट हेल्पर', register_page_title: 'निवासी पंजीकरण | वेस्ट हेल्पर',
  classification_page_title: 'कचरा वर्गीकरण | वेस्ट हेल्पर', request_page_title: 'संग्रह अनुरोध भेजें | वेस्ट हेल्पर',
  user_login_page_title: 'निवासी लॉग इन | वेस्ट हेल्पर',
  schedules_page_title: 'संग्रह समय-सारणी | वेस्ट हेल्पर', admin_dashboard_page_title: 'प्रशासक नियंत्रण केंद्र | वेस्ट हेल्पर',
  admin_login_page_title: 'समर्पित प्रशासक पोर्टल | वेस्ट हेल्पर', blocked_page_title: '403 - ब्राउज़र में प्रशासक पहुँच निषिद्ध',
  blocked_title: 'ब्राउज़र में प्रशासक पहुँच बंद है',
  blocked_copy: 'सामुदायिक रिकॉर्ड को अनधिकृत बाहरी पहुँच से सुरक्षित रखने के लिए प्रशासक पोर्टल वेब ब्राउज़र में नहीं खुलता।',
  blocked_method: '💻 अधिकृत पहुँच का तरीका:', blocked_return: 'निवासी मुख्य पृष्ठ पर लौटें',
  stream_wet: 'गीला कचरा', stream_dry: 'सूखा कचरा', stream_hazard: 'खतरनाक', admin_previous_date: 'पहले',
  admin_postponed_label: 'स्थगित:', admin_postponed: 'स्थगित', admin_approved: 'स्वीकृत', admin_completed: 'पूर्ण'
});
Object.assign(TRANSLATIONS.kn, {
  awareness_page_title: 'ತ್ಯಾಜ್ಯ ಜಾಗೃತಿ | ವೇಸ್ಟ್ ಹೆಲ್ಪರ್', register_page_title: 'ನಿವಾಸಿ ನೋಂದಣಿ | ವೇಸ್ಟ್ ಹೆಲ್ಪರ್',
  classification_page_title: 'ತ್ಯಾಜ್ಯ ವರ್ಗೀಕರಣ | ವೇಸ್ಟ್ ಹೆಲ್ಪರ್', request_page_title: 'ಸಂಗ್ರಹ ಕೋರಿಕೆ ಸಲ್ಲಿಸಿ | ವೇಸ್ಟ್ ಹೆಲ್ಪರ್',
  user_login_page_title: 'ನಿವಾಸಿ ಲಾಗಿನ್ | ವೇಸ್ಟ್ ಹೆಲ್ಪರ್',
  schedules_page_title: 'ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿ | ವೇಸ್ಟ್ ಹೆಲ್ಪರ್', admin_dashboard_page_title: 'ನಿರ್ವಾಹಕ ನಿಯಂತ್ರಣ ಕೇಂದ್ರ | ವೇಸ್ಟ್ ಹೆಲ್ಪರ್',
  admin_login_page_title: 'ಮೀಸಲಾದ ನಿರ್ವಾಹಕ ಪೋರ್ಟಲ್ | ವೇಸ್ಟ್ ಹೆಲ್ಪರ್', blocked_page_title: '403 - ಬ್ರೌಸರ್‌ನಲ್ಲಿ ನಿರ್ವಾಹಕ ಪ್ರವೇಶ ನಿಷೇಧಿಸಲಾಗಿದೆ',
  blocked_title: 'ಬ್ರೌಸರ್‌ನಲ್ಲಿ ನಿರ್ವಾಹಕ ಪ್ರವೇಶ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಲಾಗಿದೆ',
  blocked_copy: 'ಅನಧಿಕೃತ ಬಾಹ್ಯ ಪ್ರವೇಶದಿಂದ ಸಮುದಾಯದ ದಾಖಲೆಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡಲು ನಿರ್ವಾಹಕ ಪೋರ್ಟಲ್ ವೆಬ್ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ತೆರೆಯುವುದಿಲ್ಲ.',
  blocked_method: '💻 ಅಧಿಕೃತ ಪ್ರವೇಶ ವಿಧಾನ:', blocked_return: 'ನಿವಾಸಿ ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ',
  stream_wet: 'ಹಸಿ ತ್ಯಾಜ್ಯ', stream_dry: 'ಒಣ ತ್ಯಾಜ್ಯ', stream_hazard: 'ಅಪಾಯಕಾರಿ', admin_previous_date: 'ಹಿಂದೆ',
  admin_postponed_label: 'ಮುಂದೂಡಲಾಗಿದೆ:', admin_postponed: 'ಮುಂದೂಡಲಾಗಿದೆ', admin_approved: 'ಅನುಮೋದಿತ', admin_completed: 'ಪೂರ್ಣಗೊಂಡಿದೆ'
});
Object.assign(TRANSLATIONS.en, { language_select_aria: 'Choose language' });
Object.assign(TRANSLATIONS.hi, { language_select_aria: 'भाषा चुनें' });
Object.assign(TRANSLATIONS.kn, { language_select_aria: 'ಭಾಷೆ ಆಯ್ಕೆಮಾಡಿ' });

// Exact phrase translations cover legacy template copy and server-rendered notices
// while leaving form values and user-authored text untouched unless they match a known UI label.
const UI_PHRASES = {
  hi: {
    'Home': 'होम', 'Awareness': 'जागरूकता', 'Classification': 'वर्गीकरण', 'Schedules': 'समय-सारणी',
    'Request Collection': 'संग्रह अनुरोध', 'Login': 'लॉग इन', 'Register': 'पंजीकरण', 'My Dashboard': 'मेरा डैशबोर्ड', 'Logout': 'लॉग आउट',
    "Today's Pickup": 'आज का संग्रह', 'Book Wet Waste Pickup': 'गीले कचरे का पिकअप बुक करें',
    'Book Dry Waste Pickup': 'सूखे कचरे का पिकअप बुक करें', 'Book Hazardous Pickup': 'खतरनाक कचरे का पिकअप बुक करें',
    'RESIDENT COLLECTION GUIDE': 'निवासी संग्रह मार्गदर्शिका', 'Collection window': 'संग्रह का समय', 'Preparation': 'तैयारी',
    'Wet & organic waste': 'गीला और जैविक कचरा', 'Dry recyclable waste': 'सूखा पुनर्चक्रण योग्य कचरा',
    'Household hazardous waste': 'घरेलू खतरनाक कचरा', 'Electronics & e-waste': 'इलेक्ट्रॉनिक्स और ई-कचरा',
    'Sanitary & other rejects': 'स्वच्छता और अन्य अस्वीकृत कचरा', 'BEFORE COLLECTION': 'संग्रह से पहले',
    'A few simple preparation steps': 'तैयारी के कुछ आसान कदम', 'Language': 'भाषा', 'Choose language': 'भाषा चुनें',
    'Registered Users': 'पंजीकृत उपयोगकर्ता', 'Total Requests': 'कुल अनुरोध', 'Pending Approvals': 'लंबित स्वीकृतियाँ',
    'Scheduled / Approved': 'निर्धारित / स्वीकृत', 'Completed Pickups': 'पूर्ण संग्रह',
    'Community Waste Collection Requests': 'सामुदायिक कचरा संग्रह अनुरोध', 'All Statuses': 'सभी स्थितियाँ',
    'All Waste Streams': 'सभी कचरा प्रकार', 'Resident': 'निवासी', 'Contact': 'संपर्क', 'Waste Stream': 'कचरा प्रकार',
    'Address': 'पता', 'Location': 'स्थान', 'Pickup Date': 'संग्रह तिथि', 'Notes': 'टिप्पणियाँ', 'Sync Source': 'सिंक स्रोत',
    'Status & Actions': 'स्थिति और कार्य', 'Approve Request': 'अनुरोध स्वीकृत करें', 'Postpone': 'स्थगित करें',
    'Pending': 'लंबित', 'Approved': 'स्वीकृत', 'Completed': 'पूर्ण', 'Postponed': 'स्थगित',
    'No collection requests submitted yet.': 'अभी तक कोई संग्रह अनुरोध नहीं।', 'Cancel': 'रद्द करें',
    'Search resident, phone, or address...': 'निवासी, फ़ोन या पता खोजें...', 'Offline Buffer': 'ऑफ़लाइन बफर',
    'Direct Cloud': 'सीधा क्लाउड', 'Registered Address': 'पंजीकृत पता', 'Resident Details (Verified Account)': 'निवासी विवरण (सत्यापित खाता)',
    'Pickup Location': 'पिकअप स्थान', 'Preferred Collection Date': 'पसंदीदा संग्रह तिथि',
    'Special Instructions / Notes': 'विशेष निर्देश / टिप्पणियाँ', 'Confirm Password': 'पासवर्ड की पुष्टि करें',
    'Update Contact Details': 'संपर्क विवरण अपडेट करें', 'Save Changes': 'बदलाव सहेजें', 'More Options': 'अन्य विकल्प',
    'Platform Notifications': 'प्लेटफ़ॉर्म सूचनाएँ', 'My Collection Requests': 'मेरे संग्रह अनुरोध', 'Mark All Read': 'सभी पढ़े हुए चिह्नित करें',
    'Welcome,': 'स्वागत है,', 'Already registered?': 'पहले से पंजीकृत हैं?', "Don't have an account?": 'खाता नहीं है?',
    '← Back to Home': '← मुखपृष्ठ पर लौटें', 'Please select a waste type first.': 'कृपया पहले कचरे का प्रकार चुनें।',
    'Quick Picks:': 'त्वरित विकल्प:', 'Please enter an item name.': 'कचरे की वस्तु का नाम दर्ज करें.',
    'Identify & Classify': 'पहचानें और वर्गीकृत करें', 'Disposal Instructions:': 'निपटान निर्देश:', 'Standard Pickup Day:': 'सामान्य संग्रह दिन:',
    'Search Items': 'वस्तुएँ खोजें', 'Open menu': 'मेनू खोलें', 'Close menu': 'मेनू बंद करें', 'Online': 'ऑनलाइन', 'Offline': 'ऑफ़लाइन',
    'Interactive Waste Segregation Guide': 'इंटरैक्टिव कचरा पृथक्करण मार्गदर्शिका',
    'Select a waste stream to inspect bin rules, accepted materials, and municipal pickup windows.': 'डिब्बे के नियम, स्वीकार्य सामग्री और नगरपालिका संग्रह समय देखने के लिए कचरे का प्रकार चुनें।',
    'Full Waste Item Classifier →': 'पूरा कचरा वस्तु वर्गीकरण →', 'How Collection Requests Work': 'संग्रह अनुरोध कैसे काम करते हैं',
    'End-to-end verified doorstep pickup designed for reliability and zero landfill contamination.': 'विश्वसनीयता और लैंडफिल प्रदूषण घटाने के लिए सत्यापित घर-द्वार संग्रह व्यवस्था।',
    'View Full Schedules →': 'पूरी समय-सारणी देखें →', 'Register Resident Account': 'निवासी खाता पंजीकृत करें',
    'Pin Home & House Number': 'घर और मकान नंबर पिन करें', 'Track Status & Eco-Impact': 'स्थिति और पर्यावरणीय प्रभाव देखें',
    'Cleaner Neighborhoods Start at Source': 'स्वच्छ मोहल्ले की शुरुआत स्रोत से', 'Read Awareness Guide': 'जागरूकता मार्गदर्शिका पढ़ें',
    'Resident Login': 'निवासी लॉग इन', 'Interactive Waste Category Showcase': 'इंटरैक्टिव कचरा श्रेणी प्रदर्शन',
    'Green Bin • Biodegradable': 'हरा डिब्बा • जैव अपघटनीय', 'Wet & Organic Kitchen Waste': 'गीला और जैविक रसोई कचरा',
    'Collection Schedule': 'संग्रह समय-सारणी', 'Book Wet Waste Pickup': 'गीले कचरे का पिकअप बुक करें',
    'Blue Bin • Recyclable': 'नीला डिब्बा • पुनर्चक्रण योग्य', 'Clean Dry Recyclables': 'साफ़ सूखा पुनर्चक्रण योग्य कचरा',
    'Book Dry Waste Pickup': 'सूखे कचरे का पिकअप बुक करें', 'Separate • Authorized Handling': 'अलग रखें • अधिकृत संभाल',
    'Household Hazardous Waste': 'घरेलू खतरनाक कचरा', 'Book Hazardous Pickup': 'खतरनाक कचरे का पिकअप बुक करें',
    'E-Waste • Thursday Collection': 'ई-कचरा • गुरुवार संग्रह', 'Electronics & Electrical Devices': 'इलेक्ट्रॉनिक्स और विद्युत उपकरण',
    'Book E-Waste Pickup': 'ई-कचरे का पिकअप बुक करें', 'Wrapped Reject • Special Care': 'लपेटा हुआ अस्वीकृत कचरा • विशेष सावधानी',
    'Sanitary & Non-Recyclable Rejects': 'स्वच्छता और पुनर्चक्रण-अयोग्य कचरा', 'Ask EcoBot for Guidance': 'इकोबॉट से मार्गदर्शन लें',
    'View disposal guide': 'निपटान मार्गदर्शिका देखें', 'Wet & organic waste': 'गीला और जैविक कचरा',
    'Dry recyclables': 'सूखा पुनर्चक्रण योग्य कचरा', 'Electronics & e-waste': 'इलेक्ट्रॉनिक्स और ई-कचरा',
    'Sanitary & other rejects': 'स्वच्छता और अन्य अस्वीकृत कचरा', 'Green bin · organic': 'हरा डिब्बा · जैविक',
    'Blue bin · recyclable': 'नीला डिब्बा · पुनर्चक्रण योग्य', 'Separate · specialist handling': 'अलग रखें · विशेषज्ञ संभाल',
    'E-waste · authorized recycler': 'ई-कचरा · अधिकृत पुनर्चक्रक', 'Residual · wrap safely': 'अवशिष्ट · सुरक्षित लपेटें',
    'Kitchen scraps and garden trimmings suitable for composting.': 'रसोई के अवशेष और खाद योग्य बगीचे की कतरनें।',
    'Clean packaging, paper, containers, and other recoverable materials.': 'साफ़ पैकेजिंग, कागज़, डिब्बे और पुनर्प्राप्त की जा सकने वाली अन्य सामग्री।',
    'Batteries, chemicals, lamps, and medicines needing careful handling.': 'बैटरियाँ, रसायन, लैंप और सावधानी से संभालने वाली दवाएँ।',
    'Devices and electrical items with reusable parts and recoverable metals.': 'पुनः उपयोग योग्य पुर्ज़ों और पुनर्प्राप्त धातुओं वाले उपकरण।',
    'Soiled hygiene items and materials not accepted in standard recycling.': 'गंदे स्वच्छता उत्पाद और सामान्य पुनर्चक्रण में स्वीकार न होने वाली सामग्री।',
    'Golden Rules of Everyday Waste Reduction': 'रोज़मर्रा में कचरा कम करने के सुनहरे नियम',
    'Choose products with minimal packaging and decline single-use plastic bags.': 'कम पैकेजिंग वाले उत्पाद चुनें और एक बार उपयोग होने वाले प्लास्टिक बैग मना करें।',
    'Carry reusable cloth totes, durable water bottles, and glass storage jars.': 'पुनः उपयोग योग्य कपड़े के थैले, टिकाऊ पानी की बोतलें और काँच के डिब्बे रखें।',
    'Always rinse milk pouches, juice cartons, and food tubs before placing them in the dry recyclables bin to avoid pest infestation.': 'कीटों से बचने के लिए दूध के पैकेट, जूस कार्टन और खाद्य डिब्बों को सूखे पुनर्चक्रण डिब्बे में रखने से पहले धोएँ।',
    'Kitchen scraps can easily be converted into rich black soil in a small balcony pot or garden pit.': 'रसोई के अवशेषों से बालकनी के गमले या बगीचे में अच्छी खाद बनाई जा सकती है।',
    'Definition': 'परिभाषा', 'Common examples': 'सामान्य उदाहरण', 'Correct disposal': 'सही निपटान',
    'Environmental impact': 'पर्यावरणीय प्रभाव', 'Collection': 'संग्रह',
    'Biodegradable food and garden materials that break down into compost when kept separate from plastics and chemicals.': 'जैव अपघटनीय खाद्य और बगीचे की सामग्री प्लास्टिक और रसायनों से अलग रखने पर खाद बनती है।',
    'Fruit and vegetable peels, leftover food, tea leaves, coffee grounds, eggshells, flowers, and garden trimmings.': 'फल-सब्जियों के छिलके, बचा भोजन, चायपत्ती, कॉफ़ी, अंडे के छिलके, फूल और बगीचे की कतरनें।',
    'Use the green wet-waste bin or a suitable home/community compost system. Keep it separate from dry and hazardous waste.': 'हरे गीले-कचरे के डिब्बे या घरेलू/सामुदायिक खाद प्रणाली का उपयोग करें। सूखे और खतरनाक कचरे से अलग रखें।',
    'Drain excess liquid, remove packaging, and place scraps directly in the bin rather than a plastic bag.': 'अतिरिक्त तरल निकालें, पैकेजिंग हटाएँ और अवशेष प्लास्टिक बैग के बजाय सीधे डिब्बे में डालें।',
    'Separate organics can become useful compost; mixed food waste creates odour and contaminates recyclable materials.': 'अलग जैविक कचरा उपयोगी खाद बन सकता है; मिला हुआ भोजन दुर्गंध और पुनर्चक्रण सामग्री को दूषित करता है।',
    'Monday, Wednesday, and Friday · 7:00–9:00 AM.': 'सोमवार, बुधवार और शुक्रवार · सुबह 7:00–9:00।',
    'Could not submit request. Please try again.': 'अनुरोध भेजा नहीं जा सका। कृपया फिर प्रयास करें।',
    'Please check your selected waste type and collection date.': 'चुने गए कचरे के प्रकार और संग्रह तिथि की जाँच करें।',
    'Please fill in required fields.': 'कृपया आवश्यक फ़ील्ड भरें।', 'Sync pending login.': 'सिंक के लिए लॉग इन आवश्यक है।',
    'Please login to upload your buffered requests.': 'बफर किए गए अनुरोध अपलोड करने के लिए लॉग इन करें।',
    'Server sync could not complete. Will retry automatically.': 'सर्वर सिंक पूरा नहीं हुआ। स्वतः पुनः प्रयास होगा।',
    'Cannot reach cloud server. Request kept safely in offline buffer.': 'क्लाउड सर्वर से संपर्क नहीं हुआ। अनुरोध ऑफ़लाइन बफर में सुरक्षित है।',
    'Syncing...': 'सिंक हो रहा है...', 'Offline Buffer Active': 'ऑफ़लाइन बफर सक्रिय',
    'Internet connection restored. Auto-syncing buffer...': 'इंटरनेट कनेक्शन लौट आया। बफर स्वतः सिंक हो रहा है...',
    'You are offline. Offline Buffer is active.': 'आप ऑफ़लाइन हैं। ऑफ़लाइन बफर सक्रिय है।',
    'Save in Offline Buffer!': 'ऑफ़लाइन बफर में सहेजा गया!', 'Saved in Offline Buffer!': 'ऑफ़लाइन बफर में सहेजा गया!',
    'Auto-Sync Enabled:': 'स्वतः सिंक सक्रिय:', 'Go to User Dashboard': 'उपयोगकर्ता डैशबोर्ड पर जाएँ',
    'Offline Queued Requests': 'ऑफ़लाइन कतार में अनुरोध', 'Sync All Now': 'अभी सभी सिंक करें',
    'These requests were submitted while offline and will automatically upload when internet is detected.': 'ये अनुरोध ऑफ़लाइन भेजे गए थे और इंटरनेट मिलते ही अपने आप अपलोड होंगे।',
    'Date:': 'तिथि:', 'Note:': 'टिप्पणी:', 'None': 'कोई नहीं', 'Strength: Very weak': 'पासवर्ड मज़बूती: बहुत कम',
    'Strength: Weak': 'पासवर्ड मज़बूती: कम', 'Strength: Fair': 'पासवर्ड मज़बूती: ठीक',
    'Strength: Strong': 'पासवर्ड मज़बूती: मज़बूत', 'Strength: Very strong': 'पासवर्ड मज़बूती: बहुत मज़बूत',
    'Password is strong.': 'पासवर्ड मज़बूत है।', 'Passwords do not match.': 'पासवर्ड मेल नहीं खाते।',
    'Passwords match.': 'पासवर्ड मेल खाते हैं।', 'Checking username...': 'उपयोगकर्ता नाम जाँचा जा रहा है...',
    'Username is available.': 'उपयोगकर्ता नाम उपलब्ध है।', 'Username is already taken.': 'यह उपयोगकर्ता नाम पहले से लिया गया है।',
    'Checking address availability...': 'पते की उपलब्धता जाँची जा रही है...', 'Address is within the service area.': 'पता सेवा क्षेत्र में है।',
    'Address is outside the service area.': 'पता सेवा क्षेत्र के बाहर है।', 'Listening...': 'सुन रहा है...',
    'No recognizable waste item detected in this photo.': 'इस फ़ोटो में पहचानी जा सकने वाली कचरे की वस्तु नहीं मिली।',
    'Checking the filename for a known waste item. Photo contents are not analysed.': 'पहचानी गई कचरा वस्तु के लिए फ़ाइल नाम जाँचा जा रहा है। फ़ोटो की सामग्री का विश्लेषण नहीं होता।',
    'No waste material detected in this photo.': 'इस फ़ोटो में कचरा सामग्री नहीं मिली।',
    'Photo Scan Result': 'फ़ोटो स्कैन परिणाम', 'No Waste Detected': 'कोई कचरा नहीं मिला',
    'Input Check Required': 'इनपुट जाँच आवश्यक', 'Refer to Weekly Schedule': 'साप्ताहिक समय-सारणी देखें',
    'Offline Material Check': 'ऑफ़लाइन सामग्री जाँच', 'Based on Material Type': 'सामग्री के प्रकार के आधार पर',
    'Voice search item': 'वस्तु की आवाज़ से खोज', 'Search home address, street, or paste Google Maps link / lat, lng': 'घर का पता/सड़क खोजें या Google Maps लिंक / अक्षांश, देशांतर चिपकाएँ',
    'Search pickup location': 'पिकअप स्थान खोजें', 'Exact house or door number': 'सटीक घर या दरवाज़ा नंबर',
    'Choose or search for a location before saving a home pin.': 'घर का पिन सहेजने से पहले स्थान चुनें या खोजें।',
    '🏠 Home pin saved on this device.': '🏠 ಈ ಸಾಧನದಲ್ಲಿ ಮನೆಯ ಪಿನ್ ಉಳಿಸಲಾಗಿದೆ.',
    '🏠 Saved home pin selected.': '🏠 ಉಳಿಸಿದ ಮನೆಯ ಪಿನ್ ಆಯ್ಕೆಮಾಡಲಾಗಿದೆ.',
    'Location not found. Try a broader area name or paste exact coordinates.': 'स्थान नहीं मिला। बड़ा क्षेत्र नाम आज़माएँ या सटीक निर्देशांक चिपकाएँ।',
    'Could not search right now. Use GPS, coordinates, or tap directly on the offline map.': 'अभी खोज नहीं हो सकी। GPS, निर्देशांक या ऑफ़लाइन मानचित्र पर टैप करें।',
    'Collection service is not started for this location yet. Coverage is expanding soon. Please use a Mosalehosahalli / MH Halli location during this trial period.': 'इस स्थान पर संग्रह सेवा अभी शुरू नहीं हुई है। क्षेत्र जल्द बढ़ेगा। परीक्षण के दौरान मोसलेहोसहल्ली / MH Halli का स्थान उपयोग करें।',
    'Admin Browser Access Disabled': 'ब्राउज़र में प्रशासक पहुँच बंद है',
    'To keep community records completely safe from unauthorized external access, the Administrator Portal does not open in web browsers.': 'सामुदायिक रिकॉर्ड को अनधिकृत पहुँच से सुरक्षित रखने के लिए प्रशासक पोर्टल वेब ब्राउज़र में नहीं खुलता।',
    '💻 Authorized Access Method:': '💻 अधिकृत पहुँच का तरीका:', 'Return to Resident Home Page': 'निवासी मुखपृष्ठ पर लौटें',
    'Waste Category Segregation Ratio': 'कचरा श्रेणी पृथक्करण अनुपात', 'Waste Category': 'कचरा श्रेणी',
    'Total:': 'कुल:', 'Resident:': 'निवासी:', 'Contact': 'संपर्क', 'Origin IP Address': 'मूल IP पता',
    'Timestamp': 'समय', 'Security Event': 'सुरक्षा घटना', 'User Account': 'उपयोगकर्ता खाता', 'Details': 'विवरण',
    'Single Admin Authority': 'एकमात्र प्रशासक', 'Administrator Portal': 'प्रशासक पोर्टल',
    'Admin Username': 'प्रशासक उपयोगकर्ता नाम', 'Admin Password': 'प्रशासक पासवर्ड',
    'Authenticate Administrator': 'प्रशासक प्रमाणित करें', 'Security Notice:': 'सुरक्षा सूचना:',
    'Current password': 'वर्तमान पासवर्ड', 'New password': 'नया पासवर्ड', 'Confirm new password': 'नए पासवर्ड की पुष्टि करें',
    'Confirm Postponement': 'स्थगन की पुष्टि करें', 'Save New Password': 'नया पासवर्ड सहेजें', 'Reason for postponement': 'स्थगन का कारण',
    'Optional note for the resident': 'निवासी के लिए वैकल्पिक टिप्पणी', 'Request & location safely buffered in offline queue!': 'अनुरोध और स्थान ऑफ़लाइन कतार में सुरक्षित सहेजे गए!',
    'Pickup Status & SMS Alerts': 'पिकअप स्थिति और SMS सूचनाएँ', 'View Dashboard': 'डैशबोर्ड देखें', 'Acknowledge & Close': 'समझा और बंद करें',
    'Schedule Update': 'समय-सारणी अपडेट', 'Confirmed': 'पुष्ट', 'Postponed': 'स्थगित',
    'Read Awareness Guide': 'जागरूकता मार्गदर्शिका पढ़ें', 'Resident Login': 'निवासी लॉग इन'
  },
  kn: {
    'Interactive Waste Segregation Guide': 'ಸಂವಾದಾತ್ಮಕ ತ್ಯಾಜ್ಯ ವಿಂಗಡಣೆ ಮಾರ್ಗದರ್ಶಿ',
    'Select a waste stream to inspect bin rules, accepted materials, and municipal pickup windows.': 'ಡಬ್ಬಿಯ ನಿಯಮಗಳು, ಸ್ವೀಕೃತ ವಸ್ತುಗಳು ಮತ್ತು ಪುರಸಭೆ ಪಿಕಪ್ ಸಮಯ ನೋಡಲು ತ್ಯಾಜ್ಯದ ವಿಧ ಆಯ್ಕೆಮಾಡಿ.',
    'Full Waste Item Classifier →': 'ಪೂರ್ಣ ತ್ಯಾಜ್ಯ ವಸ್ತು ವರ್ಗೀಕರಣ →', 'How Collection Requests Work': 'ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳು ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ',
    'End-to-end verified doorstep pickup designed for reliability and zero landfill contamination.': 'ವಿಶ್ವಾಸಾರ್ಹತೆ ಮತ್ತು ಲ್ಯಾಂಡ್‌ಫಿಲ್ ಮಾಲಿನ್ಯ ತಡೆಯಲು ಪರಿಶೀಲಿತ ಮನೆಬಾಗಿಲಿನ ಸಂಗ್ರಹ ವ್ಯವಸ್ಥೆ.',
    'View Full Schedules →': 'ಪೂರ್ಣ ವೇಳಾಪಟ್ಟಿ ನೋಡಿ →', 'Register Resident Account': 'ನಿವಾಸಿ ಖಾತೆ ನೋಂದಾಯಿಸಿ',
    'Pin Home & House Number': 'ಮನೆ ಮತ್ತು ಮನೆ ಸಂಖ್ಯೆಯನ್ನು ಪಿನ್ ಮಾಡಿ', 'Track Status & Eco-Impact': 'ಸ್ಥಿತಿ ಮತ್ತು ಪರಿಸರದ ಪರಿಣಾಮ ನೋಡಿ',
    'Cleaner Neighborhoods Start at Source': 'ಸ್ವಚ್ಛ ನೆರೆಹೊರೆ ಮೂಲದಲ್ಲೇ ಆರಂಭವಾಗುತ್ತದೆ', 'Read Awareness Guide': 'ಜಾಗೃತಿ ಮಾರ್ಗದರ್ಶಿ ಓದಿ',
    'Resident Login': 'ನಿವಾಸಿ ಲಾಗಿನ್', 'Interactive Waste Category Showcase': 'ಸಂವಾದಾತ್ಮಕ ತ್ಯಾಜ್ಯ ವರ್ಗ ಪ್ರದರ್ಶನ',
    'Green Bin • Biodegradable': 'ಹಸಿರು ಡಬ್ಬಿ • ಜೈವಿಕವಾಗಿ ವಿಘಟನೀಯ', 'Wet & Organic Kitchen Waste': 'ಹಸಿ ಮತ್ತು ಸಾವಯವ ಅಡುಗೆಮನೆ ತ್ಯಾಜ್ಯ',
    'Collection Schedule': 'ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿ', 'Book Wet Waste Pickup': 'ಹಸಿ ತ್ಯಾಜ್ಯ ಪಿಕಪ್ ಕಾಯ್ದಿರಿಸಿ',
    'Blue Bin • Recyclable': 'ನೀಲಿ ಡಬ್ಬಿ • ಮರುಬಳಕೆ', 'Clean Dry Recyclables': 'ಸ್ವಚ್ಛ ಒಣ ಮರುಬಳಕೆ ತ್ಯಾಜ್ಯ',
    'Book Dry Waste Pickup': 'ಒಣ ತ್ಯಾಜ್ಯ ಪಿಕಪ್ ಕಾಯ್ದಿರಿಸಿ', 'Separate • Authorized Handling': 'ಪ್ರತ್ಯೇಕ • ಅಧಿಕೃತ ನಿರ್ವಹಣೆ',
    'Household Hazardous Waste': 'ಮನೆಯ ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ', 'Book Hazardous Pickup': 'ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ ಪಿಕಪ್ ಕಾಯ್ದಿರಿಸಿ',
    'E-Waste • Thursday Collection': 'ಇ-ತ್ಯಾಜ್ಯ • ಗುರುವಾರ ಸಂಗ್ರಹ', 'Electronics & Electrical Devices': 'ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್ ಮತ್ತು ವಿದ್ಯುತ್ ಸಾಧನಗಳು',
    'Book E-Waste Pickup': 'ಇ-ತ್ಯಾಜ್ಯ ಪಿಕಪ್ ಕಾಯ್ದಿರಿಸಿ', 'Wrapped Reject • Special Care': 'ಸುತ್ತಿದ ತಿರಸ್ಕೃತ ತ್ಯಾಜ್ಯ • ವಿಶೇಷ ಕಾಳಜಿ',
    'Sanitary & Non-Recyclable Rejects': 'ನೈರ್ಮಲ್ಯ ಮತ್ತು ಮರುಬಳಕೆಯಾಗದ ತಿರಸ್ಕೃತ ತ್ಯಾಜ್ಯ', 'Ask EcoBot for Guidance': 'ಇಕೋಬಾಟ್ ಮಾರ್ಗದರ್ಶನ ಕೇಳಿ',
    'View disposal guide': 'ವಿಲೇವಾರಿ ಮಾರ್ಗದರ್ಶಿ ನೋಡಿ', 'Wet & organic waste': 'ಹಸಿ ಮತ್ತು ಸಾವಯವ ತ್ಯಾಜ್ಯ',
    'Dry recyclables': 'ಒಣ ಮರುಬಳಕೆ ತ್ಯಾಜ್ಯ', 'Electronics & e-waste': 'ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್ ಮತ್ತು ಇ-ತ್ಯಾಜ್ಯ',
    'Sanitary & other rejects': 'ನೈರ್ಮಲ್ಯ ಮತ್ತು ಇತರ ತಿರಸ್ಕೃತ ತ್ಯಾಜ್ಯ', 'Green bin · organic': 'ಹಸಿರು ಡಬ್ಬಿ · ಸಾವಯವ',
    'Blue bin · recyclable': 'ನೀಲಿ ಡಬ್ಬಿ · ಮರುಬಳಕೆ', 'Separate · specialist handling': 'ಪ್ರತ್ಯೇಕ · ತಜ್ಞರ ನಿರ್ವಹಣೆ',
    'E-waste · authorized recycler': 'ಇ-ತ್ಯಾಜ್ಯ · ಅಧಿಕೃತ ಮರುಬಳಕೆದಾರ', 'Residual · wrap safely': 'ಉಳಿಕೆ · ಸುರಕ್ಷಿತವಾಗಿ ಸುತ್ತಿ',
    'Kitchen scraps and garden trimmings suitable for composting.': 'ಗೊಬ್ಬರಕ್ಕೆ ಸೂಕ್ತವಾದ ಅಡುಗೆಮನೆ ಉಳಿಕೆ ಮತ್ತು ತೋಟದ ಕತ್ತರಿಕೆ.',
    'Clean packaging, paper, containers, and other recoverable materials.': 'ಸ್ವಚ್ಛ ಪ್ಯಾಕಿಂಗ್, ಕಾಗದ, ಪಾತ್ರೆಗಳು ಮತ್ತು ಮರುಪಡೆಯಬಹುದಾದ ಇತರ ವಸ್ತುಗಳು.',
    'Batteries, chemicals, lamps, and medicines needing careful handling.': 'ಎಚ್ಚರಿಕೆಯಿಂದ ನಿರ್ವಹಿಸಬೇಕಾದ ಬ್ಯಾಟರಿ, ರಾಸಾಯನಿಕ, ದೀಪ ಮತ್ತು ಔಷಧಿಗಳು.',
    'Devices and electrical items with reusable parts and recoverable metals.': 'ಮರುಬಳಕೆ ಭಾಗಗಳು ಮತ್ತು ಮರುಪಡೆಯಬಹುದಾದ ಲೋಹಗಳಿರುವ ಸಾಧನಗಳು.',
    'Soiled hygiene items and materials not accepted in standard recycling.': 'ಮಲಿನ ನೈರ್ಮಲ್ಯ ವಸ್ತುಗಳು ಮತ್ತು ಸಾಮಾನ್ಯ ಮರುಬಳಕೆಯಲ್ಲಿ ಸ್ವೀಕಾರವಾಗದ ವಸ್ತುಗಳು.',
    'Golden Rules of Everyday Waste Reduction': 'ದೈನಂದಿನ ತ್ಯಾಜ್ಯ ಕಡಿತದ ಸುವರ್ಣ ನಿಯಮಗಳು',
    'Choose products with minimal packaging and decline single-use plastic bags.': 'ಕಡಿಮೆ ಪ್ಯಾಕಿಂಗ್ ಇರುವ ಉತ್ಪನ್ನ ಆರಿಸಿ; ಒಂದೇ ಬಾರಿ ಬಳಕೆಯ ಪ್ಲಾಸ್ಟಿಕ್ ಚೀಲ ಬೇಡವೆನ್ನಿ.',
    'Carry reusable cloth totes, durable water bottles, and glass storage jars.': 'ಮರುಬಳಕೆ ಬಟ್ಟೆ ಚೀಲ, ಬಾಳಿಕೆ ಬರುವ ನೀರಿನ ಬಾಟಲಿ ಮತ್ತು ಗಾಜಿನ ಡಬ್ಬಿ ಬಳಸಿ.',
    'Always rinse milk pouches, juice cartons, and food tubs before placing them in the dry recyclables bin to avoid pest infestation.': 'ಕೀಟಗಳನ್ನು ತಡೆಯಲು ಹಾಲಿನ ಪ್ಯಾಕೆಟ್, ಜ್ಯೂಸ್ ಕಾರ್ಟನ್ ಮತ್ತು ಆಹಾರ ಡಬ್ಬಿಗಳನ್ನು ಒಣ ಮರುಬಳಕೆ ಡಬ್ಬಿಗೆ ಹಾಕುವ ಮೊದಲು ತೊಳೆಯಿರಿ.',
    'Kitchen scraps can easily be converted into rich black soil in a small balcony pot or garden pit.': 'ಅಡುಗೆಮನೆ ಉಳಿಕೆಯಿಂದ ಬಾಲ್ಕನಿ ಕುಂಡ ಅಥವಾ ತೋಟದ ಗುಂಡಿಯಲ್ಲಿ ಉತ್ತಮ ಗೊಬ್ಬರ ಮಾಡಬಹುದು.',
    'Definition': 'ವ್ಯಾಖ್ಯಾನ', 'Common examples': 'ಸಾಮಾನ್ಯ ಉದಾಹರಣೆಗಳು', 'Correct disposal': 'ಸರಿಯಾದ ವಿಲೇವಾರಿ',
    'Environmental impact': 'ಪರಿಸರದ ಪರಿಣಾಮ', 'Collection': 'ಸಂಗ್ರಹ',
    'Biodegradable food and garden materials that break down into compost when kept separate from plastics and chemicals.': 'ಪ್ಲಾಸ್ಟಿಕ್ ಮತ್ತು ರಾಸಾಯನಿಕಗಳಿಂದ ಬೇರ್ಪಡಿಸಿದಾಗ ಗೊಬ್ಬರವಾಗುವ ಜೈವಿಕ ಆಹಾರ ಮತ್ತು ತೋಟದ ವಸ್ತುಗಳು.',
    'Fruit and vegetable peels, leftover food, tea leaves, coffee grounds, eggshells, flowers, and garden trimmings.': 'ಹಣ್ಣು-ತರಕಾರಿ ಸಿಪ್ಪೆ, ಉಳಿದ ಆಹಾರ, ಚಹಾ ಎಲೆ, ಕಾಫಿ ಪುಡಿ, ಮೊಟ್ಟೆ ಚಿಪ್ಪು, ಹೂವು ಮತ್ತು ತೋಟದ ಕತ್ತರಿಕೆ.',
    'Use the green wet-waste bin or a suitable home/community compost system. Keep it separate from dry and hazardous waste.': 'ಹಸಿ ತ್ಯಾಜ್ಯದ ಹಸಿರು ಡಬ್ಬಿ ಅಥವಾ ಮನೆ/ಸಮುದಾಯ ಗೊಬ್ಬರ ವ್ಯವಸ್ಥೆ ಬಳಸಿ. ಒಣ ಮತ್ತು ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯದಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿಡಿ.',
    'Drain excess liquid, remove packaging, and place scraps directly in the bin rather than a plastic bag.': 'ಹೆಚ್ಚುವರಿ ದ್ರವ ಬಸಿದು, ಪ್ಯಾಕಿಂಗ್ ತೆಗೆದು, ಪ್ಲಾಸ್ಟಿಕ್ ಚೀಲದ ಬದಲು ನೇರವಾಗಿ ಡಬ್ಬಿಗೆ ಹಾಕಿ.',
    'Separate organics can become useful compost; mixed food waste creates odour and contaminates recyclable materials.': 'ಪ್ರತ್ಯೇಕ ಸಾವಯವ ತ್ಯಾಜ್ಯ ಉಪಯುಕ್ತ ಗೊಬ್ಬರವಾಗುತ್ತದೆ; ಮಿಶ್ರ ಆಹಾರ ತ್ಯಾಜ್ಯ ದುರ್ವಾಸನೆ ಮತ್ತು ಮರುಬಳಕೆ ಮಾಲಿನ್ಯ ಉಂಟುಮಾಡುತ್ತದೆ.',
    'Monday, Wednesday, and Friday · 7:00–9:00 AM.': 'ಸೋಮವಾರ, ಬುಧವಾರ ಮತ್ತು ಶುಕ್ರವಾರ · ಬೆಳಿಗ್ಗೆ 7:00–9:00.',
    'Could not submit request. Please try again.': 'ಕೋರಿಕೆ ಸಲ್ಲಿಸಲಾಗಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.',
    'Please check your selected waste type and collection date.': 'ಆಯ್ಕೆ ಮಾಡಿದ ತ್ಯಾಜ್ಯದ ವಿಧ ಮತ್ತು ಸಂಗ್ರಹ ದಿನಾಂಕ ಪರಿಶೀಲಿಸಿ.',
    'Please fill in required fields.': 'ಅಗತ್ಯ ಕ್ಷೇತ್ರಗಳನ್ನು ಭರ್ತಿ ಮಾಡಿ.', 'Sync pending login.': 'ಸಿಂಕ್ ಮಾಡಲು ಲಾಗಿನ್ ಅಗತ್ಯ.',
    'Please login to upload your buffered requests.': 'ಬಫರ್ ಕೋರಿಕೆ ಅಪ್‌ಲೋಡ್ ಮಾಡಲು ಲಾಗಿನ್ ಮಾಡಿ.',
    'Server sync could not complete. Will retry automatically.': 'ಸರ್ವರ್ ಸಿಂಕ್ ಪೂರ್ಣವಾಗಲಿಲ್ಲ. ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಲಾಗುತ್ತದೆ.',
    'Cannot reach cloud server. Request kept safely in offline buffer.': 'ಕ್ಲೌಡ್ ಸರ್ವರ್ ಸಂಪರ್ಕವಾಗಲಿಲ್ಲ. ಕೋರಿಕೆ ಆಫ್‌ಲೈನ್ ಬಫರ್‌ನಲ್ಲಿ ಸುರಕ್ಷಿತವಾಗಿದೆ.',
    'Syncing...': 'ಸಿಂಕ್ ಆಗುತ್ತಿದೆ...', 'Offline Buffer Active': 'ಆಫ್‌ಲೈನ್ ಬಫರ್ ಸಕ್ರಿಯ',
    'Internet connection restored. Auto-syncing buffer...': 'ಇಂಟರ್ನೆಟ್ ಸಂಪರ್ಕ ಮರಳಿದೆ. ಬಫರ್ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸಿಂಕ್ ಆಗುತ್ತಿದೆ...',
    'You are offline. Offline Buffer is active.': 'ನೀವು ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿದ್ದೀರಿ. ಆಫ್‌ಲೈನ್ ಬಫರ್ ಸಕ್ರಿಯವಾಗಿದೆ.',
    'Saved in Offline Buffer!': 'ಆಫ್‌ಲೈನ್ ಬಫರ್‌ನಲ್ಲಿ ಉಳಿಸಲಾಗಿದೆ!', 'Go to User Dashboard': 'ಬಳಕೆದಾರ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗೆ ಹೋಗಿ',
    'Offline Queued Requests': 'ಆಫ್‌ಲೈನ್ ಸರದಿಯ ಕೋರಿಕೆಗಳು', 'Sync All Now': 'ಎಲ್ಲವನ್ನೂ ಈಗ ಸಿಂಕ್ ಮಾಡಿ',
    'These requests were submitted while offline and will automatically upload when internet is detected.': 'ಈ ಕೋರಿಕೆಗಳನ್ನು ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಸಲ್ಲಿಸಲಾಗಿದೆ; ಇಂಟರ್ನೆಟ್ ಕಂಡಾಗ ಸ್ವಯಂ ಅಪ್‌ಲೋಡ್ ಆಗುತ್ತವೆ.',
    'Date:': 'ದಿನಾಂಕ:', 'Note:': 'ಟಿಪ್ಪಣಿ:', 'None': 'ಯಾವುದೂ ಇಲ್ಲ', 'Passwords do not match.': 'ಪಾಸ್‌ವರ್ಡ್‌ಗಳು ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ.',
    'Passwords match.': 'ಪಾಸ್‌ವರ್ಡ್‌ಗಳು ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ.', 'Checking username...': 'ಬಳಕೆದಾರ ಹೆಸರನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ...',
    'Username is available.': 'ಬಳಕೆದಾರ ಹೆಸರು ಲಭ್ಯವಿದೆ.', 'Username is already taken.': 'ಈ ಬಳಕೆದಾರ ಹೆಸರನ್ನು ಈಗಾಗಲೇ ಬಳಸಲಾಗಿದೆ.',
    'Checking address availability...': 'ವಿಳಾಸ ಲಭ್ಯತೆಯನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ...', 'Address is within the service area.': 'ವಿಳಾಸ ಸೇವಾ ವ್ಯಾಪ್ತಿಯಲ್ಲಿದೆ.',
    'Address is outside the service area.': 'ವಿಳಾಸ ಸೇವಾ ವ್ಯಾಪ್ತಿಯ ಹೊರಗಿದೆ.', 'Listening...': 'ಕೇಳುತ್ತಿದೆ...',
    'No recognizable waste item detected in this photo.': 'ಈ ಫೋಟೋದಲ್ಲಿ ಗುರುತಿಸಬಹುದಾದ ತ್ಯಾಜ್ಯ ವಸ್ತು ಕಂಡುಬಂದಿಲ್ಲ.',
    'Checking the filename for a known waste item. Photo contents are not analysed.': 'ಗುರುತಿಸಲಾದ ತ್ಯಾಜ್ಯ ವಸ್ತುವಿಗಾಗಿ ಕಡತದ ಹೆಸರನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ. ಚಿತ್ರದ ವಿಷಯವನ್ನು ವಿಶ್ಲೇಷಿಸಲಾಗುವುದಿಲ್ಲ.',
    'No waste material detected in this photo.': 'ಈ ಫೋಟೋದಲ್ಲಿ ತ್ಯಾಜ್ಯ ಕಂಡುಬಂದಿಲ್ಲ.',
    'Photo Scan Result': 'ಫೋಟೋ ಸ್ಕ್ಯಾನ್ ಫಲಿತಾಂಶ', 'No Waste Detected': 'ತ್ಯಾಜ್ಯ ಪತ್ತೆಯಾಗಿಲ್ಲ',
    'Input Check Required': 'ಇನ್‌ಪುಟ್ ಪರಿಶೀಲನೆ ಅಗತ್ಯ', 'Refer to Weekly Schedule': 'ವಾರದ ವೇಳಾಪಟ್ಟಿ ನೋಡಿ',
    'Offline Material Check': 'ಆಫ್‌ಲೈನ್ ವಸ್ತು ಪರಿಶೀಲನೆ', 'Based on Material Type': 'ವಸ್ತುವಿನ ವಿಧದ ಆಧಾರದಲ್ಲಿ',
    'Search home address, street, or paste Google Maps link / lat, lng': 'ಮನೆ ವಿಳಾಸ/ರಸ್ತೆ ಹುಡುಕಿ ಅಥವಾ Google Maps ಲಿಂಕ್ / ಅಕ್ಷಾಂಶ, ರೇಖಾಂಶ ಅಂಟಿಸಿ',
    'Search pickup location': 'ಪಿಕಪ್ ಸ್ಥಳ ಹುಡುಕಿ', 'Exact house or door number': 'ನಿಖರ ಮನೆ ಅಥವಾ ಬಾಗಿಲು ಸಂಖ್ಯೆ',
    'Choose or search for a location before saving a home pin.': 'ಮನೆಯ ಪಿನ್ ಉಳಿಸುವ ಮೊದಲು ಸ್ಥಳ ಆಯ್ಕೆಮಾಡಿ ಅಥವಾ ಹುಡುಕಿ.',
    'Location not found. Try a broader area name or paste exact coordinates.': 'ಸ್ಥಳ ಸಿಗಲಿಲ್ಲ. ದೊಡ್ಡ ಪ್ರದೇಶದ ಹೆಸರು ಬಳಸಿ ಅಥವಾ ನಿಖರ ನಿರ್ದೇಶಾಂಕ ಅಂಟಿಸಿ.',
    'Could not search right now. Use GPS, coordinates, or tap directly on the offline map.': 'ಈಗ ಹುಡುಕಲಾಗಲಿಲ್ಲ. GPS, ನಿರ್ದೇಶಾಂಕ ಬಳಸಿ ಅಥವಾ ಆಫ್‌ಲೈನ್ ನಕ್ಷೆಯನ್ನು ಸ್ಪರ್ಶಿಸಿ.',
    'Collection service is not started for this location yet. Coverage is expanding soon. Please use a Mosalehosahalli / MH Halli location during this trial period.': 'ಈ ಸ್ಥಳದಲ್ಲಿ ಸಂಗ್ರಹ ಸೇವೆ ಇನ್ನೂ ಆರಂಭವಾಗಿಲ್ಲ. ವ್ಯಾಪ್ತಿ ಶೀಘ್ರ ವಿಸ್ತರಿಸುತ್ತದೆ. ಪ್ರಯೋಗದ ಸಮಯದಲ್ಲಿ ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ / MH Halli ಸ್ಥಳ ಬಳಸಿ.',
    'Admin Browser Access Disabled': 'ಬ್ರೌಸರ್‌ನಲ್ಲಿ ನಿರ್ವಾಹಕ ಪ್ರವೇಶ ನಿಷ್ಕ್ರಿಯವಾಗಿದೆ',
    'To keep community records completely safe from unauthorized external access, the Administrator Portal does not open in web browsers.': 'ಸಮುದಾಯ ದಾಖಲೆಗಳನ್ನು ಅನಧಿಕೃತ ಪ್ರವೇಶದಿಂದ ಸುರಕ್ಷಿತವಾಗಿಡಲು ನಿರ್ವಾಹಕ ಪೋರ್ಟಲ್ ವೆಬ್ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ತೆರೆಯುವುದಿಲ್ಲ.',
    '💻 Authorized Access Method:': '💻 ಅಧಿಕೃತ ಪ್ರವೇಶ ವಿಧಾನ:', 'Return to Resident Home Page': 'ನಿವಾಸಿ ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ',
    'Waste Category Segregation Ratio': 'ತ್ಯಾಜ್ಯ ವರ್ಗ ವಿಂಗಡಣೆ ಪ್ರಮಾಣ', 'Total:': 'ಒಟ್ಟು:', 'Timestamp': 'ಸಮಯ',
    'Security Event': 'ಭದ್ರತಾ ಘಟನೆ', 'User Account': 'ಬಳಕೆದಾರ ಖಾತೆ', 'Details': 'ವಿವರಗಳು',
    'Single Admin Authority': 'ಏಕೈಕ ನಿರ್ವಾಹಕ ಅಧಿಕಾರ', 'Administrator Portal': 'ನಿರ್ವಾಹಕ ಪೋರ್ಟಲ್',
    'Admin Username': 'ನಿರ್ವಾಹಕ ಬಳಕೆದಾರ ಹೆಸರು', 'Admin Password': 'ನಿರ್ವಾಹಕ ಪಾಸ್‌ವರ್ಡ್',
    'Authenticate Administrator': 'ನಿರ್ವಾಹಕರನ್ನು ದೃಢೀಕರಿಸಿ', 'Security Notice:': 'ಭದ್ರತಾ ಸೂಚನೆ:',
    'Current password': 'ಪ್ರಸ್ತುತ ಪಾಸ್‌ವರ್ಡ್', 'New password': 'ಹೊಸ ಪಾಸ್‌ವರ್ಡ್', 'Confirm new password': 'ಹೊಸ ಪಾಸ್‌ವರ್ಡ್ ದೃಢೀಕರಿಸಿ',
    'Confirm Postponement': 'ಮುಂದೂಡುವುದನ್ನು ದೃಢೀಕರಿಸಿ', 'Save New Password': 'ಹೊಸ ಪಾಸ್‌ವರ್ಡ್ ಉಳಿಸಿ', 'Reason for postponement': 'ಮುಂದೂಡುವ ಕಾರಣ',
    'Optional note for the resident': 'ನಿವಾಸಿಗೆ ಐಚ್ಛಿಕ ಟಿಪ್ಪಣಿ', 'Request & location safely buffered in offline queue!': 'ಕೋರಿಕೆ ಮತ್ತು ಸ್ಥಳವನ್ನು ಆಫ್‌ಲೈನ್ ಸರದಿಯಲ್ಲಿ ಸುರಕ್ಷಿತವಾಗಿ ಉಳಿಸಲಾಗಿದೆ!',
    'Pickup Status & SMS Alerts': 'ಪಿಕಪ್ ಸ್ಥಿತಿ ಮತ್ತು SMS ಸೂಚನೆಗಳು', 'View Dashboard': 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ನೋಡಿ', 'Acknowledge & Close': 'ಅರ್ಥವಾಯಿತು, ಮುಚ್ಚಿ',
    'Schedule Update': 'ವೇಳಾಪಟ್ಟಿ ನವೀಕರಣ', 'Confirmed': 'ದೃಢೀಕರಿಸಲಾಗಿದೆ', 'Postponed': 'ಮುಂದೂಡಲಾಗಿದೆ'
  },
  kn: {
    'Home': 'ಮುಖಪುಟ', 'Awareness': 'ಜಾಗೃತಿ', 'Classification': 'ವಿಂಗಡಣೆ', 'Schedules': 'ವೇಳಾಪಟ್ಟಿ',
    'Request Collection': 'ಸಂಗ್ರಹ ಕೋರಿಕೆ', 'Login': 'ಲಾಗಿನ್', 'Register': 'ನೋಂದಣಿ', 'My Dashboard': 'ನನ್ನ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್', 'Logout': 'ಲಾಗ್‌ಔಟ್',
    "Today's Pickup": 'ಇಂದಿನ ಸಂಗ್ರಹ', 'Book Wet Waste Pickup': 'ಹಸಿ ತ್ಯಾಜ್ಯ ಪಿಕಪ್ ಕಾಯ್ದಿರಿಸಿ',
    'Book Dry Waste Pickup': 'ಒಣ ತ್ಯಾಜ್ಯ ಪಿಕಪ್ ಕಾಯ್ದಿರಿಸಿ', 'Book Hazardous Pickup': 'ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ ಪಿಕಪ್ ಕಾಯ್ದಿರಿಸಿ',
    'RESIDENT COLLECTION GUIDE': 'ನಿವಾಸಿ ಸಂಗ್ರಹ ಮಾರ್ಗದರ್ಶಿ', 'Collection window': 'ಸಂಗ್ರಹ ಸಮಯ', 'Preparation': 'ಸಿದ್ಧತೆ',
    'Wet & organic waste': 'ಹಸಿ ಮತ್ತು ಸಾವಯವ ತ್ಯಾಜ್ಯ', 'Dry recyclable waste': 'ಒಣ ಮರುಬಳಕೆ ತ್ಯಾಜ್ಯ',
    'Household hazardous waste': 'ಮನೆಯ ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ', 'Electronics & e-waste': 'ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್ ಮತ್ತು ಇ-ತ್ಯಾಜ್ಯ',
    'Sanitary & other rejects': 'ನೈರ್ಮಲ್ಯ ಮತ್ತು ಇತರ ತಿರಸ್ಕೃತ ತ್ಯಾಜ್ಯ', 'BEFORE COLLECTION': 'ಸಂಗ್ರಹಕ್ಕೂ ಮೊದಲು',
    'A few simple preparation steps': 'ಕೆಲವು ಸರಳ ಸಿದ್ಧತಾ ಹಂತಗಳು', 'Language': 'ಭಾಷೆ', 'Choose language': 'ಭಾಷೆ ಆಯ್ಕೆಮಾಡಿ',
    'Registered Users': 'ನೋಂದಾಯಿತ ಬಳಕೆದಾರರು', 'Total Requests': 'ಒಟ್ಟು ಕೋರಿಕೆಗಳು', 'Pending Approvals': 'ಬಾಕಿ ಅನುಮೋದನೆಗಳು',
    'Scheduled / Approved': 'ನಿಗದಿತ / ಅನುಮೋದಿತ', 'Completed Pickups': 'ಪೂರ್ಣಗೊಂಡ ಸಂಗ್ರಹಗಳು',
    'Community Waste Collection Requests': 'ಸಮುದಾಯ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳು', 'All Statuses': 'ಎಲ್ಲಾ ಸ್ಥಿತಿಗಳು',
    'All Waste Streams': 'ಎಲ್ಲಾ ತ್ಯಾಜ್ಯ ವಿಧಗಳು', 'Resident': 'ನಿವಾಸಿ', 'Contact': 'ಸಂಪರ್ಕ', 'Waste Stream': 'ತ್ಯಾಜ್ಯ ವಿಧ',
    'Address': 'ವಿಳಾಸ', 'Location': 'ಸ್ಥಳ', 'Pickup Date': 'ಪಿಕಪ್ ದಿನಾಂಕ', 'Notes': 'ಟಿಪ್ಪಣಿಗಳು', 'Sync Source': 'ಸಿಂಕ್ ಮೂಲ',
    'Status & Actions': 'ಸ್ಥಿತಿ ಮತ್ತು ಕ್ರಮಗಳು', 'Approve Request': 'ಕೋರಿಕೆ ಅನುಮೋದಿಸಿ', 'Postpone': 'ಮುಂದೂಡಿ',
    'Pending': 'ಬಾಕಿ', 'Approved': 'ಅನುಮೋದಿತ', 'Completed': 'ಪೂರ್ಣಗೊಂಡಿದೆ', 'Postponed': 'ಮುಂದೂಡಲಾಗಿದೆ',
    'No collection requests submitted yet.': 'ಇನ್ನೂ ಯಾವುದೇ ಸಂಗ್ರಹ ಕೋರಿಕೆ ಸಲ್ಲಿಸಿಲ್ಲ.', 'Cancel': 'ರದ್ದುಮಾಡಿ',
    'Search resident, phone, or address...': 'ನಿವಾಸಿ, ಫೋನ್ ಅಥವಾ ವಿಳಾಸ ಹುಡುಕಿ...', 'Offline Buffer': 'ಆಫ್‌ಲೈನ್ ಬಫರ್',
    'Direct Cloud': 'ನೇರ ಕ್ಲೌಡ್', 'Registered Address': 'ನೋಂದಾಯಿತ ವಿಳಾಸ', 'Resident Details (Verified Account)': 'ನಿವಾಸಿ ವಿವರಗಳು (ಪರಿಶೀಲಿತ ಖಾತೆ)',
    'Pickup Location': 'ಪಿಕಪ್ ಸ್ಥಳ', 'Preferred Collection Date': 'ಆದ್ಯತೆಯ ಸಂಗ್ರಹ ದಿನಾಂಕ',
    'Special Instructions / Notes': 'ವಿಶೇಷ ಸೂಚನೆಗಳು / ಟಿಪ್ಪಣಿಗಳು', 'Confirm Password': 'ಪಾಸ್‌ವರ್ಡ್ ದೃಢೀಕರಿಸಿ',
    'Update Contact Details': 'ಸಂಪರ್ಕ ವಿವರಗಳನ್ನು ನವೀಕರಿಸಿ', 'Save Changes': 'ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಿ', 'More Options': 'ಹೆಚ್ಚಿನ ಆಯ್ಕೆಗಳು',
    'Platform Notifications': 'ವೇದಿಕೆ ಸೂಚನೆಗಳು', 'My Collection Requests': 'ನನ್ನ ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳು', 'Mark All Read': 'ಎಲ್ಲವನ್ನೂ ಓದಿದಂತೆ ಗುರುತಿಸಿ',
    'Welcome,': 'ಸ್ವಾಗತ,', 'Already registered?': 'ಈಗಾಗಲೇ ನೋಂದಾಯಿಸಿದ್ದೀರಾ?', "Don't have an account?": 'ಖಾತೆ ಇಲ್ಲವೇ?',
    '← Back to Home': '← ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ', 'Please select a waste type first.': 'ಮೊದಲು ತ್ಯಾಜ್ಯದ ವಿಧ ಆಯ್ಕೆಮಾಡಿ.',
    'Quick Picks:': 'ತ್ವರಿತ ಆಯ್ಕೆಗಳು:', 'Please enter an item name.': 'ತ್ಯಾಜ್ಯ ವಸ್ತುವಿನ ಹೆಸರನ್ನು ನಮೂದಿಸಿ.',
    'Identify & Classify': 'ಗುರುತಿಸಿ ಮತ್ತು ವರ್ಗೀಕರಿಸಿ', 'Disposal Instructions:': 'ವಿಲೇವಾರಿ ಸೂಚನೆಗಳು:', 'Standard Pickup Day:': 'ಸಾಮಾನ್ಯ ಪಿಕಪ್ ದಿನ:',
    'Search Items': 'ವಸ್ತುಗಳನ್ನು ಹುಡುಕಿ', 'Open menu': 'ಮೆನು ತೆರೆಯಿರಿ', 'Close menu': 'ಮೆನು ಮುಚ್ಚಿ', 'Online': 'ಆನ್‌ಲೈನ್', 'Offline': 'ಆಫ್‌ಲೈನ್'
  }
};

Object.assign(UI_PHRASES.hi, {
  'Source-segregate household waste with confidence, verify exact pickup windows, and schedule GPS-accurate doorstep collection—even when offline.': 'घर के कचरे को सही ढंग से अलग करें, संग्रह का समय देखें और ऑफ़लाइन रहते हुए भी GPS-सटीक पिकअप अनुरोध भेजें।',
  'Create Account': 'खाता बनाएँ', 'Select a waste stream to inspect bin rules, accepted materials, and municipal pickup windows.': 'डिब्बे के नियम, स्वीकार्य सामग्री और नगरपालिका संग्रह समय देखने के लिए कचरे का प्रकार चुनें।',
  'End-to-end verified doorstep pickup designed for reliability and zero landfill contamination.': 'विश्वसनीय और लैंडफिल प्रदूषण-मुक्त घर-द्वार संग्रह व्यवस्था।',
  'Cleaner Neighborhoods Start at Source': 'स्वच्छ मोहल्ले की शुरुआत स्रोत से',
  'Segregating wet, dry, and hazardous waste at home prevents toxic leachate, recovers recyclable materials, and keeps collection crews safe. Explore our awareness guides or ask EcoBot anytime.': 'घर पर गीले, सूखे और खतरनाक कचरे को अलग करने से विषैले रिसाव रुकते हैं, पुनर्चक्रण सामग्री बचती है और संग्रह कर्मी सुरक्षित रहते हैं। मार्गदर्शिका देखें या इकोबॉट से पूछें।',
  'Separating waste at source keeps organics available for composting, protects recyclable materials from contamination, and reduces the volume of residual waste sent to landfill.': 'स्रोत पर कचरा अलग करने से जैविक सामग्री खाद के लिए बचती है, पुनर्चक्रण सामग्री दूषित नहीं होती और लैंडफिल में जाने वाला अवशिष्ट कचरा घटता है।',
  'Explore the waste streams': 'कचरे के प्रकार देखें', 'Wet & organic waste': 'गीला और जैविक कचरा',
  'Dry recyclables': 'सूखा पुनर्चक्रण योग्य कचरा', 'Household hazardous waste': 'घरेलू खतरनाक कचरा',
  'Electronics & e-waste': 'इलेक्ट्रॉनिक्स और ई-कचरा', 'Sanitary & other rejects': 'स्वच्छता और अन्य अस्वीकृत कचरा',
  'Kitchen scraps and garden trimmings suitable for composting.': 'खाद बनाने योग्य रसोई अवशेष और बगीचे की कतरनें।',
  'Clean packaging, paper, containers, and other recoverable materials.': 'साफ़ पैकेजिंग, कागज़, डिब्बे और पुनर्प्राप्त की जा सकने वाली सामग्री।',
  'Batteries, chemicals, lamps, and medicines needing careful handling.': 'बैटरियाँ, रसायन, लैंप और सावधानी से संभालने वाली दवाएँ।',
  'Devices and electrical items with reusable parts and recoverable metals.': 'पुनः उपयोग योग्य पुर्ज़ों और पुनर्प्राप्त धातुओं वाले उपकरण।',
  'Soiled hygiene items and materials not accepted in standard recycling.': 'गंदे स्वच्छता उत्पाद और सामान्य पुनर्चक्रण में स्वीकार न होने वाली सामग्री।',
  'View disposal guide': 'निपटान मार्गदर्शिका देखें', 'Reduce:': 'कम करें:', 'Reuse:': 'पुनः उपयोग करें:',
  'Rinse & Dry:': 'धोएँ और सुखाएँ:', 'Compost at Home:': 'घर पर खाद बनाएँ:',
  'Wet & organic waste': 'गीला और जैविक कचरा', 'Dry recyclable waste': 'सूखा पुनर्चक्रण योग्य कचरा',
  'Electronics & e-waste': 'इलेक्ट्रॉनिक्स और ई-कचरा', 'Sanitary & other rejects': 'स्वच्छता और अन्य अस्वीकृत कचरा',
  'Definition': 'परिभाषा', 'Common examples': 'सामान्य उदाहरण', 'Correct disposal': 'सही निपटान', 'Preparation': 'तैयारी',
  'Environmental impact': 'पर्यावरणीय प्रभाव', 'Collection': 'संग्रह',
  'Soiled, composite, or sharp household waste that is not suitable for composting or standard material-recycling streams.': 'गंदा, मिश्रित या नुकीला घरेलू कचरा जो खाद या सामान्य पुनर्चक्रण के लिए उपयुक्त नहीं है।',
  'Used diapers and sanitary products, contaminated tissues, broken ceramics, mirrors, and certain multilayer wrappers.': 'इस्तेमाल किए डायपर और स्वच्छता उत्पाद, दूषित टिश्यू, टूटे सिरेमिक, आईने और कुछ बहु-परत पैकेट।',
  'Keep separate from wet and dry recycling and follow local residual-waste collection instructions. Do not flush sanitary items.': 'गीले और सूखे पुनर्चक्रण से अलग रखें और स्थानीय अवशिष्ट-कचरा निर्देश मानें। स्वच्छता उत्पादों को शौचालय में न बहाएँ।',
  'Seal soiled hygiene waste in a suitable bag. Wrap broken glass or ceramics in sturdy cardboard or thick paper and mark it as sharp.': 'गंदे स्वच्छता कचरे को उचित थैली में बंद करें। टूटे काँच या सिरेमिक को मोटे गत्ते में लपेटकर नुकीला लिखें।',
  'Separation protects workers from injury and prevents contamination of compost and recyclable materials.': 'अलग रखने से कर्मी चोट से बचते हैं और खाद व पुनर्चक्रण सामग्री दूषित नहीं होती।',
  'Follow the local reject-waste guidance; this stream has no separate pickup type in the current request form.': 'स्थानीय अस्वीकृत-कचरा निर्देश मानें; मौजूदा अनुरोध फ़ॉर्म में इसके लिए अलग पिकअप प्रकार नहीं है।',
  'Recoverable materials that can be sorted and processed again when they are clean, dry, and not mixed with food or hazardous residue.': 'साफ़, सूखी और भोजन या खतरनाक अवशेष से अलग सामग्री को छाँटकर फिर से संसाधित किया जा सकता है।',
  'Paper, cardboard, clean plastic bottles and containers, metal cans, glass jars, and rinsed milk packets.': 'कागज़, गत्ता, साफ़ प्लास्टिक बोतलें और डिब्बे, धातु के कैन, काँच की बोतलें और धुले दूध के पैकेट।',
  'Place accepted materials in the blue dry-waste bin or hand them to an authorized recycling collector. Reuse or donate items first when practical.': 'स्वीकार्य सामग्री नीले सूखे-कचरे के डिब्बे में डालें या अधिकृत पुनर्चक्रण संग्रहकर्ता को दें। संभव हो तो पहले पुनः उपयोग या दान करें।',
  'Empty containers, rinse away food residue, dry completely, and flatten cardboard. Keep soiled or laminated packaging separate.': 'डिब्बे खाली करें, भोजन के अवशेष धोएँ, पूरी तरह सुखाएँ और गत्ता चपटा करें। गंदी या लैमिनेटेड पैकेजिंग अलग रखें।',
  'Good sorting keeps materials in circulation and reduces contamination that can send otherwise recyclable loads to landfill.': 'सही छँटाई सामग्री को उपयोग में बनाए रखती है और पुनर्चक्रण योग्य कचरे को लैंडफिल में जाने से बचाती है।',
  'Tuesday and Saturday · 9:00–11:00 AM.': 'मंगलवार और शनिवार · सुबह 9:00–11:00।',
  'Household products or materials that can be toxic, corrosive, flammable, reactive, or harmful to collection workers and the environment.': 'घरेलू उत्पाद या सामग्री जो विषैली, संक्षारक, ज्वलनशील, प्रतिक्रियाशील या कर्मियों और पर्यावरण के लिए हानिकारक हो सकती है।',
  'Loose batteries, paint and solvent containers, pesticides, fluorescent lamps, and expired medicines.': 'खुली बैटरियाँ, पेंट और सॉल्वेंट के डिब्बे, कीटनाशक, फ्लोरोसेंट लैंप और अवधि समाप्त दवाएँ।',
  'Never place these in wet or dry bins or pour chemicals into drains. Hand them to an authorized hazardous-waste collector.': 'इन्हें गीले या सूखे डिब्बे में न डालें और रसायन नाली में न बहाएँ। अधिकृत खतरनाक-कचरा संग्रहकर्ता को दें।',
  'Keep substances sealed in their original labelled containers. Tape exposed battery terminals; do not open, crush, or mix chemicals.': 'पदार्थ मूल लेबल वाले बंद डिब्बों में रखें। बैटरी के खुले सिरों पर टेप लगाएँ; रसायन खोलें, कुचलें या मिलाएँ नहीं।',
  'Unsafe disposal can release toxic substances into soil and water and expose people handling mixed waste.': 'गलत निपटान से मिट्टी-पानी में विषैले पदार्थ फैल सकते हैं और मिश्रित कचरा संभालने वाले लोग जोखिम में पड़ते हैं।',
  'Thursday · 10:00 AM–12:00 PM; confirm special items with the local collector before handover.': 'गुरुवार · सुबह 10:00–दोपहर 12:00; विशेष वस्तु देने से पहले स्थानीय संग्रहकर्ता से पुष्टि करें।',
  'Discarded electrical or electronic equipment and accessories containing reusable components and materials that require specialist recovery.': 'फेंके गए विद्युत या इलेक्ट्रॉनिक उपकरण और सहायक वस्तुएँ जिनके पुर्ज़ों के लिए विशेषज्ञ पुनर्प्राप्ति चाहिए।',
  'Phones, computers, chargers, cables, routers, small appliances, and circuit boards.': 'फ़ोन, कंप्यूटर, चार्जर, केबल, राउटर, छोटे उपकरण और सर्किट बोर्ड।',
  'Keep devices intact and use an authorized e-waste collection or take-back service; never put electronics in household bins.': 'उपकरण साबुत रखें और अधिकृत ई-कचरा संग्रह सेवा को दें; इलेक्ट्रॉनिक्स घरेलू डिब्बे में न डालें।',
  'Back up and erase personal data where possible. Do not remove or damage batteries; tape exposed terminals and keep items dry.': 'जहाँ संभव हो व्यक्तिगत डेटा का बैकअप लेकर मिटाएँ। बैटरी न निकालें या नुकसान न करें; खुले सिरों पर टेप लगाएँ और वस्तुएँ सूखी रखें।',
  'Responsible recovery reduces demand for new raw materials and prevents unsafe handling of metals and batteries.': 'ज़िम्मेदार पुनर्प्राप्ति नए कच्चे माल की माँग घटाती है और धातु-बैटरियों की असुरक्षित संभाल रोकती है।',
  'Thursday · 10:00 AM–12:00 PM with hazardous collection; ask the collector about large appliances.': 'गुरुवार · सुबह 10:00–दोपहर 12:00, खतरनाक कचरे के साथ; बड़े उपकरणों के लिए संग्रहकर्ता से पूछें।',
  'No account?': 'खाता नहीं है?', 'Access your collection history and raise pickup requests': 'अपना संग्रह इतिहास देखें और पिकअप अनुरोध दर्ज करें',
  'Create an account to submit and monitor waste pickup requests': 'कचरा पिकअप अनुरोध भेजने और देखने के लिए खाता बनाएँ',
  'Enter a valid 10-digit mobile number starting with 6–9': '6–9 से शुरू होने वाला मान्य 10 अंकों का मोबाइल नंबर दर्ज करें',
  'Currently restricted to Mosale Hosahalli (PIN: 573212)': 'अभी केवल मोसले होसाहल्ली (पिन: 573212) के लिए उपलब्ध',
  '3–30 characters; letters, numbers, dots, underscores, or hyphens': '3–30 अक्षर; अक्षर, अंक, बिंदु, अंडरस्कोर या हाइफ़न',
  'Use 10+ characters with uppercase, lowercase, number, and special character': '10+ अक्षर; बड़े-छोटे अक्षर, संख्या और विशेष चिह्न शामिल करें',
  'Passwords match': 'पासवर्ड मेल खाते हैं', 'Passwords do not match': 'पासवर्ड मेल नहीं खाते', 'Checking…': 'जाँच हो रही है…',
  'Availability check needs internet.': 'उपलब्धता जाँचने के लिए इंटरनेट चाहिए।',
  'GPS is not supported by this browser. You can still enter your address manually.': 'इस ब्राउज़र में GPS समर्थित नहीं है। आप पता स्वयं दर्ज कर सकते हैं।',
  'Allow location access when your browser asks.': 'ब्राउज़र पूछे तो स्थान की अनुमति दें।',
  'Location permission was denied. Allow it in your browser settings or enter your address manually.': 'स्थान अनुमति अस्वीकार हुई। ब्राउज़र सेटिंग में अनुमति दें या पता स्वयं लिखें।',
  'Could not get a GPS fix. Try again outdoors or enter your address manually.': 'GPS स्थान नहीं मिला। बाहर फिर प्रयास करें या पता स्वयं लिखें।',
  'Could not reach address service right now.': 'अभी पता सेवा से संपर्क नहीं हो सका।',
  'Offline — address will be verified against Mosale Hosahalli (573212) on submit.': 'ऑफ़लाइन — भेजते समय मोसले होसाहल्ली (573212) के आधार पर पता जाँचा जाएगा।',
  'Confirming address exists in Mosale Hosahalli (MH Halli, 573212)…': 'मोसले होसाहल्ली (MH Halli, 573212) में पता जाँचा जा रहा है…',
  '⚠️ Could not confirm this address exists in Mosale Hosahalli (MH Halli, 573212).': '⚠️ मोसले होसाहल्ली (MH Halli, 573212) में इस पते की पुष्टि नहीं हो सकी।',
  'Please enter an item name.': 'कृपया वस्तु का नाम दर्ज करें।', 'Speech recognition is not supported in this browser.': 'इस ब्राउज़र में आवाज़ पहचान समर्थित नहीं है।',
  'Please select a valid image file (JPG, PNG, WEBP, etc.).': 'मान्य छवि फ़ाइल चुनें (JPG, PNG, WEBP आदि)।',
  'Waste Assistant': 'कचरा सहायक', 'Open Waste Assistant': 'कचरा सहायक खोलें', 'Waste guidance · English / Hindi / Kannada': 'कचरा मार्गदर्शन · अंग्रेज़ी / हिंदी / कन्नड़',
  'Start a new conversation': 'नई बातचीत शुरू करें', 'Clear conversation and start over': 'बातचीत साफ़ करके फिर शुरू करें',
  'Close Chat': 'चैट बंद करें', 'Ask about an item or collection schedule…': 'किसी वस्तु या संग्रह समय-सारणी के बारे में पूछें…',
  'Speak question': 'प्रश्न बोलें', 'Voice input': 'आवाज़ इनपुट', 'Send message': 'संदेश भेजें',
  'Built-in classification guide': 'अंतर्निहित वर्गीकरण मार्गदर्शिका',
  'Built-in waste guide': 'अंतर्निहित कचरा मार्गदर्शिका', 'Waste guidance': 'कचरा मार्गदर्शन',
  'Voice speech recognition is not supported in this browser. You can type your question!': 'इस ब्राउज़र में आवाज़ पहचान समर्थित नहीं है। आप अपना प्रश्न टाइप कर सकते हैं।',
  'Network Connection Status': 'नेटवर्क कनेक्शन स्थिति', 'Sync Now': 'अभी सिंक करें', 'Offline Buffer': 'ऑफ़लाइन बफर',
  'Selected location updated. Pin moved to the new position.': 'चुना गया स्थान अपडेट हुआ। पिन नई जगह पर है।',
  'Searching exact address...': 'सटीक पता खोजा जा रहा है...', 'Exact Google address found. Drag the pin or tap the map to adjust.': 'सटीक Google पता मिला। पिन खींचें या मानचित्र पर टैप कर बदलें।',
  'Map moved to searched location. Drag or click to adjust pin.': 'मानचित्र खोजे गए स्थान पर गया। पिन बदलने के लिए खींचें या क्लिक करें।',
  'Location not found. Try a broader area name or paste exact coordinates.': 'स्थान नहीं मिला। बड़ा क्षेत्र नाम आज़माएँ या सटीक निर्देशांक चिपकाएँ।',
  'Could not search right now. Use GPS, coordinates, or tap directly on the offline map.': 'अभी खोज नहीं हुई। GPS, निर्देशांक या ऑफ़लाइन मानचित्र पर टैप करें।',
  'Choose or search for a location before saving a home pin.': 'घर का पिन सहेजने से पहले स्थान चुनें या खोजें।',
  '🏠 Home pin saved on this device.': '🏠 इस उपकरण पर घर का पिन सहेजा गया।', '🏠 Saved home pin selected.': '🏠 सहेजा हुआ घर का पिन चुना गया।',
  'No registered address is available.': 'कोई पंजीकृत पता उपलब्ध नहीं है।', '✅ Registered address confirmed for collection.': '✅ संग्रह के लिए पंजीकृत पते की पुष्टि हुई।',
  'Current-location access is not supported by this browser.': 'इस ब्राउज़र में वर्तमान स्थान सुविधा समर्थित नहीं है।',
  'Location confirmed for pickup': 'पिकअप स्थान की पुष्टि हुई', 'Pending confirmation — adjust pin if needed, then click Confirm.': 'पुष्टि लंबित — ज़रूरत हो तो पिन बदलें और पुष्टि करें।',
  'No street label resolved yet': 'सड़क का नाम अभी नहीं मिला', 'Using Registered Address': 'पंजीकृत पता उपयोग हो रहा है',
  'Pickup Status & SMS Alerts': 'पिकअप स्थिति और SMS सूचनाएँ', 'View Dashboard': 'डैशबोर्ड देखें', 'Acknowledge & Close': 'समझा और बंद करें',
  'Schedule Update': 'समय-सारणी अपडेट', 'Confirmed': 'पुष्ट', 'Admin Browser Access Disabled': 'ब्राउज़र में प्रशासक पहुँच बंद है',
  'Return to Resident Home Page': 'निवासी मुखपृष्ठ पर लौटें'
});

Object.assign(UI_PHRASES.kn, {
  'Source-segregate household waste with confidence, verify exact pickup windows, and schedule GPS-accurate doorstep collection—even when offline.': 'ಮನೆಯ ತ್ಯಾಜ್ಯವನ್ನು ಸರಿಯಾಗಿ ವಿಂಗಡಿಸಿ, ಪಿಕಪ್ ಸಮಯ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿಯೂ GPS ನಿಖರತೆಯ ಸಂಗ್ರಹ ಕೋರಿಕೆ ಸಲ್ಲಿಸಿ.',
  'Create Account': 'ಖಾತೆ ರಚಿಸಿ', 'Select a waste stream to inspect bin rules, accepted materials, and municipal pickup windows.': 'ಡಬ್ಬಿಯ ನಿಯಮಗಳು, ಸ್ವೀಕೃತ ವಸ್ತುಗಳು ಮತ್ತು ಪುರಸಭೆ ಪಿಕಪ್ ಸಮಯ ನೋಡಲು ತ್ಯಾಜ್ಯದ ವಿಧ ಆಯ್ಕೆಮಾಡಿ.',
  'End-to-end verified doorstep pickup designed for reliability and zero landfill contamination.': 'ವಿಶ್ವಾಸಾರ್ಹತೆ ಮತ್ತು ಲ್ಯಾಂಡ್‌ಫಿಲ್ ಮಾಲಿನ್ಯ ತಡೆಯಲು ಪರಿಶೀಲಿತ ಮನೆಬಾಗಿಲಿನ ಸಂಗ್ರಹ ವ್ಯವಸ್ಥೆ.',
  'Cleaner Neighborhoods Start at Source': 'ಸ್ವಚ್ಛ ನೆರೆಹೊರೆ ಮೂಲದಲ್ಲೇ ಆರಂಭವಾಗುತ್ತದೆ',
  'Segregating wet, dry, and hazardous waste at home prevents toxic leachate, recovers recyclable materials, and keeps collection crews safe. Explore our awareness guides or ask EcoBot anytime.': 'ಮನೆಯಲ್ಲಿ ಹಸಿ, ಒಣ ಮತ್ತು ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ ಬೇರ್ಪಡಿಸುವುದರಿಂದ ವಿಷಕಾರಿ ಸೋರಿಕೆ ತಡೆಯುತ್ತದೆ, ಮರುಬಳಕೆ ವಸ್ತು ಉಳಿಯುತ್ತವೆ ಮತ್ತು ಸಂಗ್ರಹ ಸಿಬ್ಬಂದಿ ಸುರಕ್ಷಿತರಾಗುತ್ತಾರೆ. ಮಾರ್ಗದರ್ಶಿ ನೋಡಿ ಅಥವಾ ಇಕೋಬಾಟ್ ಕೇಳಿ.',
  'Separating waste at source keeps organics available for composting, protects recyclable materials from contamination, and reduces the volume of residual waste sent to landfill.': 'ಮೂಲದಲ್ಲೇ ತ್ಯಾಜ್ಯ ಬೇರ್ಪಡಿಸುವುದರಿಂದ ಸಾವಯವ ವಸ್ತು ಗೊಬ್ಬರಕ್ಕೆ ಉಳಿಯುತ್ತದೆ, ಮರುಬಳಕೆ ವಸ್ತು ಮಾಲಿನ್ಯದಿಂದ ರಕ್ಷಿತವಾಗುತ್ತವೆ ಮತ್ತು ಲ್ಯಾಂಡ್‌ಫಿಲ್‌ಗೆ ಹೋಗುವ ಉಳಿಕೆ ಕಡಿಮೆಯಾಗುತ್ತದೆ.',
  'Explore the waste streams': 'ತ್ಯಾಜ್ಯದ ವಿಧಗಳನ್ನು ನೋಡಿ', 'Wet & organic waste': 'ಹಸಿ ಮತ್ತು ಸಾವಯವ ತ್ಯಾಜ್ಯ',
  'Dry recyclables': 'ಒಣ ಮರುಬಳಕೆ ವಸ್ತುಗಳು', 'Household hazardous waste': 'ಮನೆಯ ಅಪಾಯಕಾರಿ ತ್ಯಾಜ್ಯ',
  'Electronics & e-waste': 'ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್ ಮತ್ತು ಇ-ತ್ಯಾಜ್ಯ', 'Sanitary & other rejects': 'ನೈರ್ಮಲ್ಯ ಮತ್ತು ಇತರ ತಿರಸ್ಕೃತ ತ್ಯಾಜ್ಯ',
  'Kitchen scraps and garden trimmings suitable for composting.': 'ಗೊಬ್ಬರಕ್ಕೆ ಸೂಕ್ತವಾದ ಅಡುಗೆಮನೆ ಉಳಿಕೆ ಮತ್ತು ತೋಟದ ಕತ್ತರಿಕೆ.',
  'Clean packaging, paper, containers, and other recoverable materials.': 'ಸ್ವಚ್ಛ ಪ್ಯಾಕಿಂಗ್, ಕಾಗದ, ಪಾತ್ರೆಗಳು ಮತ್ತು ಮರುಪಡೆಯಬಹುದಾದ ಇತರ ವಸ್ತುಗಳು.',
  'Batteries, chemicals, lamps, and medicines needing careful handling.': 'ಎಚ್ಚರಿಕೆಯಿಂದ ನಿರ್ವಹಿಸಬೇಕಾದ ಬ್ಯಾಟರಿ, ರಾಸಾಯನಿಕ, ದೀಪ ಮತ್ತು ಔಷಧಿಗಳು.',
  'Devices and electrical items with reusable parts and recoverable metals.': 'ಮರುಬಳಕೆ ಭಾಗಗಳು ಮತ್ತು ಮರುಪಡೆಯಬಹುದಾದ ಲೋಹಗಳಿರುವ ಸಾಧನಗಳು.',
  'Soiled hygiene items and materials not accepted in standard recycling.': 'ಮಲಿನ ನೈರ್ಮಲ್ಯ ವಸ್ತುಗಳು ಮತ್ತು ಸಾಮಾನ್ಯ ಮರುಬಳಕೆಯಲ್ಲಿ ಸ್ವೀಕಾರವಾಗದ ವಸ್ತುಗಳು.',
  'View disposal guide': 'ವಿಲೇವಾರಿ ಮಾರ್ಗದರ್ಶಿ ನೋಡಿ', 'Reduce:': 'ಕಡಿಮೆ ಮಾಡಿ:', 'Reuse:': 'ಮರುಬಳಸಿ:',
  'Rinse & Dry:': 'ತೊಳೆದು ಒಣಗಿಸಿ:', 'Compost at Home:': 'ಮನೆಯಲ್ಲಿ ಗೊಬ್ಬರ ಮಾಡಿ:',
  'Definition': 'ವ್ಯಾಖ್ಯಾನ', 'Common examples': 'ಸಾಮಾನ್ಯ ಉದಾಹರಣೆಗಳು', 'Correct disposal': 'ಸರಿಯಾದ ವಿಲೇವಾರಿ',
  'Preparation': 'ಸಿದ್ಧತೆ', 'Environmental impact': 'ಪರಿಸರದ ಪರಿಣಾಮ', 'Collection': 'ಸಂಗ್ರಹ',
  'Soiled, composite, or sharp household waste that is not suitable for composting or standard material-recycling streams.': 'ಮಲಿನ, ಮಿಶ್ರ ಅಥವಾ ಚೂಪಾದ ಮನೆಯ ತ್ಯಾಜ್ಯವು ಗೊಬ್ಬರ ಅಥವಾ ಸಾಮಾನ್ಯ ಮರುಬಳಕೆಗೆ ಸೂಕ್ತವಲ್ಲ.',
  'Used diapers and sanitary products, contaminated tissues, broken ceramics, mirrors, and certain multilayer wrappers.': 'ಬಳಸಿದ ಡೈಪರ್ ಮತ್ತು ನೈರ್ಮಲ್ಯ ವಸ್ತುಗಳು, ಮಲಿನ ಟಿಷ್ಯೂ, ಒಡೆದ ಸೆರಾಮಿಕ್, ಕನ್ನಡಿ ಮತ್ತು ಕೆಲವು ಬಹುಪದರ ಪ್ಯಾಕಿಂಗ್.',
  'Keep separate from wet and dry recycling and follow local residual-waste collection instructions. Do not flush sanitary items.': 'ಹಸಿ ಮತ್ತು ಒಣ ಮರುಬಳಕೆಯಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿಟ್ಟು ಸ್ಥಳೀಯ ಉಳಿಕೆ ತ್ಯಾಜ್ಯ ಸೂಚನೆ ಅನುಸರಿಸಿ. ನೈರ್ಮಲ್ಯ ವಸ್ತುಗಳನ್ನು ಶೌಚಾಲಯಕ್ಕೆ ಹಾಕಬೇಡಿ.',
  'Seal soiled hygiene waste in a suitable bag. Wrap broken glass or ceramics in sturdy cardboard or thick paper and mark it as sharp.': 'ಮಲಿನ ನೈರ್ಮಲ್ಯ ತ್ಯಾಜ್ಯವನ್ನು ಸರಿಯಾದ ಚೀಲದಲ್ಲಿ ಮುಚ್ಚಿ. ಒಡೆದ ಗಾಜು ಅಥವಾ ಸೆರಾಮಿಕ್ ಅನ್ನು ಗಟ್ಟಿಯಾದ ರಟ್ಟಿನಲ್ಲಿ ಸುತ್ತಿ ಚೂಪಾಗಿದೆ ಎಂದು ಗುರುತಿಸಿ.',
  'Separation protects workers from injury and prevents contamination of compost and recyclable materials.': 'ಪ್ರತ್ಯೇಕಿಸುವುದರಿಂದ ಕಾರ್ಮಿಕರಿಗೆ ಗಾಯವಾಗುವುದಿಲ್ಲ ಮತ್ತು ಗೊಬ್ಬರ ಹಾಗೂ ಮರುಬಳಕೆ ವಸ್ತು ಮಾಲಿನ್ಯವಾಗುವುದಿಲ್ಲ.',
  'Follow the local reject-waste guidance; this stream has no separate pickup type in the current request form.': 'ಸ್ಥಳೀಯ ತಿರಸ್ಕೃತ ತ್ಯಾಜ್ಯ ಮಾರ್ಗದರ್ಶಿ ಅನುಸರಿಸಿ; ಪ್ರಸ್ತುತ ಕೋರಿಕೆ ಫಾರ್ಮ್‌ನಲ್ಲಿ ಇದಕ್ಕೆ ಪ್ರತ್ಯೇಕ ಪಿಕಪ್ ವಿಧವಿಲ್ಲ.',
  'Recoverable materials that can be sorted and processed again when they are clean, dry, and not mixed with food or hazardous residue.': 'ಸ್ವಚ್ಛ, ಒಣ ಮತ್ತು ಆಹಾರ ಅಥವಾ ಅಪಾಯಕಾರಿ ಉಳಿಕೆಯಿಂದ ಪ್ರತ್ಯೇಕ ವಸ್ತುಗಳನ್ನು ವಿಂಗಡಿಸಿ ಮರುಸಂಸ್ಕರಿಸಬಹುದು.',
  'Paper, cardboard, clean plastic bottles and containers, metal cans, glass jars, and rinsed milk packets.': 'ಕಾಗದ, ರಟ್ಟು, ಸ್ವಚ್ಛ ಪ್ಲಾಸ್ಟಿಕ್ ಬಾಟಲಿ ಮತ್ತು ಪಾತ್ರೆ, ಲೋಹದ ಡಬ್ಬಿ, ಗಾಜಿನ ಬಾಟಲಿ ಮತ್ತು ತೊಳೆದ ಹಾಲಿನ ಪ್ಯಾಕೆಟ್.',
  'Place accepted materials in the blue dry-waste bin or hand them to an authorized recycling collector. Reuse or donate items first when practical.': 'ಸ್ವೀಕೃತ ವಸ್ತುಗಳನ್ನು ನೀಲಿ ಒಣ ತ್ಯಾಜ್ಯ ಡಬ್ಬಿಗೆ ಹಾಕಿ ಅಥವಾ ಅಧಿಕೃತ ಸಂಗ್ರಹಕಾರರಿಗೆ ನೀಡಿ. ಸಾಧ್ಯವಾದರೆ ಮೊದಲು ಮರುಬಳಕೆ ಅಥವಾ ದಾನ ಮಾಡಿ.',
  'Empty containers, rinse away food residue, dry completely, and flatten cardboard. Keep soiled or laminated packaging separate.': 'ಪಾತ್ರೆ ಖಾಲಿಮಾಡಿ, ಆಹಾರ ಉಳಿಕೆ ತೊಳೆದು, ಸಂಪೂರ್ಣ ಒಣಗಿಸಿ, ರಟ್ಟನ್ನು ಮಡಚಿ. ಮಲಿನ ಅಥವಾ ಲ್ಯಾಮಿನೇಟ್ ಪ್ಯಾಕಿಂಗ್ ಪ್ರತ್ಯೇಕವಾಗಿಡಿ.',
  'Good sorting keeps materials in circulation and reduces contamination that can send otherwise recyclable loads to landfill.': 'ಸರಿಯಾದ ವಿಂಗಡಣೆ ವಸ್ತುಗಳನ್ನು ಮರುಚಕ್ರದಲ್ಲಿ ಇಡುತ್ತದೆ ಮತ್ತು ಮರುಬಳಕೆ ವಸ್ತು ಲ್ಯಾಂಡ್‌ಫಿಲ್‌ಗೆ ಹೋಗುವುದನ್ನು ತಡೆಯುತ್ತದೆ.',
  'Tuesday and Saturday · 9:00–11:00 AM.': 'ಮಂಗಳವಾರ ಮತ್ತು ಶನಿವಾರ · ಬೆಳಿಗ್ಗೆ 9:00–11:00.',
  'Household products or materials that can be toxic, corrosive, flammable, reactive, or harmful to collection workers and the environment.': 'ವಿಷಕಾರಿ, ನಾಶಕಾರಿ, ದಹನಶೀಲ ಅಥವಾ ಸಂಗ್ರಹ ಸಿಬ್ಬಂದಿ ಹಾಗೂ ಪರಿಸರಕ್ಕೆ ಹಾನಿಕಾರಕವಾಗಬಹುದಾದ ಮನೆಯ ವಸ್ತುಗಳು.',
  'Loose batteries, paint and solvent containers, pesticides, fluorescent lamps, and expired medicines.': 'ಸಡಿಲ ಬ್ಯಾಟರಿ, ಬಣ್ಣ ಮತ್ತು ದ್ರಾವಕದ ಡಬ್ಬಿ, ಕೀಟನಾಶಕ, ಫ್ಲೋರೊಸೆಂಟ್ ದೀಪ ಮತ್ತು ಅವಧಿ ಮೀರಿದ ಔಷಧಿ.',
  'Never place these in wet or dry bins or pour chemicals into drains. Hand them to an authorized hazardous-waste collector.': 'ಇವುಗಳನ್ನು ಹಸಿ ಅಥವಾ ಒಣ ಡಬ್ಬಿಗೆ ಹಾಕಬೇಡಿ ಅಥವಾ ರಾಸಾಯನಿಕವನ್ನು ಚರಂಡಿಗೆ ಸುರಿಯಬೇಡಿ. ಅಧಿಕೃತ ಸಂಗ್ರಹಕಾರರಿಗೆ ನೀಡಿ.',
  'Keep substances sealed in their original labelled containers. Tape exposed battery terminals; do not open, crush, or mix chemicals.': 'ವಸ್ತುಗಳನ್ನು ಮೂಲ ಲೇಬಲ್ ಇರುವ ಮುಚ್ಚಿದ ಪಾತ್ರೆಯಲ್ಲಿ ಇಡಿ. ಬ್ಯಾಟರಿ ತುದಿಗೆ ಟೇಪ್ ಹಾಕಿ; ರಾಸಾಯನಿಕ ತೆರೆಯಬೇಡಿ, ಪುಡಿಮಾಡಬೇಡಿ ಅಥವಾ ಬೆರೆಸಬೇಡಿ.',
  'Unsafe disposal can release toxic substances into soil and water and expose people handling mixed waste.': 'ಅಸುರಕ್ಷಿತ ವಿಲೇವಾರಿಯಿಂದ ಮಣ್ಣು ಮತ್ತು ನೀರಿಗೆ ವಿಷಕಾರಿ ವಸ್ತು ಸೇರಿ ಮಿಶ್ರ ತ್ಯಾಜ್ಯ ನಿರ್ವಹಿಸುವವರಿಗೆ ಅಪಾಯ ಉಂಟಾಗುತ್ತದೆ.',
  'Thursday · 10:00 AM–12:00 PM; confirm special items with the local collector before handover.': 'ಗುರುವಾರ · ಬೆಳಿಗ್ಗೆ 10:00–ಮಧ್ಯಾಹ್ನ 12:00; ವಿಶೇಷ ವಸ್ತು ನೀಡುವ ಮೊದಲು ಸ್ಥಳೀಯ ಸಂಗ್ರಹಕಾರರಿಂದ ದೃಢೀಕರಿಸಿ.',
  'Discarded electrical or electronic equipment and accessories containing reusable components and materials that require specialist recovery.': 'ಮರುಬಳಕೆ ಭಾಗಗಳಿರುವ ಮತ್ತು ತಜ್ಞರ ಮರುಪಡೆಯುವಿಕೆ ಅಗತ್ಯವಿರುವ ತ್ಯಜಿಸಿದ ವಿದ್ಯುತ್ ಅಥವಾ ಎಲೆಕ್ಟ್ರಾನಿಕ್ ಸಾಧನಗಳು.',
  'Phones, computers, chargers, cables, routers, small appliances, and circuit boards.': 'ಫೋನ್, ಕಂಪ್ಯೂಟರ್, ಚಾರ್ಜರ್, ಕೇಬಲ್, ರೌಟರ್, ಸಣ್ಣ ಸಾಧನ ಮತ್ತು ಸರ್ಕ್ಯೂಟ್ ಬೋರ್ಡ್.',
  'Keep devices intact and use an authorized e-waste collection or take-back service; never put electronics in household bins.': 'ಸಾಧನಗಳನ್ನು ಅಖಂಡವಾಗಿಟ್ಟು ಅಧಿಕೃತ ಇ-ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ಸೇವೆ ಬಳಸಿ; ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್ ಅನ್ನು ಮನೆಯ ಡಬ್ಬಿಗೆ ಹಾಕಬೇಡಿ.',
  'Back up and erase personal data where possible. Do not remove or damage batteries; tape exposed terminals and keep items dry.': 'ಸಾಧ್ಯವಾದಲ್ಲಿ ವೈಯಕ್ತಿಕ ಡೇಟಾ ಬ್ಯಾಕಪ್ ಮಾಡಿ ಅಳಿಸಿ. ಬ್ಯಾಟರಿ ತೆಗೆಯಬೇಡಿ ಅಥವಾ ಹಾನಿಮಾಡಬೇಡಿ; ತೆರೆದ ತುದಿಗೆ ಟೇಪ್ ಹಾಕಿ, ಒಣವಾಗಿಡಿ.',
  'Responsible recovery reduces demand for new raw materials and prevents unsafe handling of metals and batteries.': 'ಜವಾಬ್ದಾರಿಯುತ ಮರುಪಡೆಯುವಿಕೆ ಹೊಸ ಕಚ್ಚಾ ವಸ್ತು ಬೇಡಿಕೆ ಕಡಿಮೆ ಮಾಡಿ ಲೋಹ ಮತ್ತು ಬ್ಯಾಟರಿಯ ಅಸುರಕ್ಷಿತ ನಿರ್ವಹಣೆ ತಡೆಯುತ್ತದೆ.',
  'Thursday · 10:00 AM–12:00 PM with hazardous collection; ask the collector about large appliances.': 'ಗುರುವಾರ · ಬೆಳಿಗ್ಗೆ 10:00–ಮಧ್ಯಾಹ್ನ 12:00, ಅಪಾಯಕಾರಿ ಸಂಗ್ರಹದೊಂದಿಗೆ; ದೊಡ್ಡ ಸಾಧನಗಳಿಗೆ ಸಂಗ್ರಹಕಾರರನ್ನು ಕೇಳಿ.',
  'No account?': 'ಖಾತೆ ಇಲ್ಲವೇ?', 'Access your collection history and raise pickup requests': 'ನಿಮ್ಮ ಸಂಗ್ರಹ ಇತಿಹಾಸ ನೋಡಿ ಮತ್ತು ಪಿಕಪ್ ಕೋರಿಕೆ ಸಲ್ಲಿಸಿ',
  'Create an account to submit and monitor waste pickup requests': 'ತ್ಯಾಜ್ಯ ಪಿಕಪ್ ಕೋರಿಕೆ ಸಲ್ಲಿಸಲು ಮತ್ತು ಗಮನಿಸಲು ಖಾತೆ ರಚಿಸಿ',
  'Enter a valid 10-digit mobile number starting with 6–9': '6–9ರಿಂದ ಆರಂಭವಾಗುವ ಸರಿಯಾದ 10 ಅಂಕಿಯ ಮೊಬೈಲ್ ಸಂಖ್ಯೆ ನಮೂದಿಸಿ',
  'Currently restricted to Mosale Hosahalli (PIN: 573212)': 'ಪ್ರಸ್ತುತ ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ (ಪಿನ್: 573212)ಗೆ ಮಾತ್ರ ಸೀಮಿತ',
  '3–30 characters; letters, numbers, dots, underscores, or hyphens': '3–30 ಅಕ್ಷರಗಳು; ಅಕ್ಷರ, ಸಂಖ್ಯೆ, ಚುಕ್ಕೆ, ಅಂಡರ್‌ಸ್ಕೋರ್ ಅಥವಾ ಹೈಫನ್',
  'Use 10+ characters with uppercase, lowercase, number, and special character': 'ದೊಡ್ಡ-ಚಿಕ್ಕ ಅಕ್ಷರ, ಸಂಖ್ಯೆ ಮತ್ತು ವಿಶೇಷ ಚಿಹ್ನೆಯೊಂದಿಗೆ 10+ ಅಕ್ಷರ ಬಳಸಿ',
  'Passwords match': 'ಪಾಸ್‌ವರ್ಡ್‌ಗಳು ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ', 'Passwords do not match': 'ಪಾಸ್‌ವರ್ಡ್‌ಗಳು ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ', 'Checking…': 'ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ…',
  'Availability check needs internet.': 'ಲಭ್ಯತೆ ಪರಿಶೀಲಿಸಲು ಇಂಟರ್ನೆಟ್ ಅಗತ್ಯ.',
  'GPS is not supported by this browser. You can still enter your address manually.': 'ಈ ಬ್ರೌಸರ್‌ನಲ್ಲಿ GPS ಬೆಂಬಲವಿಲ್ಲ. ವಿಳಾಸವನ್ನು ಕೈಯಾರೆ ನಮೂದಿಸಬಹುದು.',
  'Allow location access when your browser asks.': 'ಬ್ರೌಸರ್ ಕೇಳಿದಾಗ ಸ್ಥಳ ಅನುಮತಿ ನೀಡಿ.',
  'Location permission was denied. Allow it in your browser settings or enter your address manually.': 'ಸ್ಥಳ ಅನುಮತಿ ನಿರಾಕರಿಸಲಾಗಿದೆ. ಬ್ರೌಸರ್ ಸೆಟ್ಟಿಂಗ್‌ನಲ್ಲಿ ಅನುಮತಿಸಿ ಅಥವಾ ವಿಳಾಸ ಕೈಯಾರೆ ನಮೂದಿಸಿ.',
  'Could not get a GPS fix. Try again outdoors or enter your address manually.': 'GPS ಸ್ಥಳ ಸಿಗಲಿಲ್ಲ. ಹೊರಗೆ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ ಅಥವಾ ವಿಳಾಸ ಕೈಯಾರೆ ನಮೂದಿಸಿ.',
  'Could not reach address service right now.': 'ಈಗ ವಿಳಾಸ ಸೇವೆಯನ್ನು ಸಂಪರ್ಕಿಸಲಾಗಲಿಲ್ಲ.',
  'Offline — address will be verified against Mosale Hosahalli (573212) on submit.': 'ಆಫ್‌ಲೈನ್ — ಸಲ್ಲಿಸಿದಾಗ ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ (573212) ಆಧಾರದಲ್ಲಿ ವಿಳಾಸ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ.',
  'Confirming address exists in Mosale Hosahalli (MH Halli, 573212)…': 'ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ (MH Halli, 573212) ವಿಳಾಸವನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ…',
  '⚠️ Could not confirm this address exists in Mosale Hosahalli (MH Halli, 573212).': '⚠️ ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ (MH Halli, 573212) ವಿಳಾಸವನ್ನು ದೃಢೀಕರಿಸಲಾಗಲಿಲ್ಲ.',
  'Please enter an item name.': 'ವಸ್ತುವಿನ ಹೆಸರನ್ನು ನಮೂದಿಸಿ.', 'Speech recognition is not supported in this browser.': 'ಈ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಧ್ವನಿ ಗುರುತಿಸುವಿಕೆ ಬೆಂಬಲವಿಲ್ಲ.',
  'Please select a valid image file (JPG, PNG, WEBP, etc.).': 'ಸರಿಯಾದ ಚಿತ್ರ ಫೈಲ್ ಆಯ್ಕೆಮಾಡಿ (JPG, PNG, WEBP ಇತ್ಯಾದಿ).',
  'Waste Assistant': 'ತ್ಯಾಜ್ಯ ಸಹಾಯಕ', 'Open Waste Assistant': 'ತ್ಯಾಜ್ಯ ಸಹಾಯಕ ತೆರೆಯಿರಿ', 'Waste guidance · English / Hindi / Kannada': 'ತ್ಯಾಜ್ಯ ಮಾರ್ಗದರ್ಶನ · ಇಂಗ್ಲಿಷ್ / ಹಿಂದಿ / ಕನ್ನಡ',
  'Start a new conversation': 'ಹೊಸ ಸಂಭಾಷಣೆ ಆರಂಭಿಸಿ', 'Clear conversation and start over': 'ಸಂಭಾಷಣೆ ತೆರವುಗೊಳಿಸಿ ಮತ್ತೆ ಆರಂಭಿಸಿ',
  'Close Chat': 'ಚಾಟ್ ಮುಚ್ಚಿ', 'Ask about an item or collection schedule…': 'ವಸ್ತು ಅಥವಾ ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿ ಬಗ್ಗೆ ಕೇಳಿ…',
  'Speak question': 'ಪ್ರಶ್ನೆ ಮಾತನಾಡಿ', 'Voice input': 'ಧ್ವನಿ ಇನ್‌ಪುಟ್', 'Send message': 'ಸಂದೇಶ ಕಳುಹಿಸಿ',
  'Built-in classification guide': 'ಅಂತರ್ನಿರ್ಮಿತ ವರ್ಗೀಕರಣ ಮಾರ್ಗದರ್ಶಿ',
  'Built-in waste guide': 'ಅಂತರ್ನಿರ್ಮಿತ ತ್ಯಾಜ್ಯ ಮಾರ್ಗದರ್ಶಿ', 'Waste guidance': 'ತ್ಯಾಜ್ಯ ಮಾರ್ಗದರ್ಶನ',
  'Voice speech recognition is not supported in this browser. You can type your question!': 'ಈ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಧ್ವನಿ ಗುರುತಿಸುವಿಕೆ ಬೆಂಬಲವಿಲ್ಲ. ನಿಮ್ಮ ಪ್ರಶ್ನೆ ಟೈಪ್ ಮಾಡಬಹುದು!',
  'Network Connection Status': 'ನೆಟ್‌ವರ್ಕ್ ಸಂಪರ್ಕ ಸ್ಥಿತಿ', 'Sync Now': 'ಈಗ ಸಿಂಕ್ ಮಾಡಿ', 'Offline Buffer': 'ಆಫ್‌ಲೈನ್ ಬಫರ್',
  'Selected location updated. Pin moved to the new position.': 'ಆಯ್ಕೆ ಮಾಡಿದ ಸ್ಥಳ ನವೀಕರಿಸಲಾಗಿದೆ. ಪಿನ್ ಹೊಸ ಸ್ಥಳಕ್ಕೆ ಸರಿಸಲಾಗಿದೆ.',
  'Searching exact address...': 'ನಿಖರ ವಿಳಾಸ ಹುಡುಕಲಾಗುತ್ತಿದೆ...', 'Exact Google address found. Drag the pin or tap the map to adjust.': 'ನಿಖರ Google ವಿಳಾಸ ಸಿಕ್ಕಿದೆ. ಪಿನ್ ಎಳೆಯಿರಿ ಅಥವಾ ನಕ್ಷೆ ಸ್ಪರ್ಶಿಸಿ ಹೊಂದಿಸಿ.',
  'Map moved to searched location. Drag or click to adjust pin.': 'ನಕ್ಷೆ ಹುಡುಕಿದ ಸ್ಥಳಕ್ಕೆ ಸರಿಸಲಾಗಿದೆ. ಪಿನ್ ಹೊಂದಿಸಲು ಎಳೆಯಿರಿ ಅಥವಾ ಕ್ಲಿಕ್ ಮಾಡಿ.',
  'Location not found. Try a broader area name or paste exact coordinates.': 'ಸ್ಥಳ ಸಿಗಲಿಲ್ಲ. ದೊಡ್ಡ ಪ್ರದೇಶದ ಹೆಸರು ಪ್ರಯತ್ನಿಸಿ ಅಥವಾ ನಿಖರ ನಿರ್ದೇಶಾಂಕ ಅಂಟಿಸಿ.',
  'Could not search right now. Use GPS, coordinates, or tap directly on the offline map.': 'ಈಗ ಹುಡುಕಲಾಗಲಿಲ್ಲ. GPS, ನಿರ್ದೇಶಾಂಕ ಬಳಸಿ ಅಥವಾ ಆಫ್‌ಲೈನ್ ನಕ್ಷೆ ಸ್ಪರ್ಶಿಸಿ.',
  'Choose or search for a location before saving a home pin.': 'ಮನೆಯ ಪಿನ್ ಉಳಿಸುವ ಮೊದಲು ಸ್ಥಳ ಆಯ್ಕೆಮಾಡಿ ಅಥವಾ ಹುಡುಕಿ.',
  '🏠 Home pin saved on this device.': '🏠 ಈ ಸಾಧನದಲ್ಲಿ ಮನೆಯ ಪಿನ್ ಉಳಿಸಲಾಗಿದೆ.', '🏠 Saved home pin selected.': '🏠 ಉಳಿಸಿದ ಮನೆಯ ಪಿನ್ ಆಯ್ಕೆಮಾಡಲಾಗಿದೆ.',
  'No registered address is available.': 'ನೋಂದಾಯಿತ ವಿಳಾಸ ಲಭ್ಯವಿಲ್ಲ.', '✅ Registered address confirmed for collection.': '✅ ಸಂಗ್ರಹಕ್ಕೆ ನೋಂದಾಯಿತ ವಿಳಾಸ ದೃಢೀಕರಿಸಲಾಗಿದೆ.',
  'Current-location access is not supported by this browser.': 'ಈ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಪ್ರಸ್ತುತ ಸ್ಥಳ ಪ್ರವೇಶ ಬೆಂಬಲವಿಲ್ಲ.',
  'Location confirmed for pickup': 'ಪಿಕಪ್ ಸ್ಥಳ ದೃಢೀಕರಿಸಲಾಗಿದೆ', 'Pending confirmation — adjust pin if needed, then click Confirm.': 'ದೃಢೀಕರಣ ಬಾಕಿ — ಬೇಕಾದರೆ ಪಿನ್ ಹೊಂದಿಸಿ, ನಂತರ ದೃಢೀಕರಿಸಿ.',
  'No street label resolved yet': 'ರಸ್ತೆ ಹೆಸರು ಇನ್ನೂ ಪತ್ತೆಯಾಗಿಲ್ಲ', 'Using Registered Address': 'ನೋಂದಾಯಿತ ವಿಳಾಸ ಬಳಕೆಯಲ್ಲಿದೆ',
  'Pickup Status & SMS Alerts': 'ಪಿಕಪ್ ಸ್ಥಿತಿ ಮತ್ತು SMS ಸೂಚನೆಗಳು', 'View Dashboard': 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ನೋಡಿ', 'Acknowledge & Close': 'ಅರ್ಥವಾಯಿತು, ಮುಚ್ಚಿ',
  'Schedule Update': 'ವೇಳಾಪಟ್ಟಿ ನವೀಕರಣ', 'Confirmed': 'ದೃಢೀಕರಿಸಲಾಗಿದೆ', 'Admin Browser Access Disabled': 'ಬ್ರೌಸರ್‌ನಲ್ಲಿ ನಿರ್ವಾಹಕ ಪ್ರವೇಶ ನಿಷ್ಕ್ರಿಯವಾಗಿದೆ',
  'Return to Resident Home Page': 'ನಿವಾಸಿ ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ'
});

Object.assign(UI_PHRASES.hi, {
  'Could not update your details. Please check the phone number and try again.': 'आपका विवरण अपडेट नहीं हो सका। फ़ोन नंबर जाँचकर फिर प्रयास करें।',
  'Your phone number and address have been updated for future requests.': 'भविष्य के अनुरोधों के लिए आपका फ़ोन नंबर और पता अपडेट कर दिया गया है।',
  'Invalid JSON payload.': 'अमान्य JSON डेटा।', 'Security validation failed. Please refresh and try again.': 'सुरक्षा जाँच विफल हुई। पृष्ठ रीफ़्रेश करके फिर प्रयास करें।',
  'Please fill in all required fields.': 'कृपया सभी आवश्यक फ़ील्ड भरें।', 'Special instructions must be 500 characters or fewer.': 'विशेष निर्देश 500 अक्षरों या उससे कम होने चाहिए।',
  'Scheduled pickup time must be 60 characters or fewer.': 'निर्धारित संग्रह समय 60 अक्षरों या उससे कम होना चाहिए।',
  'Both latitude and longitude are required for a pinned location.': 'पिन किए स्थान के लिए अक्षांश और देशांतर दोनों आवश्यक हैं।',
  'Coordinates are out of valid geographic range.': 'निर्देशांक मान्य भौगोलिक सीमा से बाहर हैं।', 'Invalid latitude or longitude format.': 'अक्षांश या देशांतर का प्रारूप अमान्य है।',
  'Location accuracy must be non-negative.': 'स्थान सटीकता शून्य या उससे अधिक होनी चाहिए।', 'Invalid location accuracy format.': 'स्थान सटीकता का प्रारूप अमान्य है।',
  'Maps URL must be a Google Maps HTTPS link.': 'मानचित्र URL Google Maps का HTTPS लिंक होना चाहिए।',
  'Invalid collection date format.': 'संग्रह तिथि का प्रारूप अमान्य है।', 'Please select a future date.': 'कृपया भविष्य की तिथि चुनें।',
  'Invalid waste type selected.': 'चुना गया कचरा प्रकार अमान्य है।', 'Selected date does not match the waste collection schedule.': 'चुनी गई तिथि कचरा संग्रह समय-सारणी से मेल नहीं खाती।',
  'Request saved successfully.': 'अनुरोध सफलतापूर्वक सहेजा गया।', 'Authentication required for synchronization.': 'सिंक करने के लिए प्रमाणीकरण आवश्यक है।',
  'User not found.': 'उपयोगकर्ता नहीं मिला।', 'Invalid request buffer.': 'अनुरोध बफर अमान्य है।',
  'Offline buffer exceeds the 100-request limit.': 'ऑफ़लाइन बफर 100 अनुरोधों की सीमा से अधिक है।', 'Invalid buffered request.': 'बफर किया गया अनुरोध अमान्य है।',
  'Please enter a valid 10-digit mobile number starting with 6, 7, 8, or 9.': '6, 7, 8 या 9 से शुरू होने वाला मान्य 10 अंकों का मोबाइल नंबर दर्ज करें।',
  'Please enter a real mobile number (repeating digits are not allowed).': 'वास्तविक मोबाइल नंबर दर्ज करें (एक ही अंक बार-बार नहीं हो सकता)।',
  'Please enter your real mobile number (test/sequential numbers are not allowed).': 'अपना वास्तविक मोबाइल नंबर दर्ज करें (परीक्षण या क्रमिक नंबर मान्य नहीं हैं)।',
  'Username must be 3 to 30 characters.': 'उपयोगकर्ता नाम 3 से 30 अक्षरों का होना चाहिए।',
  'Username can contain only letters, numbers, dots, underscores, and hyphens.': 'उपयोगकर्ता नाम में केवल अक्षर, अंक, बिंदु, अंडरस्कोर और हाइफ़न हो सकते हैं।',
  'Password must contain at least 10 characters.': 'पासवर्ड में कम से कम 10 अक्षर होने चाहिए।',
  'Password must be 128 characters or fewer.': 'पासवर्ड 128 अक्षरों या उससे कम का होना चाहिए।',
  'Password must include at least one uppercase letter.': 'पासवर्ड में कम से कम एक बड़ा अक्षर होना चाहिए।',
  'Password must include at least one lowercase letter.': 'पासवर्ड में कम से कम एक छोटा अक्षर होना चाहिए।',
  'Password must include at least one number.': 'पासवर्ड में कम से कम एक अंक होना चाहिए।',
  'Password must include at least one special character.': 'पासवर्ड में कम से कम एक विशेष चिह्न होना चाहिए।',
  'Password cannot contain four repeated characters in a row.': 'पासवर्ड में एक ही अक्षर लगातार चार बार नहीं आ सकता।',
  'Registration is restricted to Mosale Hosahalli (MH Halli, 573212).': 'पंजीकरण केवल मोसले होसाहल्ली (MH Halli, 573212) के लिए है।',
  'Could not confirm this address exists in Mosale Hosahalli (MH Halli, 573212). Please enter a real street, landmark, or village name in MH Halli.': 'मोसले होसाहल्ली (MH Halli, 573212) में इस पते की पुष्टि नहीं हुई। MH Halli की वास्तविक सड़क, स्थलचिह्न या गाँव का नाम दर्ज करें।',
  'This address resolved outside Mosale Hosahalli (MH Halli, 573212). Please enter an address located in MH Halli.': 'यह पता मोसले होसाहल्ली (MH Halli, 573212) के बाहर है। MH Halli का पता दर्ज करें।',
  'Current password is incorrect.': 'वर्तमान पासवर्ड गलत है।', 'New password must contain at least 12 characters.': 'नए पासवर्ड में कम से कम 12 अक्षर होने चाहिए।',
  'New password and confirmation do not match.': 'नया पासवर्ड और पुष्टि मेल नहीं खाते।',
  'Could not save the new password. Please try again or contact the system administrator.': 'नया पासवर्ड सहेजा नहीं जा सका। फिर प्रयास करें या सिस्टम प्रशासक से संपर्क करें।',
  'Administrator password changed successfully.': 'प्रशासक पासवर्ड सफलतापूर्वक बदला गया।', 'Choose a new collection date.': 'नई संग्रह तिथि चुनें।',
  'Time must be 80 characters or fewer and the reason 250 characters or fewer.': 'समय 80 और कारण 250 अक्षरों से अधिक नहीं होना चाहिए।',
  'Too many requests. Please wait a minute and try again.': 'बहुत अधिक अनुरोध। एक मिनट प्रतीक्षा कर फिर प्रयास करें।',
  'Please enter a question or waste item.': 'कृपया प्रश्न या कचरे की वस्तु दर्ज करें।',
  'Please keep your question under 1000 characters.': 'प्रश्न 1000 अक्षरों से कम रखें।',
  'Could not save the new password. Please try again or contact the system administrator.': 'नया पासवर्ड सहेजा नहीं जा सका। फिर प्रयास करें या सिस्टम प्रशासक से संपर्क करें।'
});

Object.assign(UI_PHRASES.kn, {
  'Could not update your details. Please check the phone number and try again.': 'ನಿಮ್ಮ ವಿವರ ನವೀಕರಿಸಲಾಗಲಿಲ್ಲ. ಫೋನ್ ಸಂಖ್ಯೆ ಪರಿಶೀಲಿಸಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.',
  'Your phone number and address have been updated for future requests.': 'ಮುಂದಿನ ಕೋರಿಕೆಗಳಿಗಾಗಿ ನಿಮ್ಮ ಫೋನ್ ಸಂಖ್ಯೆ ಮತ್ತು ವಿಳಾಸ ನವೀಕರಿಸಲಾಗಿದೆ.',
  'Invalid JSON payload.': 'ಅಮಾನ್ಯ JSON ಡೇಟಾ.', 'Security validation failed. Please refresh and try again.': 'ಭದ್ರತಾ ಪರಿಶೀಲನೆ ವಿಫಲವಾಗಿದೆ. ಪುಟವನ್ನು ರಿಫ್ರೆಶ್ ಮಾಡಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.',
  'Please fill in all required fields.': 'ಎಲ್ಲಾ ಅಗತ್ಯ ಕ್ಷೇತ್ರಗಳನ್ನು ಭರ್ತಿ ಮಾಡಿ.', 'Special instructions must be 500 characters or fewer.': 'ವಿಶೇಷ ಸೂಚನೆಗಳು 500 ಅಕ್ಷರಗಳು ಅಥವಾ ಕಡಿಮೆ ಇರಬೇಕು.',
  'Scheduled pickup time must be 60 characters or fewer.': 'ನಿಗದಿತ ಸಂಗ್ರಹ ಸಮಯ 60 ಅಕ್ಷರಗಳು ಅಥವಾ ಕಡಿಮೆ ಇರಬೇಕು.',
  'Both latitude and longitude are required for a pinned location.': 'ಪಿನ್ ಮಾಡಿದ ಸ್ಥಳಕ್ಕೆ ಅಕ್ಷಾಂಶ ಮತ್ತು ರೇಖಾಂಶ ಎರಡೂ ಅಗತ್ಯ.',
  'Coordinates are out of valid geographic range.': 'ನಿರ್ದೇಶಾಂಕಗಳು ಮಾನ್ಯ ಭೌಗೋಳಿಕ ವ್ಯಾಪ್ತಿಯ ಹೊರಗಿವೆ.', 'Invalid latitude or longitude format.': 'ಅಕ್ಷಾಂಶ ಅಥವಾ ರೇಖಾಂಶದ ಸ್ವರೂಪ ಅಮಾನ್ಯವಾಗಿದೆ.',
  'Location accuracy must be non-negative.': 'ಸ್ಥಳದ ನಿಖರತೆ ಶೂನ್ಯ ಅಥವಾ ಅದಕ್ಕಿಂತ ಹೆಚ್ಚಿರಬೇಕು.', 'Invalid location accuracy format.': 'ಸ್ಥಳದ ನಿಖರತೆಯ ಸ್ವರೂಪ ಅಮಾನ್ಯವಾಗಿದೆ.',
  'Maps URL must be a Google Maps HTTPS link.': 'ನಕ್ಷೆ URL Google Maps HTTPS ಲಿಂಕ್ ಆಗಿರಬೇಕು.',
  'Invalid collection date format.': 'ಸಂಗ್ರಹ ದಿನಾಂಕದ ಸ್ವರೂಪ ಅಮಾನ್ಯವಾಗಿದೆ.', 'Please select a future date.': 'ಭವಿಷ್ಯದ ದಿನಾಂಕ ಆಯ್ಕೆಮಾಡಿ.',
  'Invalid waste type selected.': 'ಆಯ್ಕೆ ಮಾಡಿದ ತ್ಯಾಜ್ಯದ ವಿಧ ಅಮಾನ್ಯವಾಗಿದೆ.', 'Selected date does not match the waste collection schedule.': 'ಆಯ್ಕೆ ಮಾಡಿದ ದಿನಾಂಕ ತ್ಯಾಜ್ಯ ಸಂಗ್ರಹ ವೇಳಾಪಟ್ಟಿಗೆ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ.',
  'Request saved successfully.': 'ಕೋರಿಕೆ ಯಶಸ್ವಿಯಾಗಿ ಉಳಿಸಲಾಗಿದೆ.', 'Authentication required for synchronization.': 'ಸಿಂಕ್ ಮಾಡಲು ದೃಢೀಕರಣ ಅಗತ್ಯ.',
  'User not found.': 'ಬಳಕೆದಾರರು ಕಂಡುಬಂದಿಲ್ಲ.', 'Invalid request buffer.': 'ಕೋರಿಕೆ ಬಫರ್ ಅಮಾನ್ಯವಾಗಿದೆ.',
  'Offline buffer exceeds the 100-request limit.': 'ಆಫ್‌ಲೈನ್ ಬಫರ್ 100 ಕೋರಿಕೆ ಮಿತಿಯನ್ನು ಮೀರಿದೆ.', 'Invalid buffered request.': 'ಬಫರ್ ಮಾಡಿದ ಕೋರಿಕೆ ಅಮಾನ್ಯವಾಗಿದೆ.',
  'Please enter a valid 10-digit mobile number starting with 6, 7, 8, or 9.': '6, 7, 8 ಅಥವಾ 9ರಿಂದ ಆರಂಭವಾಗುವ ಸರಿಯಾದ 10 ಅಂಕಿಯ ಮೊಬೈಲ್ ಸಂಖ್ಯೆ ನಮೂದಿಸಿ.',
  'Please enter a real mobile number (repeating digits are not allowed).': 'ನಿಜವಾದ ಮೊಬೈಲ್ ಸಂಖ್ಯೆ ನಮೂದಿಸಿ (ಪುನರಾವರ್ತಿತ ಅಂಕಿಗಳು ಅನುಮತಿಸಲ್ಪಡುವುದಿಲ್ಲ).',
  'Please enter your real mobile number (test/sequential numbers are not allowed).': 'ನಿಮ್ಮ ನಿಜವಾದ ಮೊಬೈಲ್ ಸಂಖ್ಯೆ ನಮೂದಿಸಿ (ಪರೀಕ್ಷಾ/ಕ್ರಮಬದ್ಧ ಸಂಖ್ಯೆಗಳು ಬೇಡ).',
  'Username must be 3 to 30 characters.': 'ಬಳಕೆದಾರ ಹೆಸರು 3ರಿಂದ 30 ಅಕ್ಷರಗಳಿರಬೇಕು.',
  'Username can contain only letters, numbers, dots, underscores, and hyphens.': 'ಬಳಕೆದಾರ ಹೆಸರಿನಲ್ಲಿ ಅಕ್ಷರ, ಸಂಖ್ಯೆ, ಚುಕ್ಕೆ, ಅಂಡರ್‌ಸ್ಕೋರ್ ಮತ್ತು ಹೈಫನ್ ಮಾತ್ರ ಇರಬಹುದು.',
  'Password must contain at least 10 characters.': 'ಪಾಸ್‌ವರ್ಡ್ ಕನಿಷ್ಠ 10 ಅಕ್ಷರಗಳಿರಬೇಕು.', 'Password must be 128 characters or fewer.': 'ಪಾಸ್‌ವರ್ಡ್ 128 ಅಕ್ಷರಗಳು ಅಥವಾ ಕಡಿಮೆ ಇರಬೇಕು.',
  'Password must include at least one uppercase letter.': 'ಪಾಸ್‌ವರ್ಡ್‌ನಲ್ಲಿ ಕನಿಷ್ಠ ಒಂದು ದೊಡ್ಡ ಅಕ್ಷರ ಇರಬೇಕು.',
  'Password must include at least one lowercase letter.': 'ಪಾಸ್‌ವರ್ಡ್‌ನಲ್ಲಿ ಕನಿಷ್ಠ ಒಂದು ಸಣ್ಣ ಅಕ್ಷರ ಇರಬೇಕು.',
  'Password must include at least one number.': 'ಪಾಸ್‌ವರ್ಡ್‌ನಲ್ಲಿ ಕನಿಷ್ಠ ಒಂದು ಸಂಖ್ಯೆ ಇರಬೇಕು.',
  'Password must include at least one special character.': 'ಪಾಸ್‌ವರ್ಡ್‌ನಲ್ಲಿ ಕನಿಷ್ಠ ಒಂದು ವಿಶೇಷ ಚಿಹ್ನೆ ಇರಬೇಕು.',
  'Password cannot contain four repeated characters in a row.': 'ಪಾಸ್‌ವರ್ಡ್‌ನಲ್ಲಿ ಒಂದೇ ಅಕ್ಷರ ಸತತ ನಾಲ್ಕು ಬಾರಿ ಇರಬಾರದು.',
  'Registration is restricted to Mosale Hosahalli (MH Halli, 573212).': 'ನೋಂದಣಿ ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ (MH Halli, 573212)ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿದೆ.',
  'Could not confirm this address exists in Mosale Hosahalli (MH Halli, 573212). Please enter a real street, landmark, or village name in MH Halli.': 'ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ (MH Halli, 573212) ವಿಳಾಸ ದೃಢೀಕರಿಸಲಾಗಲಿಲ್ಲ. MH Hallಿಯ ನಿಜವಾದ ರಸ್ತೆ, ಗುರುತು ಅಥವಾ ಗ್ರಾಮದ ಹೆಸರು ನಮೂದಿಸಿ.',
  'This address resolved outside Mosale Hosahalli (MH Halli, 573212). Please enter an address located in MH Halli.': 'ಈ ವಿಳಾಸ ಮೊಸಲೆ ಹೊಸಹಳ್ಳಿ (MH Halli, 573212) ಹೊರಗಿದೆ. MH Hallಿಯ ವಿಳಾಸ ನಮೂದಿಸಿ.',
  'Current password is incorrect.': 'ಪ್ರಸ್ತುತ ಪಾಸ್‌ವರ್ಡ್ ತಪ್ಪಾಗಿದೆ.', 'New password must contain at least 12 characters.': 'ಹೊಸ ಪಾಸ್‌ವರ್ಡ್ ಕನಿಷ್ಠ 12 ಅಕ್ಷರಗಳಿರಬೇಕು.',
  'New password and confirmation do not match.': 'ಹೊಸ ಪಾಸ್‌ವರ್ಡ್ ಮತ್ತು ದೃಢೀಕರಣ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ.',
  'Could not save the new password. Please try again or contact the system administrator.': 'ಹೊಸ ಪಾಸ್‌ವರ್ಡ್ ಉಳಿಸಲಾಗಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ ಅಥವಾ ಸಿಸ್ಟಮ್ ನಿರ್ವಾಹಕರನ್ನು ಸಂಪರ್ಕಿಸಿ.',
  'Administrator password changed successfully.': 'ನಿರ್ವಾಹಕ ಪಾಸ್‌ವರ್ಡ್ ಯಶಸ್ವಿಯಾಗಿ ಬದಲಾಯಿಸಲಾಗಿದೆ.', 'Choose a new collection date.': 'ಹೊಸ ಸಂಗ್ರಹ ದಿನಾಂಕ ಆಯ್ಕೆಮಾಡಿ.',
  'Time must be 80 characters or fewer and the reason 250 characters or fewer.': 'ಸಮಯ 80 ಮತ್ತು ಕಾರಣ 250 ಅಕ್ಷರಗಳಿಗಿಂತ ಹೆಚ್ಚಿರಬಾರದು.',
  'Too many requests. Please wait a minute and try again.': 'ಹೆಚ್ಚು ಕೋರಿಕೆಗಳಾಗಿವೆ. ಒಂದು ನಿಮಿಷ ಕಾಯ್ದು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.',
  'Please enter a question or waste item.': 'ಪ್ರಶ್ನೆ ಅಥವಾ ತ್ಯಾಜ್ಯ ವಸ್ತು ನಮೂದಿಸಿ.', 'Please keep your question under 1000 characters.': 'ಪ್ರಶ್ನೆಯನ್ನು 1000 ಅಕ್ಷರಗಳೊಳಗೆ ಇರಿಸಿ.'
});

const DYNAMIC_UI_TRANSLATORS = {
  hi(text) {
    const strength = text.match(/^Strength: (Very weak|Weak|Fair|Strong|Very strong)$/);
    if (strength) {
      const labels = { 'Very weak': 'बहुत कम', Weak: 'कम', Fair: 'ठीक', Strong: 'मज़बूत', 'Very strong': 'बहुत मज़बूत' };
      return `पासवर्ड मज़बूती: ${labels[strength[1]]}`;
    }
    const matched = text.match(/^Matched waste item: "(.+)"$/);
    if (matched) return `पहचानी गई वस्तु: "${matched[1]}"`;
    const identified = text.match(/^Identified: (.+) \((.+)\)$/);
    if (identified) return `पहचाना गया: ${identified[1]} (${identified[2]})`;
    const count = text.match(/^✅ Successfully synced (\d+) request\(s\) to the cloud!$/);
    if (count) return `✅ ${count[1]} अनुरोध क्लाउड पर सफलतापूर्वक सिंक हुए!`;
    const updates = text.match(/^(\d+) new update\(s\) for your collection requests$/);
    if (updates) return `आपके संग्रह अनुरोधों के लिए ${updates[1]} नए अपडेट`;
    return null;
  },
  kn(text) {
    const strength = text.match(/^Strength: (Very weak|Weak|Fair|Strong|Very strong)$/);
    if (strength) {
      const labels = { 'Very weak': 'ತುಂಬಾ ದುರ್ಬಲ', Weak: 'ದುರ್ಬಲ', Fair: 'ಸಾಧಾರಣ', Strong: 'ಬಲವಾದ', 'Very strong': 'ತುಂಬಾ ಬಲವಾದ' };
      return `ಪಾಸ್‌ವರ್ಡ್ ಬಲ: ${labels[strength[1]]}`;
    }
    const matched = text.match(/^Matched waste item: "(.+)"$/);
    if (matched) return `ಹೊಂದಿದ ತ್ಯಾಜ್ಯ ವಸ್ತು: "${matched[1]}"`;
    const identified = text.match(/^Identified: (.+) \((.+)\)$/);
    if (identified) return `ಗುರುತಿಸಲಾಗಿದೆ: ${identified[1]} (${identified[2]})`;
    const count = text.match(/^✅ Successfully synced (\d+) request\(s\) to the cloud!$/);
    if (count) return `✅ ${count[1]} ಕೋರಿಕೆಗಳು ಕ್ಲೌಡ್‌ಗೆ ಯಶಸ್ವಿಯಾಗಿ ಸಿಂಕ್ ಆಗಿವೆ!`;
    const updates = text.match(/^(\d+) new update\(s\) for your collection requests$/);
    if (updates) return `ನಿಮ್ಮ ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳಿಗೆ ${updates[1]} ಹೊಸ ನವೀಕರಣಗಳು`;
    return null;
  }
};

let currentLanguage = localStorage.getItem('waste_helper_lang') || 'en';
if (!TRANSLATIONS[currentLanguage]) currentLanguage = 'en';

function translateText(value, lang = currentLanguage) {
  const text = String(value ?? '').replace(/\s+/g, ' ').trim();
  if (!text || lang === 'en') return text;
  return TRANSLATIONS[lang]?.[text] || UI_PHRASES[lang]?.[text] || DYNAMIC_UI_TRANSLATORS[lang]?.(text) || text;
}

function t(key, params = {}) {
  const template = TRANSLATIONS[currentLanguage]?.[key] || TRANSLATIONS.en[key] || key;
  return template.replace(/\{(\w+)\}/g, (_, name) => String(params[name] ?? ''));
}

function translateElement(el, lang) {
  const key = el.getAttribute('data-i18n');
  if (key && TRANSLATIONS[lang]?.[key]) {
    const text = TRANSLATIONS[lang][key];
    if (el.matches('input, textarea')) el.placeholder = text;
    else {
      const directText = Array.from(el.childNodes).find((node) => node.nodeType === Node.TEXT_NODE);
      if (el.childElementCount === 0) el.textContent = text;
      else if (directText) directText.nodeValue = text;
      else el.prepend(document.createTextNode(text));
    }
  }

  const attrMap = el.getAttribute('data-i18n-attr');
  if (attrMap) {
    attrMap.split(',').forEach((entry) => {
      const [attribute, attrKey] = entry.split(':').map((part) => part.trim());
      if (attribute && attrKey && TRANSLATIONS[lang]?.[attrKey]) {
        el.setAttribute(attribute, TRANSLATIONS[lang][attrKey]);
      }
    });
  }
}

function translateTextNodes(root, lang) {
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode(node) {
      if (!node.nodeValue.trim() || node.parentElement?.closest('[data-i18n],script,style,noscript,textarea,input,option,[data-user-content]')) {
        return NodeFilter.FILTER_REJECT;
      }
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach((node) => {
    if (node.__i18nOriginal === undefined) node.__i18nOriginal = node.nodeValue;
    node.nodeValue = node.__i18nOriginal;
    const source = node.__i18nOriginal.trim();
    const translated = translateText(source, lang);
    if (translated !== source) node.nodeValue = node.__i18nOriginal.replace(source, translated);
  });
}

function applyTranslations(root = document) {
  root.querySelectorAll?.('[data-i18n], [data-i18n-attr]').forEach((el) => translateElement(el, currentLanguage));
  if (root instanceof Element && root.matches('[data-i18n], [data-i18n-attr]')) translateElement(root, currentLanguage);
  translateTextNodes(root, currentLanguage);
  document.documentElement.lang = currentLanguage;
  document.querySelectorAll('.lang-select').forEach((select) => { select.value = currentLanguage; });
  document.querySelectorAll('.lang-option').forEach((option) => {
    option.classList.toggle('active', option.dataset.lang === currentLanguage);
    option.setAttribute('aria-pressed', String(option.dataset.lang === currentLanguage));
  });
  const titleKey = document.querySelector('title[data-i18n]')?.getAttribute('data-i18n');
  if (titleKey && TRANSLATIONS[currentLanguage]?.[titleKey]) document.title = TRANSLATIONS[currentLanguage][titleKey];
}

function setLanguage(lang) {
  if (!TRANSLATIONS[lang]) return;
  currentLanguage = lang;
  localStorage.setItem('waste_helper_lang', lang);
  applyTranslations();
  window.dispatchEvent(new CustomEvent('languageChanged', { detail: { lang } }));
}

function initializeResponsiveNavigation() {
  const primaryPaths = new Set(['/', '/awareness', '/classification', '/schedules', '/request']);

  document.querySelectorAll('nav.main-nav').forEach((nav, index) => {
    let content = nav.querySelector('.main-nav-content');
    let toggle = nav.querySelector('.nav-toggle');

    if (!content) {
      const links = Array.from(nav.querySelectorAll(':scope > a'));
      const languageSwitch = document.querySelector('.app-header .lang-switcher');
      content = document.createElement('div');
      content.className = 'main-nav-content';
      content.id = `primary-nav-content-${index + 1}`;

      const primary = document.createElement('div');
      primary.className = 'nav-links nav-links-primary';
      const account = document.createElement('div');
      account.className = 'nav-links nav-links-account';

      links.forEach((link) => {
        const path = new URL(link.href, window.location.origin).pathname;
        (primaryPaths.has(path) ? primary : account).appendChild(link);
      });
      if (languageSwitch) account.appendChild(languageSwitch);
      content.append(primary, account);
      nav.replaceChildren(content);

      toggle = document.createElement('button');
      toggle.type = 'button';
      toggle.className = 'nav-toggle';
      toggle.setAttribute('aria-label', t('nav_menu_open'));
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-controls', content.id);
      toggle.innerHTML = '<span></span><span></span><span></span>';
      nav.prepend(toggle);
    } else if (!toggle) {
      return;
    }

    if (toggle.dataset.menuReady === 'true') return;
    toggle.dataset.menuReady = 'true';
    toggle.addEventListener('click', () => {
      const isOpen = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(isOpen));
      toggle.setAttribute('aria-label', isOpen ? t('nav_menu_close') : t('nav_menu_open'));
    });

    nav.querySelectorAll('.main-nav-content a').forEach((link) => {
      link.addEventListener('click', () => {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', t('nav_menu_open'));
      });
    });

    nav.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && nav.classList.contains('is-open')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', t('nav_menu_open'));
        toggle.focus();
      }
    });
  });
}

function initializeLanguageSelector() {
  document.querySelectorAll('.lang-select').forEach((select) => {
    if (select.dataset.languageReady) return;
    select.dataset.languageReady = 'true';
    select.addEventListener('change', () => setLanguage(select.value));
  });
}

window.t = t;
window.translateText = translateText;
window.getCurrentLanguage = () => currentLanguage;

document.addEventListener('DOMContentLoaded', () => {
  initializeResponsiveNavigation();
  initializeLanguageSelector();
  setLanguage(currentLanguage);
  const observer = new MutationObserver((records) => {
    records.forEach((record) => record.addedNodes.forEach((node) => {
      if (node.nodeType === Node.ELEMENT_NODE) applyTranslations(node);
      else if (node.nodeType === Node.TEXT_NODE && node.parentElement && !node.parentElement.closest('script,style,[data-user-content]')) {
        if (node.__i18nOriginal === undefined) node.__i18nOriginal = node.nodeValue;
        const source = node.nodeValue.trim();
        const translated = translateText(source);
        if (source && translated !== source) node.nodeValue = node.__i18nOriginal.replace(source, translated);
      }
    }));
  });
  observer.observe(document.body, { childList: true, subtree: true });
});
