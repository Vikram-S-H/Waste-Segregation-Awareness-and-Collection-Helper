// Resident Real-Time Pop-Up Notifications & SMS Alert Viewer

class WasteNotificationCenter {
  constructor() {
    this.shownIds = new Set();
    this.isModalOpen = false;
    this.csrfToken = '';
    this.isChecking = false;
    this.init();
  }

  init() {
    document.addEventListener('DOMContentLoaded', () => {
      this.checkAndShowNotifications(true);

      setInterval(() => {
        if (!document.hidden && navigator.onLine) {
          this.checkAndShowNotifications(false);
        }
      }, 15000);

      document.addEventListener('visibilitychange', () => {
        if (!document.hidden && navigator.onLine) {
          this.checkAndShowNotifications(false);
        }
      });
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

  async isResidentAuthenticated() {
    if (window.offlineEngine && window.offlineEngine.currentUserId) {
      if (window.offlineEngine.csrfToken) {
        this.csrfToken = window.offlineEngine.csrfToken;
      }
      return true;
    }

    try {
      const res = await fetch('/api/session-state', { cache: 'no-store' });
      if (!res.ok) return false;
      const state = await res.json();
      if (state.csrf_token) {
        this.csrfToken = state.csrf_token;
      }
      return Boolean(state.authenticated);
    } catch (e) {
      return false;
    }
  }

  async checkAndShowNotifications(initialLoad = false) {
    if (!navigator.onLine || this.isChecking) return;
    this.isChecking = true;

    try {
      const authenticated = await this.isResidentAuthenticated();
      if (!authenticated) return;

      const res = await fetch('/api/notifications', { cache: 'no-store' });
      if (!res.ok) return;

      const data = await res.json();
      if (!data.success) return;
      if (data.csrf_token) {
        this.csrfToken = data.csrf_token;
      }

      const notifications = Array.isArray(data.notifications) ? data.notifications : [];
      const unread = notifications.filter(
        (n) => !n.is_read && !this.shownIds.has(n.id)
      );

      if (unread.length > 0 && !this.isModalOpen) {
        this.renderPopupModal(unread);
      } else if (!initialLoad && data.auto_postponed_count > 0 && window.location.pathname.includes('user-dashboard')) {
        window.location.reload();
      }
    } catch (e) {
      // Ignore network errors while offline
    } finally {
      this.isChecking = false;
    }
  }

  getTypeStyle(notifType) {
    const t = window.t || ((key) => key);
    if (notifType === 'postponed') {
      return {
        icon: '🗓️',
        bg: '#fff7ed',
        border: '#fdba74',
        titleColor: '#9a3412',
        badge: t('notif_postponed')
      };
    }
    if (notifType === 'approved') {
      return {
        icon: '✅',
        bg: '#f0fdf4',
        border: '#86efac',
        titleColor: '#166534',
        badge: t('notif_confirmed')
      };
    }
    return {
      icon: '⏰',
      bg: '#eff6ff',
      border: '#93c5fd',
      titleColor: '#1e40af',
      badge: t('notif_schedule_update')
    };
  }

  renderPopupModal(unreadItems) {
    const existing = document.getElementById('waste-notif-modal');
    if (existing) existing.remove();

    this.isModalOpen = true;
    const idsToAck = unreadItems.map((item) => {
      this.shownIds.add(item.id);
      return item.id;
    });

    const overlay = document.createElement('div');
    overlay.id = 'waste-notif-modal';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.style.cssText = [
      'position: fixed',
      'inset: 0',
      'background: rgba(15, 23, 42, 0.58)',
      'display: flex',
      'align-items: center',
      'justify-content: center',
      'padding: 16px',
      'z-index: 100000'
    ].join(';');

    const cardsHtml = unreadItems.map((item) => {
      const style = this.getTypeStyle(item.notif_type);
      const smsSent = item.sms_status === 'sent';
      const smsBadge = smsSent
        ? `${window.t ? window.t('notif_sms_delivered', { recipient: this.escapeHtml(item.sms_recipient || (window.t ? window.t('notif_mobile') : 'Mobile')) }) : `📱 SMS Delivered to ${this.escapeHtml(item.sms_recipient || 'Mobile')}`}`
        : `${window.t ? window.t('notif_sms_alert', { recipient: item.sms_recipient ? '(' + this.escapeHtml(item.sms_recipient) + ')' : '' }) : `📱 SMS Alert ${item.sms_recipient ? '(' + this.escapeHtml(item.sms_recipient) + ')' : ''}`}`;

      return `
        <div style="background:${style.bg};border:1px solid ${style.border};border-radius:10px;padding:12px 14px;margin-bottom:10px;">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:4px;">
            <strong style="color:${style.titleColor};font-size:14.5px;">${style.icon} ${this.escapeHtml(item.title)}</strong>
            <span style="font-size:11px;font-weight:700;color:${style.titleColor};">${this.escapeHtml(style.badge)}</span>
          </div>
          <div style="color:#1e293b;font-size:13.5px;line-height:1.45;">
            ${this.escapeHtml(item.message)}
          </div>
          ${item.sms_message ? `
            <div style="margin-top:8px;padding:7px 9px;background:rgba(255,255,255,0.85);border:1px dashed #cbd5e1;border-radius:6px;font-size:12px;color:#334155;">
              <strong>${smsBadge}:</strong> ${this.escapeHtml(item.sms_message)}
            </div>
          ` : ''}
        </div>
      `;
    }).join('');

    overlay.innerHTML = `
      <div style="background:#ffffff;border-radius:14px;max-width:520px;width:100%;max-height:85vh;display:flex;flex-direction:column;box-shadow:0 20px 45px rgba(0,0,0,0.3);border:1px solid #e2e8f0;overflow:hidden;">
        <div style="background:linear-gradient(135deg,#052e16,#15803d);color:white;padding:15px 18px;display:flex;justify-content:space-between;align-items:center;">
          <div>
            <div style="font-size:16px;font-weight:700;" data-i18n="notif_heading">🔔 Pickup Status &amp; SMS Alerts</div>
              <div style="font-size:12px;color:#bbf7d0;">${window.t ? window.t('notif_new_updates', { count: unreadItems.length }) : `${unreadItems.length} new update(s) for your collection requests`}</div>
          </div>
          <button type="button" id="waste-notif-close-x" aria-label="Close notification" style="background:transparent;border:none;color:white;font-size:18px;cursor:pointer;">✕</button>
        </div>
        <div style="padding:16px;overflow-y:auto;">
          ${cardsHtml}
        </div>
        <div style="padding:12px 16px;background:#f8fafc;border-top:1px solid #e2e8f0;display:flex;justify-content:flex-end;gap:10px;">
          <a href="/user-dashboard" style="padding:9px 14px;border-radius:8px;border:1px solid #cbd5e1;color:#334155;text-decoration:none;font-size:13px;font-weight:600;" data-i18n="notif_view_dashboard">View Dashboard</a>
          <button type="button" id="waste-notif-ack-btn" style="background:#15803d;color:white;border:none;padding:9px 16px;border-radius:8px;font-size:13px;font-weight:700;cursor:pointer;" data-i18n="notif_ack_close">Acknowledge &amp; Close</button>
        </div>
      </div>
    `;

    document.body.appendChild(overlay);

    const dismiss = async () => {
      await this.markRead(idsToAck);
      overlay.remove();
      this.isModalOpen = false;
      if (window.location.pathname.includes('user-dashboard')) {
        window.location.reload();
      }
    };

    document.getElementById('waste-notif-ack-btn')?.addEventListener('click', dismiss);
    document.getElementById('waste-notif-close-x')?.addEventListener('click', dismiss);
  }

  async markRead(ids = null) {
    try {
      const token = this.csrfToken || document.querySelector('[name="csrf_token"]')?.value || '';
      if (!token) return;
      await fetch('/api/notifications/mark-read', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ csrf_token: token, ids })
      });
    } catch (e) {
      // ignore if offline
    }
  }
}

window.wasteNotifications = new WasteNotificationCenter();
