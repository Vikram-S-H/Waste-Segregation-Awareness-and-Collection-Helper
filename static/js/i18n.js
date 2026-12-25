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
    
    footer_text: "Waste Segregation Awareness and Community Collection Helper",
    notif_confirmed: 'Confirmed', notif_mobile: 'Mobile', notif_new_updates: '{count} new update(s) for your collection requests',
    notif_postponed: 'Postponed', notif_schedule_update: 'Schedule update', notif_sms_alert: 'SMS alert',
    notif_sms_delivered: 'SMS delivered to {recipient}', notif_heading: 'Pickup Status & Notifications',
    notif_view_dashboard: 'View Dashboard', notif_ack_close: 'Acknowledge & Close'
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
    
    footer_text: "कचरा पृथक्करण जागरूकता एवं सामुदायिक संग्रह सहायक",
    notif_confirmed: 'पुष्ट', notif_mobile: 'मोबाइल', notif_new_updates: '{count} नई सूचना',
    notif_postponed: 'स्थगित', notif_schedule_update: 'समय-सारणी अपडेट', notif_sms_alert: 'SMS सूचना',
    notif_sms_delivered: '{recipient} को SMS भेजा गया', notif_heading: 'पिकअप स्थिति और सूचनाएँ',
    notif_view_dashboard: 'डैशबोर्ड देखें', notif_ack_close: 'स्वीकार करें और बंद करें'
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
    
    footer_text: "ತ್ಯಾಜ್ಯ ವಿಂಗಡಣೆ ಜಾಗೃತಿ ಮತ್ತು ಸಮುದಾಯ ಸಂಗ್ರಹಣಾ ಸಹಾಯಕ",
    notif_confirmed: 'ದೃಢೀಕೃತ', notif_mobile: 'ಮೊಬೈಲ್', notif_new_updates: '{count} ಹೊಸ ನವೀಕರಣಗಳು',
    notif_postponed: 'ಮುಂದೂಡಲಾಗಿದೆ', notif_schedule_update: 'ವೇಳಾಪಟ್ಟಿ ನವೀಕರಣ', notif_sms_alert: 'SMS ಸೂಚನೆ',
    notif_sms_delivered: '{recipient}ಗೆ SMS ವಿತರಿಸಲಾಗಿದೆ', notif_heading: 'ಪಿಕಪ್ ಸ್ಥಿತಿ ಮತ್ತು ಸೂಚನೆಗಳು',
    notif_view_dashboard: 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ನೋಡಿ', notif_ack_close: 'ಒಪ್ಪಿ ಮತ್ತು ಮುಚ್ಚಿ'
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
  }
};

