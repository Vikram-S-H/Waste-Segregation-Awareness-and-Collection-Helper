// Interactive rule-based Waste Assistant Widget (EcoBot)

class EcoBotWidget {
  constructor() {
    this.isOpen = false;
    this.isSending = false;
    this.abortController = null;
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
      <button id="ecobot-fab" class="ecobot-fab" title="Waste Assistant" aria-label="Open Waste Assistant" aria-controls="ecobot-window" aria-expanded="false">
        <span class="ecobot-fab-icon" aria-hidden="true"></span>
        <span class="ecobot-fab-label">Waste Assistant</span>
      </button>

      <!-- Chat Modal Window -->
      <div id="ecobot-window" class="ecobot-window" role="dialog" aria-modal="false" aria-label="Waste Assistant" aria-hidden="true">
        <div class="ecobot-header">
          <div class="ecobot-title-group">
            <img class="ecobot-avatar" src="/static/icons/waste-recycling.svg" alt="">
            <div>
              <h4 id="ecobot-title">Waste Assistant</h4>
              <span id="ecobot-status-text" class="ecobot-status">Waste guidance · English / Hindi / Kannada</span>
            </div>
          </div>
          <div class="ecobot-header-actions">
            <button id="ecobot-clear" class="ecobot-clear-btn" title="Start a new conversation" aria-label="Clear conversation and start over"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 2.64-6.36L3 8"/><path d="M3 3v5h5"/></svg></button>
            <button id="ecobot-close" class="ecobot-close-btn" aria-label="Close Chat">✕</button>
          </div>
        </div>

        <!-- Messages Area -->
        <div id="ecobot-messages" class="ecobot-messages" aria-live="polite" aria-relevant="additions"></div>

        <!-- Input Area -->
        <form id="ecobot-form" class="ecobot-input-area">
          <textarea id="ecobot-input" rows="1" maxlength="1000" placeholder="Ask about an item or collection schedule…" autocomplete="off" required></textarea>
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
    const micBtn = document.getElementById('ecobot-mic');
    const input = document.getElementById('ecobot-input');

    fab.addEventListener('click', () => this.toggleChat());
    closeBtn.addEventListener('click', () => this.toggleChat(false));
    clearBtn.addEventListener('click', () => {
      if (this.isSending) return;
      this.messages = [];
      document.getElementById('ecobot-messages').innerHTML = '';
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
      if (text && !this.isSending) {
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
    const fab = document.getElementById('ecobot-fab');
    if (this.isOpen) {
      win.classList.add('active');
      win.setAttribute('aria-hidden', 'false');
      fab.setAttribute('aria-expanded', 'true');
      document.getElementById('ecobot-input').focus();
    } else {
      win.classList.remove('active');
      win.setAttribute('aria-hidden', 'true');
      fab.setAttribute('aria-expanded', 'false');
      fab.focus();
    }
  }

  updateWelcomeMessage() {
    const messagesContainer = document.getElementById('ecobot-messages');
    const title = document.getElementById('ecobot-title');
    const status = document.getElementById('ecobot-status-text');

    const copy = {
      en: {
        title: 'Waste Assistant',
        status: 'Waste guidance · English / Hindi / Kannada',
        welcome: 'Hello! I can help you understand waste categories, safe preparation, recycling, composting, and the collection guidance available here. Ask in your own words; if an item is ambiguous, I may ask for a little more detail.',
      },
      hi: {
        title: 'कचरा सहायक',
        status: 'कचरा मार्गदर्शन · हिंदी',
        welcome: 'नमस्ते! मैं कचरे की श्रेणियों, सुरक्षित तैयारी, पुनर्चक्रण, कम्पोस्ट और यहां उपलब्ध संग्रह जानकारी में मदद कर सकता हूँ। अपना प्रश्न सामान्य भाषा में पूछें; जानकारी कम होने पर मैं और विवरण पूछूँगा।',
      },
      kn: {
        title: 'ತ್ಯಾಜ್ಯ ಸಹಾಯಕ',
        status: 'ತ್ಯಾಜ್ಯ ಮಾರ್ಗದರ್ಶನ · ಕನ್ನಡ',
        welcome: 'ನಮಸ್ಕಾರ! ತ್ಯಾಜ್ಯದ ವರ್ಗೀಕರಣ, ಸುರಕ್ಷಿತ ತಯಾರಿ, ಮರುಬಳಕೆ, ಗೊಬ್ಬರ ಮತ್ತು ಇಲ್ಲಿ ಲಭ್ಯವಿರುವ ಸಂಗ್ರಹಣಾ ಮಾಹಿತಿಯಲ್ಲಿ ಸಹಾಯ ಮಾಡುತ್ತೇನೆ. ಸಹಜವಾಗಿ ಪ್ರಶ್ನಿಸಿ; ಮಾಹಿತಿ ಸಾಕಾಗದಿದ್ದರೆ ಇನ್ನಷ್ಟು ವಿವರ ಕೇಳುತ್ತೇನೆ.',
      },
    };
    const lang = copy[this.currentLang] ? this.currentLang : 'en';

    if (title) title.textContent = copy[lang].title;
    if (status) status.textContent = copy[lang].status;

    if (!messagesContainer || this.messages.length > 0) return;
    this.addMessage(copy[lang].welcome, 'bot', 'Waste Assistant');
  }

  escapeHtml(text) {
    return String(text)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;');
  }

  providerLabel(provider) {
    const labels = {
      'rule-based': 'Built-in waste guide',
      'filename-rule': 'Filename-based suggestion',
      'ecobot-local': 'Built-in waste guide',
      'ecobot-built-in': 'Built-in waste guide',
      'ecobot-expert': 'Waste guidance',
    };
    return labels[provider] || 'Waste Assistant';
  }

  addMessage(text, sender = 'bot', source = 'Waste Assistant') {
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
    this.messages.push({ text, sender, source });
  }

  async sendMessage(userText) {
    if (this.isSending) return;
    this.isSending = true;
    const sendButton = document.getElementById('ecobot-send');
    if (sendButton) sendButton.disabled = true;
    const form = document.getElementById('ecobot-form');
    if (form) form.setAttribute('aria-busy', 'true');
    const priorHistory = this.messages
      .filter((m) => m.source !== 'Waste Assistant')
      .slice(-8)
      .map((m) => ({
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
    typingEl.setAttribute('role', 'status');
    typingEl.innerHTML = `<div class="ecobot-bubble typing">${this.currentLang === 'kn' ? 'ಉತ್ತರ ಸಿದ್ಧಪಡಿಸಲಾಗುತ್ತಿದೆ' : (this.currentLang === 'hi' ? 'जवाब तैयार किया जा रहा है' : 'Preparing an answer')}<span>.</span><span>.</span><span>.</span></div>`;
    container.appendChild(typingEl);
    container.scrollTop = container.scrollHeight;

    let requestTimeout;
    this.abortController = new AbortController();
    requestTimeout = window.setTimeout(() => this.abortController?.abort(), 95000);
    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        signal: this.abortController.signal,
        body: JSON.stringify({
          message: userText,
          language: this.currentLang,
          history: priorHistory
        })
      });

      typingEl.remove();
      clearTimeout(requestTimeout);
      const data = await response.json().catch(() => ({}));

      if (response.ok) {
        if (typeof data.reply !== 'string' || !data.reply.trim()) throw new Error('Empty assistant response');
        this.addMessage(data.reply, 'bot', this.providerLabel(data.provider));
      } else {
        this.showServiceError(typeof data.reply === 'string' ? data.reply : '');
      }
    } catch (error) {
      typingEl.remove();
      this.showServiceError('');
    } finally {
      clearTimeout(requestTimeout);
      this.isSending = false;
      this.abortController = null;
      if (sendButton) sendButton.disabled = false;
      if (form) form.removeAttribute('aria-busy');
      if (this.isOpen) document.getElementById('ecobot-input').focus();
    }
  }

  showServiceError(message) {
    const unavailable = this.currentLang === 'kn'
      ? 'ಸಹಾಯಕವನ್ನು ತಲುಪಲಾಗಲಿಲ್ಲ. ಇಂಟರ್ನೆಟ್ ಸಂಪರ್ಕವನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.'
      : (this.currentLang === 'hi'
        ? 'सहायक से संपर्क नहीं हो सका। इंटरनेट कनेक्शन जांचकर फिर प्रयास करें।'
        : 'The assistant could not be reached. Check your connection and try again.');
    this.addMessage(message.trim() || unavailable, 'bot', 'Assistant unavailable');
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

}

window.ecoBotWidget = new EcoBotWidget();
