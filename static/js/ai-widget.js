// Interactive AI Waste Assistant Widget (EcoBot)

class EcoBotWidget {
  constructor() {
    this.isOpen = false;
    this.messages = [];
    this.currentLang = localStorage.getItem('waste_helper_lang') || 'en';
    this.init();
  }

  init() {
    const start = () => {
      this.renderWidget();
      this.attachEvents();
    };
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', start);
    } else {
      start();
    }

    window.addEventListener('languageChanged', (e) => {
      this.currentLang = e.detail.lang;
      this.updateWelcomeMessage();
    });
  }

  renderWidget() {
    // Avoid duplicates
    if (document.getElementById('ecobot-container')) return;

    const wrapper = document.createElement('div');
    wrapper.id = 'ecobot-container';
    wrapper.innerHTML = `
      <!-- Floating Trigger Button -->
      <button id="ecobot-fab" class="ecobot-fab" title="Ask Waste Management Expert" aria-label="Open Waste Expert Assistant">
        <span class="ecobot-fab-icon">🤖</span>
        <span class="ecobot-fab-label">AI Helper</span>
      </button>

      <!-- Chat Modal Window -->
      <div id="ecobot-window" class="ecobot-window">
        <div class="ecobot-header">
          <div class="ecobot-title-group">
            <span class="ecobot-avatar">🌱</span>
            <div>
              <h4 id="ecobot-title">Waste Management Expert</h4>
              <span id="ecobot-status-text" class="ecobot-status">Interactive expert • English / Hindi / Kannada</span>
            </div>
          </div>
          <div class="ecobot-header-actions">
            <button id="ecobot-clear" class="ecobot-clear-btn" title="Start a new chat" aria-label="Start new chat">＋</button>
            <button id="ecobot-close" class="ecobot-close-btn" aria-label="Close Chat">✕</button>
          </div>
        </div>

        <!-- Quick Question Chips -->
        <div class="ecobot-chips">
          <button class="ecobot-chip" data-q="Computer">💻 Computer</button>
          <button class="ecobot-chip" data-q="How to dispose batteries?">🔋 Batteries</button>
          <button class="ecobot-chip" data-q="When is dry waste collected?">📅 Schedule</button>
          <button class="ecobot-chip" data-q="Can thermocol be recycled?">📦 Thermocol</button>
          <button class="ecobot-chip" data-q="How does offline sync work?">⚡ Offline sync</button>
        </div>
        <div id="ecobot-followups" class="ecobot-followups" aria-label="Suggested follow-up questions"></div>

        <!-- Messages Area -->
        <div id="ecobot-messages" class="ecobot-messages"></div>

        <!-- Input Area -->
        <form id="ecobot-form" class="ecobot-input-area">
          <textarea type="text" id="ecobot-input" rows="1" placeholder="Ask about an item or collection schedule…" autocomplete="off" required></textarea>
          <button type="button" id="ecobot-mic" class="ecobot-mic-btn" title="Speak question" aria-label="Voice input">🎙️</button>
          <button type="submit" id="ecobot-send" aria-label="Send message">➤</button>
        </form>
      </div>
    `;

    document.body.appendChild(wrapper);
    this.updateWelcomeMessage();
  }

  attachEvents() {
    const fab = document.getElementById('ecobot-fab');
    const closeBtn = document.getElementById('ecobot-close');
    const clearBtn = document.getElementById('ecobot-clear');
    const form = document.getElementById('ecobot-form');
    const chips = document.querySelectorAll('.ecobot-chip');
    const micBtn = document.getElementById('ecobot-mic');
    const input = document.getElementById('ecobot-input');

    fab.addEventListener('click', () => this.toggleChat());
    closeBtn.addEventListener('click', () => this.toggleChat(false));
    clearBtn.addEventListener('click', () => {
      this.messages = [];
      document.getElementById('ecobot-messages').innerHTML = '';
      this.renderFollowups([]);
      this.updateWelcomeMessage();
      input.focus();
    });

    if (micBtn) {
      micBtn.addEventListener('click', () => this.startVoiceInput());
    }

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const inputEl = document.getElementById('ecobot-input');
      const text = inputEl.value.trim();
      if (text) {
        this.sendMessage(text);
        inputEl.value = '';
        inputEl.style.height = 'auto';
      }
    });

    input.addEventListener('input', () => {
      input.style.height = 'auto';
      input.style.height = Math.min(input.scrollHeight, 96) + 'px';
    });

    input.addEventListener('keydown', (event) => {
      if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        form.requestSubmit();
      }
    });

    chips.forEach(chip => {
      chip.addEventListener('click', () => {
        const query = chip.getAttribute('data-q');
        this.sendMessage(query);
      });
    });
  }

  startVoiceInput() {
    const micBtn = document.getElementById('ecobot-mic');
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
      alert("Voice speech recognition is not supported in this browser. You can type your question!");
      return;
    }

    const recognition = new SpeechRecognition();
    const langCodes = { en: 'en-IN', hi: 'hi-IN', kn: 'kn-IN' };
    recognition.lang = langCodes[this.currentLang] || 'en-IN';
    recognition.interimResults = false;

    micBtn.classList.add('listening');
    micBtn.textContent = '🔴';

    recognition.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      if (transcript) {
        document.getElementById('ecobot-input').value = transcript;
        this.sendMessage(transcript);
        document.getElementById('ecobot-input').value = '';
      }
    };

    recognition.onerror = () => {
      micBtn.classList.remove('listening');
      micBtn.textContent = '🎙️';
    };

    recognition.onend = () => {
      micBtn.classList.remove('listening');
      micBtn.textContent = '🎙️';
    };

    recognition.start();
  }

  toggleChat(forceState = null) {
    this.isOpen = forceState !== null ? forceState : !this.isOpen;
    const win = document.getElementById('ecobot-window');
    if (this.isOpen) {
      win.classList.add('active');
      document.getElementById('ecobot-input').focus();
    } else {
      win.classList.remove('active');
    }
  }

  updateWelcomeMessage() {
    const messagesContainer = document.getElementById('ecobot-messages');
    const title = document.getElementById('ecobot-title');
    const status = document.getElementById('ecobot-status-text');

    const copy = {
      en: {
        title: 'Waste Management Expert',
        status: 'Smart expert • English • Kannada • Voice',
        welcome: 'Hello! I am your waste-management expert. Ask me an item name, a disposal problem, collection schedule, segregation question, or upload context. I can explain preparation, safety, reuse, recycling and the correct bin.',
        chips: [
          ['♻️ Segregate', 'How do I segregate household waste?'],
          ['🔋 Batteries', 'Where should I dispose of batteries?'],
          ['🌱 Wet Waste', 'What is wet waste?'],
          ['💻 E-Waste', 'What happens to e-waste?'],
          ['📅 Schedule', 'When is my collection scheduled?'],
          ['🚛 Request', 'How do I request waste collection?']
        ],
      },
      hi: {
        title: 'कचरा प्रबंधन विशेषज्ञ',
        status: 'विशेषज्ञ मार्गदर्शन • हिंदी',
        welcome: 'नमस्ते! मैं आपका कचरा प्रबंधन विशेषज्ञ हूँ। वस्तु, विलेवारी समस्या, संग्रह समय या वेस्ट-सेग्रिगेशन के बारे में पूछें। मैं तैयारी, सुरक्षा, पुनः उपयोग, रीसाइक्लिंग और सही डिब्बा बता सकता हूँ।',
        chips: [['💻 कंप्यूटर', 'Computer'], ['🔋 बैटरी', 'बैटरी का निपटान कैसे करें?'], ['📅 समय', 'सूखा कचरा कब लिया जाता है?'], ['♻️ तैयारी', 'प्लास्टिक बोतल कैसे तैयार करें?']],
      },
      kn: {
        title: 'ತ್ಯಾಜ್ಯ ನಿರ್ವಹಣಾ ತಜ್ಞ',
        status: 'ತಜ್ಞರ ಮಾರ್ಗದರ್ಶನ • ಕನ್ನಡ',
        welcome: 'ನಮಸ್ಕಾರ! ನಾನು ನಿಮ್ಮ ತ್ಯಾಜ್ಯ ನಿರ್ವಹಣಾ ತಜ್ಞ. ವಸ್ತು, ವಿಲೇವಾರಿ, ಸಂಗ್ರಹದ ದಿನಾಂಕ, ವಿಂಗಡಣೆ ಅಥವಾ ಸುರಕ್ಷತಾ ಬಗ್ಗೆ ಕೇಳಿ. ನಿಖರವಾದ ತಯಾರಿ ವಿಧಾನ, ಸುರಕ್ಷತೆ, ಮರುಬಳಕೆ ಮತ್ತು ಸರಿಯಾದ ಕಸದ ಬುಟ್ಟಿಯನ್ನು ವಿವರಿಸುತ್ತೇನೆ.',
        chips: [['💻 ಕಂಪ್ಯೂಟರ್', 'Computer'], ['🔋 ಬ್ಯಾಟರಿ', 'ಬ್ಯಾಟರಿಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ವಿಲೇವಾರಿ ಮಾಡುವುದು ಹೇಗೆ?'], ['📅 ವೇಳಾಪಟ್ಟಿ', 'ಒಣ ಕಸ ಯಾವ ದಿನ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ?'], ['♻️ ತಯಾರಿ', 'ಪ್ಲಾಸ್ಟಿಕ್ ಬಾಟಲ್‌ಗಳನ್ನು ಹೇಗೆ ತಯಾರಿಸುವುದು?']],
      },
    };
    const lang = copy[this.currentLang] ? this.currentLang : 'en';

    if (title) title.textContent = copy[lang].title;
    if (status) status.textContent = copy[lang].status;

    const chipContainer = document.querySelector('.ecobot-chips');
    if (chipContainer) {
      chipContainer.innerHTML = copy[lang].chips
        .map(([label, question]) => `<button class="ecobot-chip" data-q="${this.escapeHtml(question)}">${this.escapeHtml(label)}</button>`)
        .join('');
      chipContainer.querySelectorAll('.ecobot-chip').forEach(chip => {
        chip.addEventListener('click', () => this.sendMessage(chip.getAttribute('data-q')));
      });
    }

    if (!messagesContainer || this.messages.length > 0) return;
    this.addMessage(copy[lang].welcome, 'bot', lang === 'kn' ? 'ಕನ್ನಡ ತಜ್ಞ EcoBot' : (lang === 'hi' ? 'हिंदी विशेषज्ञ EcoBot' : 'Waste Expert EcoBot'));
  }

  renderFollowups(suggestions = []) {
    const container = document.getElementById('ecobot-followups');
    if (!container) return;
    container.innerHTML = '';
    (suggestions || []).slice(0, 3).forEach(text => {
      const button = document.createElement('button');
      button.className = 'ecobot-followup';
      button.textContent = text;
      button.addEventListener('click', () => this.sendMessage(text));
      container.appendChild(button);
    });
  }

  escapeHtml(text) {
    return String(text)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;');
  }

  addMessage(text, sender = 'bot', source = 'AI') {
    const container = document.getElementById('ecobot-messages');
    if (!container) return;

    const msgEl = document.createElement('div');
    msgEl.className = `ecobot-msg ${sender}`;

    // Escape HTML first, then render markdown-like bold, italic, and linebreaks safely
    const formatted = this.escapeHtml(text)
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/\n/g, '<br>');

    msgEl.innerHTML = `
      <div class="ecobot-bubble">
        ${formatted}
        ${sender === 'bot' ? `<span class="ecobot-msg-source">${this.escapeHtml(source)}</span>` : ''}
      </div>
    `;

    container.appendChild(msgEl);
    container.scrollTop = container.scrollHeight;
    this.messages.push({ text, sender });
  }

  async sendMessage(userText) {
    const priorHistory = this.messages.slice(-8).map((m) => ({
      role: m.sender === 'user' ? 'user' : 'assistant',
      text: m.text
    }));
    this.addMessage(userText, 'user');

    // Show typing indicator
    const typingId = 'ecobot-typing-' + Date.now();
    const container = document.getElementById('ecobot-messages');
    const typingEl = document.createElement('div');
    typingEl.id = typingId;
    typingEl.className = 'ecobot-msg bot';
    typingEl.innerHTML = `<div class="ecobot-bubble typing">${this.currentLang === 'kn' ? 'ತಜ್ಞರು ವಿಶ್ಲೇಷಿಸುತ್ತಿದ್ದಾರೆ' : (this.currentLang === 'hi' ? 'विशेषज्ञ विश्लेषण कर रहे हैं' : 'Expert analysis')}<span>.</span><span>.</span><span>.</span></div>`;
    container.appendChild(typingEl);
    container.scrollTop = container.scrollHeight;

    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: userText,
          language: this.currentLang,
          history: priorHistory
        })
      });

      typingEl.remove();

      if (response.ok) {
        const data = await response.json();
        this.addMessage(data.reply, 'bot', data.provider || 'EcoBot AI');
        this.renderFollowups(data.suggestions || []);
      } else {
        this.addMessage(this.getLocalOfflineReply(userText), 'bot', 'EcoBot (Offline Engine)');
        this.renderFollowups(this.currentLang === 'kn'
          ? ['ಇದನ್ನು ಹೇಗೆ ಬೇರ್ಪಡಿಸುವುದು?', 'ಸಂಗ್ರಹಣೆ ದಿನ ಯಾವುದು?', 'ಸುರಕ್ಷಿತ ಪ್ಯಾಕಿಂಗ್?']
          : (this.currentLang === 'hi' ? ['इसे अलग कैसे करें?', 'संग्रह का दिन?', 'सुरक्षित पैकिंग?'] : ['How should I separate it?', 'When is collection day?', 'How do I pack it safely?']));
      }
    } catch (err) {
      typingEl.remove();
      // True offline fallback when network is disconnected
      this.addMessage(this.getLocalOfflineReply(userText), 'bot', 'EcoBot (Offline Expert Engine)');
      this.renderFollowups(this.currentLang === 'kn'
        ? ['ಇದನ್ನು ಹೇಗೆ ಬೇರ್ಪಡಿಸುವುದು?', 'ಸಂಗ್ರಹಣೆ ದಿನ ಯಾವುದು?', 'ಸುರಕ್ಷಿತ ಪ್ಯಾಕಿಂಗ್?']
        : (this.currentLang === 'hi' ? ['इसे अलग कैसे करें?', 'संग्रह का दिन?', 'सुरक्षित पैकिंग?'] : ['How should I separate it?', 'When is collection day?', 'How do I pack it safely?']));
    }
  }

  classifyOffline(query) {
    const q = (query || '').toLowerCase().trim();
    const rules = [
      {
        icon: '💻',
        badge: 'cat-haz',
        category: 'Hazardous Waste (E-Waste)',
        days: 'Thursday (10:00 AM - 12:00 PM)',
        instructions: 'Do NOT throw in regular wet or dry bins. Back up and wipe personal data if applicable, keep components intact without smashing screens/batteries, and hand over to authorized e-waste / hazardous collectors on Thursdays.',
        keywords: [
          'computer', 'desktop', 'laptop', 'pc', 'macbook', 'chromebook', 'tablet', 'ipad',
          'monitor', 'cpu', 'motherboard', 'gpu', 'ram', 'hard drive', 'hdd', 'ssd',
          'pendrive', 'usb', 'keyboard', 'keypad', 'mouse', 'printer', 'scanner', 'router',
          'modem', 'tv', 'television', 'mobile', 'phone', 'smartphone', 'iphone', 'android',
          'charger', 'adapter', 'cable', 'wire', 'power bank', 'ups', 'inverter', 'headphone',
          'headphones', 'earphone', 'earbuds', 'speaker', 'camera', 'projector', 'drone',
          'fridge', 'refrigerator', 'microwave', 'washing machine', 'ac', 'air conditioner',
          'mixer', 'grinder', 'blender', 'toaster', 'kettle', 'iron', 'fan', 'heater',
          'vacuum', 'solar panel', 'e-waste', 'ewaste', 'electronic', 'electronics', 'gadget'
        ]
      },
      {
        icon: '🔋',
        badge: 'cat-haz',
        category: 'Hazardous Waste (Batteries)',
        days: 'Thursday (10:00 AM - 12:00 PM)',
        instructions: 'Tape exposed metal terminals to prevent short-circuits. Never crush or mix into household trash; hand over on Thursdays to authorized hazardous recyclers.',
        keywords: ['battery', 'batteries', 'lithium', 'li-ion', 'cell', 'power cell', 'duracell']
      },
      {
        icon: '💡',
        badge: 'cat-haz',
        category: 'Hazardous Waste (Bulbs & Mercury)',
        days: 'Thursday (10:00 AM - 12:00 PM)',
        instructions: 'Handle carefully without breaking (CFLs, tube lights, and thermometers contain toxic mercury). Wrap in cardboard sleeve and hand over on Thursdays.',
        keywords: ['bulb', 'bulbs', 'cfl', 'tube light', 'tubelight', 'fluorescent', 'led bulb', 'thermometer', 'mercury']
      },
      {
        icon: '💊',
        badge: 'cat-haz',
        category: 'Hazardous Waste (Medical & Sharps)',
        days: 'Thursday (10:00 AM - 12:00 PM)',
        instructions: 'Never flush medicines down toilets. Place needles, syringes, and blades in a puncture-proof box labeled Sharps and hand over on Thursdays.',
        keywords: ['medicine', 'medicines', 'pill', 'pills', 'tablet', 'capsule', 'syrup', 'syringe', 'needle', 'blade', 'razor', 'knife', 'x-ray']
      },
      {
        icon: '🧪',
        badge: 'cat-haz',
        category: 'Hazardous Waste (Chemicals & Paints)',
        days: 'Thursday (10:00 AM - 12:00 PM)',
        instructions: 'Keep tightly sealed in original labeled container—never pour down sinks or drains. Hand over strictly on Thursday hazardous collection.',
        keywords: ['paint', 'thinner', 'varnish', 'chemical', 'acid', 'bleach', 'pesticide', 'insecticide', 'rat poison', 'aerosol', 'spray can', 'motor oil', 'engine oil', 'petrol', 'kerosene', 'glue', 'epoxy', 'nail polish', 'acetone', 'toner', 'ink cartridge']
      },
      {
        icon: '🧷',
        badge: 'cat-non',
        category: 'Non-Recyclable / Sanitary Waste',
        days: 'Follow municipal sanitary waste guidelines.',
        instructions: "Wrap securely in newspaper or a paper bag marked with a red cross ('X'). Never flush down toilets or mix with wet/dry bins.",
        keywords: ['diaper', 'diapers', 'sanitary', 'pad', 'tampon', 'condom', 'tissue', 'wet wipe', 'cotton swab', 'earbud', 'bandage', 'mask', 'surgical mask', 'n95', 'glove', 'gloves', 'hair', 'pet waste', 'dog poop', 'cat litter']
      },
      {
        icon: '🗑️',
        badge: 'cat-non',
        category: 'Non-Recyclable Waste',
        days: 'Follow municipal reject / MLP collection guidelines.',
        instructions: 'Cannot be composted or mechanically recycled in standard bins. Wrap broken mirrors/ceramics thickly and label Sharp; dispose thermocol/MLP via specialized centers or reject waste.',
        keywords: ['thermocol', 'styrofoam', 'foam', 'chip packet', 'snack wrapper', 'laminated', 'pizza box', 'paper cup', 'coffee cup', 'cigarette', 'ash', 'dust', 'mirror', 'ceramic', 'porcelain', 'crockery', 'terracotta', 'toothpaste tube']
      },
      {
        icon: '🧱',
        badge: 'cat-non',
        category: 'Construction & Bulky Waste',
        days: 'Schedule a municipal C&D / bulky pickup.',
        instructions: 'Do not place bricks, concrete, tiles, or rubble into household wet/dry bins. Bag separately and book a municipal C&D pickup.',
        keywords: ['brick', 'cement', 'concrete', 'rubble', 'debris', 'tile', 'tiles', 'marble', 'granite', 'drywall', 'plaster', 'asbestos']
      },
      {
        icon: '🌱',
        badge: 'cat-wet',
        category: 'Wet Waste (Biodegradable)',
        days: 'Monday, Wednesday, Friday (7:00 AM - 9:00 AM)',
        instructions: 'Drain liquids and place directly in your green wet waste bin without plastic bags. Ideal for home or community composting.',
        keywords: ['banana', 'fruit', 'vegetable', 'peel', 'food', 'leftover', 'bread', 'rice', 'roti', 'chapati', 'egg', 'eggshell', 'tea', 'coffee', 'meat', 'fish', 'chicken', 'bone', 'leaf', 'leaves', 'dry leaves', 'grass', 'garden', 'flower', 'flowers', 'coconut', 'organic', 'rotten', 'spoiled', 'kitchen']
      },
      {
        icon: '♻️',
        badge: 'cat-dry',
        category: 'Dry Waste (Recyclable)',
        days: 'Tuesday & Saturday (9:00 AM - 11:00 AM)',
        instructions: 'Rinse clean of food residue and dry completely before placing in the blue dry waste bin (donate wearable clothes/furniture first).',
        keywords: ['paper', 'newspaper', 'magazine', 'book', 'notebook', 'cardboard', 'box', 'carton', 'tetra pak', 'milk packet', 'plastic', 'bottle', 'tupperware', 'bucket', 'mug', 'pipe', 'metal', 'tin', 'aluminium', 'aluminum', 'foil', 'steel', 'iron', 'copper', 'brass', 'glass', 'jar', 'cloth', 'clothes', 'shirt', 'jeans', 'shoe', 'shoes', 'bag', 'leather', 'wood', 'furniture', 'chair', 'table', 'sofa', 'mattress', 'rubber', 'tire', 'tyre', 'bicycle', 'umbrella']
      }
    ];

    for (const rule of rules) {
      for (const kw of rule.keywords) {
        const escaped = kw.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        const re = new RegExp(`(?:^|\\b)${escaped}(?:s|es)?(?:\\b|$)`, 'i');
        if (re.test(q)) {
          return { ...rule, matched: kw };
        }
      }
    }

    return {
      icon: '🔎',
      badge: 'cat-non',
      category: 'Smart Segregation Guide (Material-Based)',
      days: 'Mon/Wed/Fri (Wet) • Tue/Sat (Dry) • Thu (Hazardous/E-Waste)',
      instructions: `For "${query.trim()}": If electrical, battery-powered, chemical, or sharp → Thursday Hazardous/E-Waste. If clean dry plastic, metal, glass, paper, wood, or cloth → Blue Dry Bin. If food or plant organic → Green Wet Bin. If soiled, ceramic, foam, or sanitary → wrap securely as Non-Recyclable.`,
      matched: query.trim()
    };
  }

  // Client-side smart offline intelligence if server fetch fails completely
  getLocalOfflineReply(query) {
    const q = (query || '').toLowerCase().trim();
    const lang = this.currentLang || 'en';

    if (/\b(book\s+(a\s+)?(pickup|collection|slot|request)|request\s+(a\s+)?(pickup|collection)|how\s+to\s+request|cancel\s+request)\b/.test(q)) {
      return "🚛 **How to Request Collection:** Open **Request Collection** (`/request`), select waste type and date, confirm your pickup location, and submit.";
    }
    if (/\b(how\s+to\s+(make\s+)?compost|composting\s+tips|make\s+compost)\b/.test(q)) {
      return "🌱 **Composting Tips:** Layer kitchen fruit/vegetable scraps (green) with dry leaves or shredded paper (brown). Keep lightly moist and aerate weekly for rich compost in 4-6 weeks.";
    }
    if (/\b(offline|sync|buffer|upload)\b/.test(q)) {
      return "⚡ **Offline Buffering:** When internet is disconnected, collection requests are safely stored in your device's local buffer and auto-upload the instant connectivity returns!";
    }

    const matched = this.classifyOffline(query);
    const hasSpecificKeyword = matched.icon !== '🔎';

    if (hasSpecificKeyword) {
      const label = matched.matched.charAt(0).toUpperCase() + matched.matched.slice(1);
      if (lang === 'hi') {
        return `${matched.icon} **${label}** — **${matched.category}** के रूप में पहचाना गया।\n\n📌 **निपटान निर्देश:** ${matched.instructions}\n⏰ **संग्रह दिन:** ${matched.days}`;
      }
      if (lang === 'kn') {
        return `${matched.icon} **${label}** — **${matched.category}** ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ.\n\n📌 **ವಿಲೇವಾರಿ ಸೂಚನೆ:** ${matched.instructions}\n⏰ **ಸಂಗ್ರಹಣೆ ದಿನ:** ${matched.days}`;
      }
      return `${matched.icon} **${label}** — Identified as **${matched.category}**.\n\n📌 **Disposal Instructions:** ${matched.instructions}\n⏰ **Collection Window:** ${matched.days}`;
    }

    if (/\b(schedule|timing|when|time|day|days)\b/.test(q)) {
      return "📅 **Weekly Collection Schedule:**\n• **Wet Waste (Green Bin):** Mon, Wed, Fri (7:00 AM - 9:00 AM)\n• **Dry Waste (Blue Bin):** Tue, Sat (9:00 AM - 11:00 AM)\n• **Hazardous & E-Waste:** Thursday (10:00 AM - 12:00 PM)";
    }

    const cleanName = (query || 'Item').trim();
    return `${matched.icon} Smart Classification Guide for **"${cleanName}"**:\n\n• **Electrical / Battery / Chemical / Sharp** → ⚠️ Hazardous / E-Waste *(Thu, 10 AM - 12 PM)*\n• **Clean Plastic, Metal, Glass, Paper, Wood, Fabric** → ♻️ Dry Waste *(Tue & Sat, 9-11 AM)*\n• **Food or Plant Organic** → 🌱 Wet Waste *(Mon, Wed, Fri, 7-9 AM)*\n• **Soiled, Ceramic, Foam, or Sanitary** → 🗑️ Non-Recyclable\n\n📌 **Disposal Instructions:** ${matched.instructions}\n⏰ **Collection Window:** ${matched.days}`;
  }
}

window.ecoBotWidget = new EcoBotWidget();