Object.assign(TRANSLATIONS.kn, { language_select_aria: 'ಭಾಷೆ ಆಯ್ಕೆಮಾಡಿ' });
Object.assign(TRANSLATIONS.en, { notif_confirmed:'Confirmed',notif_mobile:'Mobile',notif_new_updates:'{count} new update(s)',notif_postponed:'Postponed',notif_schedule_update:'Schedule update',notif_sms_alert:'SMS alert',notif_sms_delivered:'SMS delivered to {recipient}',notif_heading:'Pickup Status & Notifications',notif_view_dashboard:'View Dashboard',notif_ack_close:'Acknowledge & Close' });
Object.assign(TRANSLATIONS.hi, { notif_confirmed:'पुष्ट',notif_mobile:'मोबाइल',notif_new_updates:'{count} नई सूचना',notif_postponed:'स्थगित',notif_schedule_update:'समय-सारणी अपडेट',notif_sms_alert:'SMS सूचना',notif_sms_delivered:'{recipient} को SMS भेजा गया',notif_heading:'पिकअप स्थिति और सूचनाएँ',notif_view_dashboard:'डैशबोर्ड देखें',notif_ack_close:'स्वीकार करें और बंद करें' });
Object.assign(TRANSLATIONS.kn, { notif_confirmed:'ದೃಢೀಕೃತ',notif_mobile:'ಮೊಬೈಲ್',notif_new_updates:'{count} ಹೊಸ ನವೀಕರಣಗಳು',notif_postponed:'ಮುಂದೂಡಲಾಗಿದೆ',notif_schedule_update:'ವೇಳಾಪಟ್ಟಿ ನವೀಕರಣ',notif_sms_alert:'SMS ಸೂಚನೆ',notif_sms_delivered:'{recipient}ಗೆ SMS ವಿತರಿಸಲಾಗಿದೆ',notif_heading:'ಪಿಕಪ್ ಸ್ಥಿತಿ ಮತ್ತು ಸೂಚನೆಗಳು',notif_view_dashboard:'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ನೋಡಿ',notif_ack_close:'ಒಪ್ಪಿ ಮತ್ತು ಮುಚ್ಚಿ' });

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
    'Address': 'पता', 'Location': 'स्थान', 'Pickup Date': 'संग्रह तिथि', 'Notes': 'टिप्पणियाँ', 'Sync Source': 'सिंक ಮೂಲ',
    'Status & Actions': 'स्थिति और कार्य', 'Approve Request': 'अनुरोध स्वीकृत करें', 'Postpone': 'स्थगित करें',
    'Pending': 'लंबित', 'Approved': 'स्वीकृत', 'Completed': 'पूर्ण', 'Postponed': 'स्थಗित',
    'No collection requests submitted yet.': 'अभी तक कोई संग्रह अनुरोध नहीं।', 'Cancel': 'रद्द करें',
    'Search resident, phone, or address...': 'निवासी, फ़ोन या पता खोजें...', 'Offline Buffer': 'ऑफ़लाइन बफर',
    'Direct Cloud': 'सीधा क्लाउड', 'Registered Address': 'पंजीकृत पता', 'Resident Details (Verified Account)': 'निवासी विवरण (सत्यापित खाता)',
    'Pickup Location': 'पिकअप ಸ್ಥಳ', 'Preferred Collection Date': 'ಪಸಂದೀದಾ ಸಂಗ್ರಹಣಾ ದಿನಾಂಕ',
    'Special Instructions / Notes': 'ವಿಶೇಷ ಸೂಚನೆಗಳು / ಟಿಪ್ಪಣಿಗಳು', 'Confirm Password': 'ಪಾಸ್ವರ್ಡ್ ಖಚಿತಪಡಿಸಿ',
    'Update Contact Details': 'ಸಂಪರ್ಕ ವಿವರಗಳನ್ನು ನವೀಕರಿಸಿ', 'Save Changes': 'ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಿ', 'More Options': 'ಇನ್ನಷ್ಟು ಆಯ್ಕೆಗಳು',
    'Platform Notifications': 'ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ ಸೂಚನೆಗಳು', 'My Collection Requests': 'ನನ್ನ ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳು', 'Mark All Read': 'ಎಲ್ಲವನ್ನೂ ಓದಿದಂತೆ ಗುರುತಿಸಿ',
    'Welcome,': 'ಸ್ವಾಗತ है,', 'Already registered?': 'पहले से पंजीकृत हैं?', "Don't have an account?": 'खाता नहीं है?',
    '← Back to Home': '← मुखपृष्ठ पर लौटें', 'Please select a waste type first.': 'कृपया पहले कचरे का प्रकार चुनें।',
    'Quick Picks:': 'त्वरित विकल्प:', 'Please enter an item name.': 'कचरे की वस्तु का नाम दर्ज करें.',
    'Identify & Classify': 'पहचानें और वर्गीकृत करें', 'Disposal Instructions:': 'निपटान निर्देश:', 'Standard Pickup Day:': 'सामान्य संग्रह दिन:',
    'Search Items': 'वस्तुएँ खोजें', 'Open menu': 'मेनू खोलें', 'Close menu': 'मेनू बंद करें', 'Online': 'ऑनलाइन', 'Offline': 'ऑफ़लाइन',
    'Interactive Waste Segregation Guide': 'इंटरैक्टिव कचरा पृथक्करण मार्गदर्शिका',
    'Select a waste stream to inspect bin rules, accepted materials, and municipal pickup windows.': 'ಡಿಬ್ಬೆ ಕಾನೂನುಗಳು, ಸ್ವೀಕೃತ ವಸ್ತುಗಳು ಮತ್ತು ನಗರಸಭಾ ಪಿಕಪ್ ಕಿಟಕಿಗಳು ಪರಿಶೀಲಿಸಲು ತ್ಯಾಜ್ಯ ಹರಿವಿನ ಪ್ರಕಾರ ಆಯ್ಕೆ ಮಾಡಿ.',
    'Full Waste Item Classifier →': 'ಪೂರ್ಣ ತ್ಯಾಜ್ಯ ಐಟಂ ವರ್ಗೀಕರಣ →', 'How Collection Requests Work': 'ಸಂಗ್ರಹಣಾ ವಿನಂತಿಗಳು ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ',
    'End-to-end verified doorstep pickup designed for reliability and zero landfill contamination.': 'ವಿಶ್ವಸನೀಯತೆ ಮತ್ತು ಲ್ಯಾಂಡ್‌ಫಿಲ್ ಮಾಲಿನ್ಯವನ್ನು ಶೂನ್ಯಕ್ಕೆ ತಲುಪಿಸಲು ಅಂತಿಮವಾಗಿ ಪರಿಶೀಲಿತ ಮನೆ ಬಾಗಿಲು ಪಿಕಪ್',
  },
  kn: {
    'Home':'ಮುಖಪುಟ','Awareness':'ಜಾಗೃತಿ','Classification':'ವಿಂಗಡಣೆ','Schedules':'ವೇಳಾಪಟ್ಟಿ','Request Collection':'ಸಂಗ್ರಹ ಕೋರಿಕೆ','Login':'ಲಾಗಿನ್','Register':'ನೋಂದಣಿ','My Dashboard':'ನನ್ನ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್','Logout':'ಲಾಗ್‌ಔಟ್',
    'Interactive Waste Segregation Guide':'ಸಂವಾದಾತ್ಮಕ ತ್ಯಾಜ್ಯ ವಿಂಗಡಣೆ ಮಾರ್ಗದರ್ಶಿ','How Collection Requests Work':'ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತವೆ','Language':'ಭಾಷೆ','Choose language':'ಭಾಷೆ ಆಯ್ಕೆಮಾಡಿ','Open menu':'ಮೆನು ತೆರೆಯಿರಿ','Close menu':'ಮೆನು ಮುಚ್ಚಿರಿ','Online':'ಆನ್‌ಲೈನ್','Offline':'ಆಫ್‌ಲೈನ್','Cancel':'ರದ್ದುಮಾಡಿ','Pending':'ಬಾಕಿ','Approved':'ಅನುಮೋದಿತ','Completed':'ಪೂರ್ಣಗೊಂಡಿದೆ','Postponed':'ಮುಂದೂಡಲಾಗಿದೆ',
    'Search resident, phone, or address...':'ನಿವಾಸಿ, ಫೋನ್ ಅಥವಾ ವಿಳಾಸ ಹುಡುಕಿ...','Resident':'ನಿವಾಸಿ','Contact':'ಸಂಪರ್ಕ','Waste Stream':'ತ್ಯಾಜ್ಯ ವಿಧ','Address':'ವಿಳಾಸ','Location':'ಸ್ಥಳ','Pickup Date':'ಸಂಗ್ರಹ ದಿನಾಂಕ','Notes':'ಟಿಪ್ಪಣಿಗಳು','Sync Source':'ಸಿಂಕ್ ಮೂಲ','Status & Actions':'ಸ್ಥಿತಿ ಮತ್ತು ಕ್ರಮಗಳು','Approve Request':'ಕೋರಿಕೆ ಅನುಮೋದಿಸಿ','Postpone':'ಮುಂದೂಡಿ','Platform Notifications':'ವೇದಿಕೆ ಸೂಚನೆಗಳು','My Collection Requests':'ನನ್ನ ಸಂಗ್ರಹ ಕೋರಿಕೆಗಳು','Mark All Read':'ಎಲ್ಲವನ್ನೂ ಓದಿದಂತೆ ಗುರುತಿಸಿ','Welcome,':'ಸ್ವಾಗತ,','More Options':'ಇನ್ನಷ್ಟು ಆಯ್ಕೆಗಳು','Registered Address':'ನೋಂದಾಯಿತ ವಿಳಾಸ','Pickup Location':'ಸಂಗ್ರಹ ಸ್ಥಳ','Preferred Collection Date':'ಆದ್ಯತೆಯ ಸಂಗ್ರಹ ದಿನಾಂಕ','Special Instructions / Notes':'ಹೆಚ್ಚುವರಿ ಸೂಚನೆಗಳು / ಟಿಪ್ಪಣಿಗಳು','Search Items':'ವಸ್ತುಗಳನ್ನು ಹುಡುಕಿ','Identify & Classify':'ಗುರುತಿಸಿ ಮತ್ತು ವಿಂಗಡಿಸಿ','Disposal Instructions:':'ವಿಲೇವಾರಿ ಸೂಚನೆಗಳು','Standard Pickup Day:':'ಸಾಮಾನ್ಯ ಸಂಗ್ರಹ ದಿನ','Please enter an item name.':'ಕಸದ ವಸ್ತುವಿನ ಹೆಸರನ್ನು ನಮೂದಿಸಿ.', 'Already registered?':'ಈಗಾಗಲೇ ನೋಂದಾಯಿತವೇ?', "Don't have an account?":'ಖಾತೆ ಇಲ್ಲವೇ?', '← Back to Home':'← ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ'
  }
};

