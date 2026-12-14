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
    
    // AI Assistant
    ai_title: "EcoBot Waste Assistant",
    ai_subtitle: "Ask any waste question or get instant disposal guidance",
    ai_placeholder: "Ask EcoBot anything...",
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
    
    // AI Assistant
    ai_title: "इकोबॉट AI सहायक",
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
    
    // AI Assistant
    ai_title: "ಇಕೋಬಾಟ್ AI ಸಹಾಯಕ",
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

let currentLanguage = localStorage.getItem('waste_helper_lang') || 'en';

function setLanguage(lang) {
  if (!TRANSLATIONS[lang]) return;
  currentLanguage = lang;
  localStorage.setItem('waste_helper_lang', lang);

  // Update all elements with data-i18n
  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const key = el.getAttribute('data-i18n');
    if (TRANSLATIONS[lang][key]) {
      if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
        el.placeholder = TRANSLATIONS[lang][key];
      } else {
        el.textContent = TRANSLATIONS[lang][key];
      }
    }
  });

  // Update language switcher active states
  document.querySelectorAll('.lang-btn').forEach((btn) => {
    if (btn.getAttribute('data-lang') === lang) {
      btn.classList.add('active');
    } else {
      btn.classList.remove('active');
    }
  });

  // Dispatch custom event for widgets
  window.dispatchEvent(new CustomEvent('languageChanged', { detail: { lang } }));
}

document.addEventListener('DOMContentLoaded', () => {
  setLanguage(currentLanguage);
});
