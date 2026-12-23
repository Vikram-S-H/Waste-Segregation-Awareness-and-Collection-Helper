// Offline Detection, Local Buffer Management, and Automatic Cloud Synchronization

class OfflineSyncEngine {
  constructor() {
    this.LEGACY_STORAGE_KEY = 'waste_helper_buffer_v1';
    this.ACTIVE_USER_KEY = 'waste_helper_active_user_v1';
    this.STORAGE_KEY = null;
    this.currentUserId = null;
    this.isOnline = navigator.onLine;
    this.isSyncing = false;
    this.csrfToken = '';
    this.init();
  }

  init() {
    // Register Service Worker
    if ('serviceWorker' in navigator) {
      window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js', { scope: '/' })
          .then((reg) => console.log('[PWA] Service Worker registered:', reg.scope))
          .catch((err) => console.warn('[PWA] Service Worker registration failed:', err));
      });
    }

    // Monitor Network Connectivity Events
    window.addEventListener('online', () => {
      this.isOnline = true;
      this.updateStatusBadge();
      this.showToast('Internet connection restored. Auto-syncing buffer...', 'info');
      this.syncBufferedRequests();
    });

    window.addEventListener('offline', () => {
      this.isOnline = false;
      this.updateStatusBadge();
      this.showToast('You are offline. Offline Buffer is active.', 'warning');
    });

    window.addEventListener('languageChanged', () => this.updateStatusBadge());

    // Initial check
    document.addEventListener('DOMContentLoaded', async () => {
      await this.resolveSessionState();
      this.renderStatusPill();
      this.updateStatusBadge();
      this.interceptRequestForms();
      this.renderBufferedItemsOnDashboard();
      if (this.isOnline) {
        this.syncBufferedRequests();
      }

      setInterval(() => {
        if (navigator.onLine && this.currentUserId) {
          this.isOnline = true;
          this.syncBufferedRequests();
        }
      }, 15000);

      document.addEventListener('visibilitychange', () => {
        if (!document.hidden && navigator.onLine && this.currentUserId) {
          this.isOnline = true;
          this.syncBufferedRequests();
        }
      });
    });
  }

  async resolveSessionState() {
    let authenticated = false;
    let userId = null;
    let csrfToken = '';

    try {
      const response = await fetch('/api/session-state', { cache: 'no-store' });
      if (response.ok) {
        const state = await response.json();
        authenticated = Boolean(state.authenticated);
        userId = state.user_id ? String(state.user_id) : null;
        csrfToken = state.csrf_token || '';
      }
    } catch (e) {
      userId = localStorage.getItem(this.ACTIVE_USER_KEY);
      authenticated = Boolean(userId);
    }

    if (!authenticated || !userId) {
      this.currentUserId = null;
      this.STORAGE_KEY = null;
      this.csrfToken = '';
      try { localStorage.removeItem(this.ACTIVE_USER_KEY); } catch (e) {}
      return;
    }

    this.currentUserId = userId;
    this.STORAGE_KEY = `${this.LEGACY_STORAGE_KEY}_${userId}`;
    this.csrfToken = csrfToken;
    try { localStorage.setItem(this.ACTIVE_USER_KEY, userId); } catch (e) {}

    try {
      const legacy = localStorage.getItem(this.LEGACY_STORAGE_KEY);
      if (legacy) {
        const legacyItems = JSON.parse(legacy);
        if (Array.isArray(legacyItems) && legacyItems.length) {
          const existing = JSON.parse(localStorage.getItem(this.STORAGE_KEY) || '[]');
          localStorage.setItem(this.STORAGE_KEY, JSON.stringify(existing.concat(legacyItems)));
        }
        localStorage.removeItem(this.LEGACY_STORAGE_KEY);
      }
    } catch (e) {}
  }

  // Retrieve buffer from LocalStorage
  getBuffer() {
    if (!this.STORAGE_KEY) return [];

    try {
      const data = localStorage.getItem(this.STORAGE_KEY);
      return data ? JSON.parse(data) : [];
    } catch (e) {
      return [];
    }
  }

  // Save buffer to LocalStorage
  saveBuffer(items) {
    if (!this.STORAGE_KEY) return;

    try {
      localStorage.setItem(this.STORAGE_KEY, JSON.stringify(items));
      this.updateStatusBadge();
      this.renderBufferedItemsOnDashboard();
    } catch (e) {
      console.error('Storage full or error saving buffer:', e);
    }
  }

  // Add a request into offline buffer
  addRequestToBuffer(requestData) {
    const buffer = this.getBuffer();
    const item = {
      ...requestData,
      client_uuid: 'req_' + Date.now() + '_' + Math.random().toString(36).substring(2, 9),
      buffered_at: new Date().toISOString(),
      status: 'Queued (Offline)'
    };
    buffer.push(item);
    this.saveBuffer(buffer);
    return item;
  }

  // Remove synced requests
  removeSyncedRequests(clientUuids) {
    const buffer = this.getBuffer();
    const remaining = buffer.filter(item => !clientUuids.includes(item.client_uuid));
    this.saveBuffer(remaining);
  }

  // Render connectivity & buffer status pill in navbar
  renderStatusPill() {
    const nav = document.querySelector('nav');
    if (!nav) return;

    let pillContainer = document.getElementById('network-status-container');
    if (!pillContainer) {
      pillContainer = document.createElement('div');
      pillContainer.id = 'network-status-container';
      pillContainer.style.cssText = 'display: inline-flex; align-items: center; gap: 8px; margin-left: 10px;';
      nav.appendChild(pillContainer);
    }

    pillContainer.innerHTML = `
      <div id="connection-pill" class="status-pill ${this.isOnline ? 'online' : 'offline'}" title="${window.t ? window.t('network_status') : 'Network Connection Status'}">
        <span class="status-dot"></span>
        <span id="connection-text">${window.t ? window.t(this.isOnline ? 'status_online' : 'status_offline') : (this.isOnline ? 'Online' : 'Offline Buffer')}</span>
      </div>
      <button id="manual-sync-btn" class="sync-pill-btn" style="display: none;" title="${window.t ? window.t('sync_now') : 'Sync Now'}" onclick="window.offlineEngine.syncBufferedRequests(true)">
        🔄 ${window.t ? window.t('sync_now') : 'Sync'} (<span id="buffer-count">0</span>)
      </button>
    `;
  }

  // Update badge UI
  updateStatusBadge() {
    const pill = document.getElementById('connection-pill');
    const text = document.getElementById('connection-text');
    const syncBtn = document.getElementById('manual-sync-btn');
    const countSpan = document.getElementById('buffer-count');
    const buffer = this.getBuffer();

    if (pill && text) {
      if (this.isSyncing) {
        pill.className = 'status-pill syncing';
        text.textContent = window.t ? window.t('status_syncing') : 'Syncing...';
      } else if (this.isOnline) {
        pill.className = 'status-pill online';
        text.textContent = window.t ? window.t('status_online') : 'Online';
      } else {
        pill.className = 'status-pill offline';
        text.textContent = window.t ? window.t('status_offline') : 'Offline Buffer';
      }
    }

    if (syncBtn && countSpan) {
      countSpan.textContent = buffer.length;
      syncBtn.style.display = buffer.length > 0 ? 'inline-flex' : 'none';
      if (!this.isOnline) {
        syncBtn.title = 'Offline: buffered requests will auto-upload when reconnected';
      } else {
        syncBtn.title = 'Click to force upload buffered requests';
      }
    }
  }

  // Synchronize buffered requests to the cloud server
  async syncBufferedRequests(manual = false) {
    await this.resolveSessionState();
    if (!this.currentUserId || !this.STORAGE_KEY) {
      this.updateStatusBadge();
      return;
    }

    const buffer = this.getBuffer();
    if (!buffer.length || !this.isOnline || this.isSyncing) return;

    this.isSyncing = true;
    this.updateStatusBadge();

    try {
      const response = await fetch('/api/sync-requests', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          csrf_token: this.csrfToken || buffer.find(item => item.csrf_token)?.csrf_token || document.querySelector('[name="csrf_token"]')?.value || '',
          requests: buffer
        })
      });

      if (response.ok) {
        const result = await response.json();
        if (result.success) {
          const syncedUuids = result.synced.map(s => s.client_uuid).concat(result.skipped || []);
          this.removeSyncedRequests(syncedUuids);
          const syncedMessage = window.t ? window.t('sync_success_count', { count: result.synced.length }) : `✅ Successfully synced ${result.synced.length} request(s) to the cloud!`;
          this.showToast(syncedMessage, 'success');
          // If on dashboard, reload to display updated records
          if (window.location.pathname.includes('dashboard')) {
            setTimeout(() => window.location.reload(), 1200);
          }
        } else {
          if (manual) this.showToast(result.message || 'Sync pending login.', 'warning');
        }
      } else if (response.status === 401) {
        if (manual) this.showToast('Please login to upload your buffered requests.', 'warning');
      } else {
        if (manual) this.showToast('Server sync could not complete. Will retry automatically.', 'warning');
      }
    } catch (err) {
      console.warn('Sync connection error:', err);
      if (manual) this.showToast('Cannot reach cloud server. Request kept safely in offline buffer.', 'warning');
    } finally {
      this.isSyncing = false;
      this.updateStatusBadge();
    }
  }

  // Intercept collection request form to provide seamless offline support
  interceptRequestForms() {
    const form = document.querySelector('form[action="/request"]');
    if (!form) return;

    form.addEventListener('submit', async (e) => {
      // If offline, buffer immediately without attempting HTTP submit
      if (!navigator.onLine) {
        e.preventDefault();
        this.handleOfflineFormSubmission(form);
        return;
      }

      // If online, attempt normal submit with safety fallback
      e.preventDefault();
      const formData = new FormData(form);
      try {
        const response = await fetch('/request', {
          method: 'POST',
          headers: { 'Accept': 'application/json' },
          body: formData
        });

        if (response.redirected && response.url.includes('/user-login')) {
          this.handleOfflineFormSubmission(form);
          this.showToast('Session expired — request saved locally. Please log in to sync.', 'warning');
          setTimeout(() => { window.location.href = '/user-login'; }, 1500);
          return;
        }

        if (response.ok) {
          const result = await response.json().catch(() => ({ success: true }));
          if (result.success !== false) {
            window.location.href = '/user-dashboard?status=submitted';
          } else {
            alert(result.message || 'Could not submit request. Please try again.');
          }
        } else if (response.status >= 400 && response.status < 500) {
          const errData = await response.json().catch(() => ({}));
          alert(errData.message || 'Please check your selected waste type and collection date.');
        } else {
          // Fallback to offline buffering if server error
          this.handleOfflineFormSubmission(form);
        }
      } catch (err) {
        // Network drop during submit -> buffer safely
        this.handleOfflineFormSubmission(form);
      }
    });
  }

  escapeHtml(value) {
    return String(value ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  handleOfflineFormSubmission(form) {
    const wasteType = form.querySelector('[name="waste_type"]')?.value;
    const date = form.querySelector('[name="date"]')?.value;
    const instructions = form.querySelector('[name="instructions"]')?.value || '';
    const csrfToken = form.querySelector('[name="csrf_token"]')?.value || '';
    const latitude = form.querySelector('[name="latitude"]')?.value || '';
    const longitude = form.querySelector('[name="longitude"]')?.value || '';
    const locationAccuracy = form.querySelector('[name="location_accuracy"]')?.value || '';
    const formattedAddress = form.querySelector('[name="formatted_address"]')?.value || '';
    const locationLabel = form.querySelector('[name="location_label"]')?.value || '';
    const locationSource = form.querySelector('[name="location_source"]')?.value || 'registered_address';
    const mapsUrl = form.querySelector('[name="maps_url"]')?.value || '';
    const scheduledTime = form.querySelector('[name="scheduled_time"]')?.value || '';

    if (!wasteType || !date) {
      alert('Please fill in required fields.');
      return;
    }

    const item = this.addRequestToBuffer({
      waste_type: wasteType,
      collection_date: date,
      scheduled_time: scheduledTime,
      instructions: instructions,
      csrf_token: csrfToken,
      latitude: latitude || null,
      longitude: longitude || null,
      location_accuracy: locationAccuracy || null,
      formatted_address: formattedAddress || locationLabel || '',
      location_label: locationLabel,
      location_source: locationSource,
      maps_url: mapsUrl
    });

    const safeLabel = locationLabel ? this.escapeHtml(locationLabel) : '';
    const locSummary = (latitude && longitude)
      ? `📍 Pinned (${Number(latitude).toFixed(5)}, ${Number(longitude).toFixed(5)})${safeLabel ? ' — ' + safeLabel : ''}`
      : (safeLabel ? `🏠 ${safeLabel}` : '🏠 Registered Address');

    // Show friendly success confirmation
    const box = form.parentElement;
    box.innerHTML = `
      <div style="text-align: center; padding: 25px;">
        <div style="font-size: 52px; margin-bottom: 15px;">📦 ⚡</div>
        <h2 style="color: #15803d; margin-bottom: 10px;" data-i18n="offline_saved_title">Saved in Offline Buffer!</h2>
        <p style="color: #374151; font-size: 15px; line-height: 1.6; margin-bottom: 15px;">
          Your collection request &amp; pickup location have been securely buffered locally on this device.<br>
          <strong data-i18n="offline_tracking_id">Temporary Tracking ID:</strong> <code>${this.escapeHtml(item.client_uuid)}</code><br>
          <span style="font-size: 13px; color: #0f766e;">${locSummary}</span>
        </p>
        <div style="background: #fef3c7; border: 1px solid #fde047; padding: 12px; border-radius: 8px; color: #92400e; font-size: 14px; margin-bottom: 20px;">
          🌐 <strong data-i18n="offline_auto_sync">Auto-Sync Enabled:</strong> <span data-i18n="offline_auto_sync_copy">As soon as this device reconnects to the internet, your request and coordinates will automatically upload to the community server.</span>
        </div>
        <a href="/user-dashboard" style="display: inline-block; background: #15803d; color: white; padding: 12px 24px; border-radius: 8px; text-decoration: none; font-weight: bold;">
          <span data-i18n="offline_dashboard_link">Go to User Dashboard</span>
        </a>
      </div>
    `;
    this.showToast('Request & location safely buffered in offline queue!', 'success');
  }

  // Display buffered requests in user dashboard
  renderBufferedItemsOnDashboard() {
    const dashboardContainer = document.getElementById('offline-buffered-list');
    if (!dashboardContainer) return;

    const buffer = this.getBuffer();
    if (!buffer.length) {
      dashboardContainer.style.display = 'none';
      return;
    }

    dashboardContainer.style.display = 'block';
    dashboardContainer.innerHTML = `
      <div style="background: #fffbeb; border: 1px solid #fef3c7; border-left: 5px solid #f59e0b; padding: 16px; border-radius: 8px; margin-bottom: 25px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
          <h3 style="margin: 0; color: #92400e; font-size: 16px;">
            ⏳ <span data-i18n="offline_queued_requests">Offline Queued Requests</span> (${buffer.length})
          </h3>
          <button onclick="window.offlineEngine.syncBufferedRequests(true)" style="background: #f59e0b; color: white; border: none; padding: 6px 14px; border-radius: 6px; font-weight: bold; cursor: pointer;">
            <span data-i18n="offline_sync_all">Sync All Now</span>
          </button>
        </div>
        <p style="font-size: 13px; color: #78350f; margin-bottom: 12px;">
          <span data-i18n="offline_queued_copy">These requests were submitted while offline and will automatically upload when internet is detected.</span>
        </p>
        <div style="display: flex; flex-direction: column; gap: 10px;">
          ${buffer.map(item => `
            <div style="background: white; border: 1px solid #fde68a; padding: 12px; border-radius: 6px; font-size: 14px;">
              <strong>${this.escapeHtml(item.waste_type)}</strong> | <span data-i18n="offline_date_label">Date:</span> <strong>${this.escapeHtml(item.collection_date)}</strong>
              <div style="color: #0f766e; font-size: 12px; margin-top: 4px;">
                ${(item.latitude && item.longitude) ? `📍 Pin: ${Number(item.latitude).toFixed(5)}, ${Number(item.longitude).toFixed(5)}` : '🏠 Registered Address'}
                ${item.location_label ? ` • ${this.escapeHtml(item.location_label)}` : ''}
              </div>
              <div style="color: #6b7280; font-size: 12px; margin-top: 4px;">
                <span data-i18n="offline_note_label">Note:</span> ${this.escapeHtml(item.instructions || (window.t ? window.t('none') : 'None'))} • ID: <code>${this.escapeHtml(item.client_uuid)}</code>
              </div>
            </div>
          `).join('')}
        </div>
      </div>
    `;
  }

  // Toast Notification Helper
  showToast(message, type = 'info') {
    let container = document.getElementById('toast-container');
    if (!container) {
      container = document.createElement('div');
      container.id = 'toast-container';
      container.style.cssText = 'position: fixed; bottom: 25px; left: 25px; z-index: 99999; display: flex; flex-direction: column; gap: 10px;';
      document.body.appendChild(container);
    }

    const toast = document.createElement('div');
    const bgColors = {
      success: '#15803d',
      warning: '#b45309',
      info: '#1d4ed8'
    };

    toast.style.cssText = `
      background: ${bgColors[type] || '#1f2937'};
      color: white;
      padding: 12px 20px;
      border-radius: 8px;
      font-size: 14px;
      font-family: Arial, sans-serif;
      box-shadow: 0 4px 15px rgba(0,0,0,0.25);
      animation: slideInToast 0.3s ease;
      display: flex;
      align-items: center;
      gap: 10px;
    `;
    toast.textContent = window.translateText ? window.translateText(message) : message;
    container.appendChild(toast);

    setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transition = 'opacity 0.4s ease';
      setTimeout(() => toast.remove(), 400);
    }, 4000);
  }
}

window.offlineEngine = new OfflineSyncEngine();