let currentLanguage = localStorage.getItem('waste_helper_lang') || 'en';
if (!TRANSLATIONS[currentLanguage]) currentLanguage = 'en';

function translateText(value, lang = currentLanguage) {
  const text = String(value ?? '').replace(/\s+/g, ' ').trim();
  if (!text || lang === 'en') return text;
  return TRANSLATIONS[lang]?.[text] || UI_PHRASES[lang]?.[text] || text;
}

function t(key, params = {}) {
    const template =
        TRANSLATIONS[currentLanguage]?.[key] ||
        EXTRA_TRANSLATIONS[currentLanguage]?.[key] ||
        TRANSLATIONS.en?.[key] ||
        EXTRA_TRANSLATIONS.en?.[key] ||
        key;

    return String(template).replace(/\{(\w+)\}/g, (match, name) => {
        return params[name] !== undefined && params[name] !== null
            ? String(params[name])
            : match;
    });
}

function translateElement(el, lang) {
  const key = el.getAttribute('data-i18n');
  if (key && TRANSLATIONS[lang]?.[key]) {
    const text = TRANSLATIONS[lang][key];
    if (el.matches('input, textarea')) el.placeholder = text;
    else if (el.childElementCount === 0) el.textContent = text;
  }
  const attrMap = el.getAttribute('data-i18n-attr');
  if (attrMap) attrMap.split(',').forEach((entry) => {
    const [attribute, attrKey] = entry.split(':').map((part) => part.trim());
    if (attribute && attrKey && TRANSLATIONS[lang]?.[attrKey]) el.setAttribute(attribute, TRANSLATIONS[lang][attrKey]);
  });
}

function applyTranslations(root = document) {
  root.querySelectorAll?.('[data-i18n], [data-i18n-attr]').forEach((el) => translateElement(el, currentLanguage));
  document.documentElement.lang = currentLanguage;
  document.querySelectorAll('.lang-select').forEach((select) => { select.value = currentLanguage; });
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
  document.querySelectorAll('nav.main-nav').forEach((nav) => {
    const content = nav.querySelector('.main-nav-content');
    const toggle = nav.querySelector('.nav-toggle');
    if (!content || !toggle || toggle.dataset.menuReady === 'true') return;
    toggle.dataset.menuReady = 'true';
    toggle.addEventListener('click', () => {
      const isOpen = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(isOpen));
      toggle.setAttribute('aria-label', isOpen ? t('nav_menu_close') : t('nav_menu_open'));
    });
    nav.querySelectorAll('.main-nav-content a').forEach((link) => link.addEventListener('click', () => {
      nav.classList.remove('is-open'); toggle.setAttribute('aria-expanded','false'); toggle.setAttribute('aria-label',t('nav_menu_open'));
    }));
  });
}

function initializeLanguageSelector() {
  document.querySelectorAll('.lang-select').forEach((select) => {
    if (select.dataset.languageReady) return;
    select.dataset.languageReady = 'true';
    select.value = currentLanguage;
    select.addEventListener('change', () => setLanguage(select.value));
  });
}

window.t = t;
window.setLanguage = setLanguage;
window.applyTranslations = applyTranslations;

document.addEventListener('DOMContentLoaded', () => {
  applyTranslations();
  initializeResponsiveNavigation();
  initializeLanguageSelector();
});