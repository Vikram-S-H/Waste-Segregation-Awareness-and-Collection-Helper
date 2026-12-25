// Interactive Pickup Location Picker (Current GPS + Google Maps + Offline Pin Map)

class PickupLocationPicker {
  constructor() {
    this.HOME_PIN_KEY = 'waste_helper_home_pin_v1';
    this.LAST_LOC_KEY = 'waste_helper_last_location_v1';

    // Default fallback center (Bengaluru / India civic center if no GPS/saved pin yet)
    this.centerLat = 12.9716;
    this.centerLng = 77.5946;
    this.zoom = 16;

    this.pinLat = null;
    this.pinLng = null;
    this.gpsAccuracy = null;
    this.locationWatchId = undefined;
    this.locationLabel = '';
    this.formattedAddress = '';
    this.locationConfirmed = false;
    this.locationSource = 'registered_address';
    this.viewMode = 'gmaps_embed';

    // Google Maps JS API state (if optional API key is provided)
    this.gmap = null;
    this.gmarker = null;
    this.useGoogleJsApi = Boolean(window.WASTE_GOOGLE_MAPS_API_KEY);

    // Leaflet interactive map state (used when online without Google Maps key)
    this.lmap = null;
    this.lmarker = null;
    this.laccuracyCircle = null;
    this.pickMode = false;

    // Canvas Slippy Map state
    this.canvas = null;
    this.ctx = null;
    this.tileCache = new Map();
    this.isDragging = false;
    this.dragMoved = false;
    this.dragStartX = 0;
    this.dragStartY = 0;
    this.dragStartCenterPx = null;

    this.init();
  }

  init() {
    document.addEventListener('DOMContentLoaded', () => {
      if (!document.getElementById('location-picker-root')) return;
      this.setupCanvas();
      this.attachControls();
      this.loadInitialLocation();

      window.addEventListener('online', () => {
        this.setViewMode('gmaps_embed');
        this.updateModeUI();
      });
      window.addEventListener('offline', () => {
        this.setViewMode('interactive');
        this.updateModeUI();
        this.redraw();
      });
    });
  }

  getSavedHomePin() {
    try {
      const raw = localStorage.getItem(this.HOME_PIN_KEY);
      return raw ? JSON.parse(raw) : null;
    } catch (e) {
      return null;
    }
  }

  getLastKnownLocation() {
    try {
      const raw = localStorage.getItem(this.LAST_LOC_KEY);
      return raw ? JSON.parse(raw) : null;
    } catch (e) {
      return null;
    }
  }

  saveLastLocation(lat, lng, label, source) {
    try {
      localStorage.setItem(this.LAST_LOC_KEY, JSON.stringify({
        lat, lng, label: label || '', source: source || 'gps', updated_at: new Date().toISOString()
      }));
    } catch (e) { /* ignore quota */ }
  }

  loadInitialLocation() {
    const home = this.getSavedHomePin();
    const last = this.getLastKnownLocation();
    const registeredAddr = document.getElementById('registered-address-text')?.textContent?.trim() || '';

    if (last && typeof last.lat === 'number' && typeof last.lng === 'number') {
      this.centerLat = last.lat;
      this.centerLng = last.lng;
      this.setPin(last.lat, last.lng, navigator.onLine ? 'cached_gps' : 'offline_gps', last.label || registeredAddr, false);
    } else if (home && typeof home.lat === 'number' && typeof home.lng === 'number') {
      this.centerLat = home.lat;
      this.centerLng = home.lng;
      this.setPin(home.lat, home.lng, 'saved_pin', home.label || registeredAddr, false);
    } else {
      this.locationLabel = registeredAddr;
      this.pinLat = this.centerLat;
      this.pinLng = this.centerLng;
      this.locationSource = 'map_pin';
      this.syncFormFields();
      if (registeredAddr && navigator.onLine) {
        this.geocodeRegisteredAddress(registeredAddr);
      }
    }

    this.updateHomePinButton();
    this.updateModeUI();
    this.setViewMode(navigator.onLine ? 'gmaps_embed' : 'interactive');

    // Automatically capture current GPS position when available while still allowing manual map/pin selection.
    this.detectCurrentLocation(true);
    this.redraw();
  }

  // ---------------- Web Mercator Slippy Math ----------------
  clampLat(lat) {
    return Math.max(-85.0511, Math.min(85.0511, lat));
  }

  wrapLng(lng) {
    let x = ((lng + 180) % 360 + 360) % 360 - 180;
    return x === -180 && lng > 0 ? 180 : x;
  }

  latLngToPixel(lat, lng, zoom) {
    const scale = 256 * Math.pow(2, zoom);
    const clampedLat = this.clampLat(lat);
    const sinLat = Math.sin((clampedLat * Math.PI) / 180);
    const x = ((lng + 180) / 360) * scale;
    const y = (0.5 - Math.log((1 + sinLat) / (1 - sinLat)) / (4 * Math.PI)) * scale;
    return { x, y };
  }

  pixelToLatLng(px, py, zoom) {
    const scale = 256 * Math.pow(2, zoom);
    const lng = this.wrapLng((px / scale) * 360 - 180);
    const n = Math.PI - (2 * Math.PI * py) / scale;
    const lat = this.clampLat((180 / Math.PI) * Math.atan(0.5 * (Math.exp(n) - Math.exp(-n))));
    return { lat, lng };
  }

  // ---------------- Canvas Setup & Events ----------------
  setupCanvas() {
    this.canvas = document.getElementById('pickup-map-canvas');
    if (!this.canvas) return;
    this.ctx = this.canvas.getContext('2d');

    const resize = () => {
      const box = this.canvas.parentElement;
      if (!box) return;
      const w = Math.max(280, box.clientWidth);
      const h = 290;
      const dpr = window.devicePixelRatio || 1;
      this.canvas.width = w * dpr;
      this.canvas.height = h * dpr;
      this.canvas.style.width = w + 'px';
      this.canvas.style.height = h + 'px';
      this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      this.redraw();
    };

    window.addEventListener('resize', resize);
    setTimeout(resize, 0);

    const getLocalCoords = (clientX, clientY) => {
      const rect = this.canvas.getBoundingClientRect();
      return { x: clientX - rect.left, y: clientY - rect.top };
    };

    const startDrag = (clientX, clientY) => {
      this.isDragging = true;
      this.dragMoved = false;
      this.dragStartX = clientX;
      this.dragStartY = clientY;
      this.dragStartCenterPx = this.latLngToPixel(this.centerLat, this.centerLng, this.zoom);
    };

    const moveDrag = (clientX, clientY) => {
      if (!this.isDragging) return;
      const dx = clientX - this.dragStartX;
      const dy = clientY - this.dragStartY;
      if (Math.abs(dx) > 4 || Math.abs(dy) > 4) {
        this.dragMoved = true;
      }
      if (this.dragMoved && this.dragStartCenterPx) {
        const nextCenter = this.pixelToLatLng(
          this.dragStartCenterPx.x - dx,
          this.dragStartCenterPx.y - dy,
          this.zoom
        );
        this.centerLat = nextCenter.lat;
        this.centerLng = nextCenter.lng;
        this.redraw();
      }
    };

    const endDrag = (clientX, clientY) => {
      if (!this.isDragging) return;
      this.isDragging = false;
      if (!this.dragMoved) {
        const pt = getLocalCoords(clientX, clientY);
        this.placePinAtScreenPoint(pt.x, pt.y);
      }
    };

    this.canvas.addEventListener('mousedown', (e) => startDrag(e.clientX, e.clientY));
    window.addEventListener('mousemove', (e) => moveDrag(e.clientX, e.clientY));
    window.addEventListener('mouseup', (e) => endDrag(e.clientX, e.clientY));

    this.canvas.addEventListener('touchstart', (e) => {
      if (e.touches.length === 1) {
        startDrag(e.touches[0].clientX, e.touches[0].clientY);
      }
    }, { passive: true });

    this.canvas.addEventListener('touchmove', (e) => {
      if (this.isDragging && e.touches.length === 1) {
        e.preventDefault();
        moveDrag(e.touches[0].clientX, e.touches[0].clientY);
      }
    }, { passive: false });

    this.canvas.addEventListener('touchend', (e) => {
      if (e.changedTouches.length === 1) {
        endDrag(e.changedTouches[0].clientX, e.changedTouches[0].clientY);
      }
    });

    this.canvas.addEventListener('wheel', (e) => {
      e.preventDefault();
      this.changeZoom(e.deltaY < 0 ? 1 : -1);
    }, { passive: false });
  }

  placePinAtScreenPoint(sx, sy) {
    const w = this.canvas.clientWidth;
    const h = this.canvas.clientHeight;
    const centerPx = this.latLngToPixel(this.centerLat, this.centerLng, this.zoom);
    const worldX = centerPx.x - w / 2 + sx;
    const worldY = centerPx.y - h / 2 + sy;
    const coords = this.pixelToLatLng(worldX, worldY, this.zoom);

    const src = navigator.onLine ? 'map_pin' : 'offline_pin';
    this.setPin(coords.lat, coords.lng, src, '', true);
  }

  changeZoom(delta) {
    const nextZoom = Math.max(3, Math.min(19, this.zoom + delta));
    if (nextZoom === this.zoom) return;
    this.zoom = nextZoom;
    if (this.gmap) this.gmap.setZoom(this.zoom);
    if (this.lmap) this.lmap.setZoom(this.zoom);
    if (this.viewMode === 'gmaps_embed') this.refreshGoogleEmbed();
    this.redraw();
  }

  // ---------------- Map Drawing (Online Tiles + Offline Grid) ----------------
  redraw() {
    if (!this.canvas || !this.ctx || this.viewMode !== 'interactive') return;
    const ctx = this.ctx;
    const w = this.canvas.clientWidth;
    const h = this.canvas.clientHeight;
    if (!w || !h) return;

    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = '#eef2f6';
    ctx.fillRect(0, 0, w, h);

    const centerPx = this.latLngToPixel(this.centerLat, this.centerLng, this.zoom);
    const topLeftX = centerPx.x - w / 2;
    const topLeftY = centerPx.y - h / 2;

    const tilesCount = Math.pow(2, this.zoom);
    const minTx = Math.floor(topLeftX / 256);
    const maxTx = Math.floor((topLeftX + w) / 256);
    const minTy = Math.floor(topLeftY / 256);
    const maxTy = Math.floor((topLeftY + h) / 256);

    let missingTiles = 0;

    for (let tx = minTx; tx <= maxTx; tx++) {
      for (let ty = minTy; ty <= maxTy; ty++) {
        if (ty < 0 || ty >= tilesCount) continue;
        const wrappedTx = ((tx % tilesCount) + tilesCount) % tilesCount;
        const screenX = Math.floor(tx * 256 - topLeftX);
        const screenY = Math.floor(ty * 256 - topLeftY);
        const key = `${this.zoom}/${wrappedTx}/${ty}`;

        const cached = this.tileCache.get(key);
        if (cached && cached.status === 'loaded') {
          ctx.drawImage(cached.img, screenX, screenY, 256, 256);
        } else {
          missingTiles++;
          this.drawOfflineGridTile(ctx, screenX, screenY);

          if (!cached && navigator.onLine) {
            const img = new Image();
            const entry = { status: 'loading', img };
            this.tileCache.set(key, entry);
            img.onload = () => {
              entry.status = 'loaded';
              this.redraw();
            };
            img.onerror = () => {
              if (!img.dataset.fallback) {
                img.dataset.fallback = 'osm';
                img.src = `https://tile.openstreetmap.org/${key}.png`;
              } else {
                entry.status = 'error';
                this.redraw();
              }
            };
            img.src = `https://a.basemaps.cartocdn.com/rastertiles/voyager/${key}.png`;
          }
        }
      }
    }

    // Draw Saved Home Pin anchor if present
    const home = this.getSavedHomePin();
    if (home && typeof home.lat === 'number' && typeof home.lng === 'number') {
      const hp = this.latLngToPixel(home.lat, home.lng, this.zoom);
      const hx = hp.x - topLeftX;
      const hy = hp.y - topLeftY;
      if (hx >= -30 && hx <= w + 30 && hy >= -30 && hy <= h + 30) {
        ctx.save();
        ctx.fillStyle = '#0f766e';
        ctx.beginPath();
        ctx.arc(hx, hy, 7, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = 'white';
        ctx.lineWidth = 2;
        ctx.stroke();
        ctx.font = 'bold 11px Arial, sans-serif';
        ctx.fillStyle = '#0f766e';
        ctx.fillText('🏠 Home', hx + 10, hy + 4);
        ctx.restore();
      }
    }

    // Draw Active Pickup Pin
    if (this.pinLat !== null && this.pinLng !== null) {
      const pp = this.latLngToPixel(this.pinLat, this.pinLng, this.zoom);
      const px = pp.x - topLeftX;
      const py = pp.y - topLeftY;
      this.drawGoogleStylePin(ctx, px, py);
    }

    // Draw GPS accuracy radius when the location came from geolocation.
    if (this.gpsAccuracy && this.pinLat !== null && this.pinLng !== null) {
      const pp = this.latLngToPixel(this.pinLat, this.pinLng, this.zoom);
      const px = pp.x - topLeftX;
      const py = pp.y - topLeftY;
      const metersPerPixel = 156543.03392 * Math.cos(this.pinLat * Math.PI / 180) / Math.pow(2, this.zoom);
      const radius = Math.max(4, this.gpsAccuracy / Math.max(metersPerPixel, 0.01));
      ctx.save();
      ctx.fillStyle = 'rgba(37, 99, 235, 0.12)';
      ctx.strokeStyle = 'rgba(37, 99, 235, 0.55)';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.arc(px, py, radius, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.restore();
    }

    // Status watermark (Offline grid vs Online OSM + Google Maps ready)
    ctx.save();
    ctx.fillStyle = !navigator.onLine ? 'rgba(180, 83, 9, 0.88)' : 'rgba(15, 23, 42, 0.72)';
    const badgeText = !navigator.onLine
      ? '⚡ Offline Pin Grid (Tap map to move pin)'
      : (missingTiles > 0 ? 'Loading map tiles... Tap anywhere to pin' : 'Tap/Click map to point pickup • Drag to pan');
    ctx.font = '11px Arial, sans-serif';
    const textW = ctx.measureText(badgeText).width + 16;
    ctx.beginPath();
    ctx.roundRect ? ctx.roundRect(10, h - 28, textW, 20, 6) : ctx.rect(10, h - 28, textW, 20);
    ctx.fill();
    ctx.fillStyle = '#ffffff';
    ctx.fillText(badgeText, 18, h - 14);
    ctx.restore();
  }

  drawOfflineGridTile(ctx, sx, sy) {
    ctx.save();
    // Base terrain
    ctx.fillStyle = '#f1f5f0';
    ctx.fillRect(sx, sy, 256, 256);

    // Subtle green park / vegetation patches
    ctx.fillStyle = '#dcfce7';
    ctx.fillRect(sx + 20, sy + 24, 72, 54);
    ctx.fillRect(sx + 156, sy + 148, 76, 62);

    // Residential block footprints
    ctx.fillStyle = '#e2e8f0';
    ctx.fillRect(sx + 108, sy + 26, 42, 34);
    ctx.fillRect(sx + 168, sy + 26, 54, 38);
    ctx.fillRect(sx + 28, sy + 106, 56, 44);
    ctx.fillRect(sx + 106, sy + 104, 48, 42);
    ctx.fillRect(sx + 32, sy + 180, 62, 40);

    // Secondary streets
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 6;
    for (const pos of [88, 170]) {
      ctx.beginPath();
      ctx.moveTo(sx + pos, sy);
      ctx.lineTo(sx + pos, sy + 256);
      ctx.stroke();

      ctx.beginPath();
      ctx.moveTo(sx, sy + pos);
      ctx.lineTo(sx + 256, sy + pos);
      ctx.stroke();
    }

    // Main road artery
    ctx.strokeStyle = '#fde68a';
    ctx.lineWidth = 8;
    ctx.beginPath();
    ctx.moveTo(sx, sy + 16);
    ctx.lineTo(sx + 256, sy + 220);
    ctx.stroke();

    ctx.strokeStyle = '#cbd5e1';
    ctx.lineWidth = 1;
    ctx.strokeRect(sx, sy, 256, 256);
    ctx.restore();
  }

  drawGoogleStylePin(ctx, x, y) {
    ctx.save();
    // Shadow
    ctx.fillStyle = 'rgba(0,0,0,0.22)';
    ctx.beginPath();
    ctx.ellipse(x, y, 8, 3.5, 0, 0, Math.PI * 2);
    ctx.fill();

    // Red teardrop pin
    ctx.fillStyle = '#dc2626';
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.bezierCurveTo(x - 14, y - 14, x - 14, y - 32, x, y - 32);
    ctx.bezierCurveTo(x + 14, y - 32, x + 14, y - 14, x, y);
    ctx.fill();
    ctx.stroke();

    // Inner white dot
    ctx.fillStyle = '#ffffff';
    ctx.beginPath();
    ctx.arc(x, y - 20, 4.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  // ---------------- Core Pin Setter & Geocoding ----------------
  setPin(lat, lng, source, explicitLabel = '', shouldReverseGeocode = true) {
    if (isNaN(lat) || isNaN(lng)) return;

    if (source === 'map_pin' || source === 'offline_pin' || source === 'google_maps_link') {
      this.gpsAccuracy = null;
      if (this.locationWatchId !== undefined) {
        navigator.geolocation.clearWatch(this.locationWatchId);
        this.locationWatchId = undefined;
      }
    }

    this.pinLat = Number(lat.toFixed(6));
    this.pinLng = Number(lng.toFixed(6));
    this.locationSource = source || 'map_pin';

    if (source === 'map_pin' || source === 'offline_pin' || source === 'google_maps_link') {
      this.centerLat = this.pinLat;
      this.centerLng = this.pinLng;
      this.setStatusMessage('📍 Selected location updated. Pin moved to the new position.', 'success');
    }

    if (explicitLabel) {
      this.locationLabel = explicitLabel;
      this.formattedAddress = explicitLabel;
    } else if (!this.locationLabel || source !== 'cached_gps') {
      this.locationLabel = 'Selected pickup location';
      this.formattedAddress = this.locationLabel;
    }

    this.locationConfirmed = false;
    this.saveLastLocation(this.pinLat, this.pinLng, this.locationLabel, this.locationSource);
    this.syncFormFields();
    this.validatePilotArea(false);
    this.redraw();

    if (this.gmap && this.gmarker) {
      const pos = { lat: this.pinLat, lng: this.pinLng };
      this.gmarker.setPosition(pos);
      this.gmap.panTo(pos);
    }
    if (this.lmap && this.lmarker) {
      const pos = [this.pinLat, this.pinLng];
      this.lmarker.setLatLng(pos);
      this.lmap.panTo(pos);
      this.updateLeafletAccuracyCircle();
    }
    if (this.viewMode === 'gmaps_embed') {
      this.refreshGoogleEmbed();
    }

    if (shouldReverseGeocode && navigator.onLine && !explicitLabel) {
      this.reverseGeocode(this.pinLat, this.pinLng);
    }
  }

  async reverseGeocode(lat, lng) {
    if (window.google?.maps?.Geocoder) {
      try {
        const geocoder = new window.google.maps.Geocoder();
        const resolved = await new Promise((resolve) => {
          geocoder.geocode({ location: { lat, lng } }, (results, status) => {
            if (status === 'OK' && results && results[0]?.formatted_address) {
              resolve(results[0].formatted_address);
            } else {
              resolve(null);
            }
          });
        });
        if (resolved) {
          this.applyResolvedAddress(resolved);
          return;
        }
      } catch (e) {
        // Fall through to Nominatim
      }
    }

    try {
      const res = await fetch(
        `https://nominatim.openstreetmap.org/reverse?format=jsonv2&zoom=18&addressdetails=1&lat=${encodeURIComponent(lat)}&lon=${encodeURIComponent(lng)}`,
        { headers: { Accept: 'application/json' } }
      );
      if (!res.ok) return;
      const data = await res.json();
      if (data && data.display_name) {
        this.applyResolvedAddress(data.display_name);
      }
    } catch (e) {
      // Offline or rate-limited: coordinate label remains valid
    }
  }

  applyResolvedAddress(streetOrArea) {
    const houseInput = document.getElementById('house-number-input');
    const housePart = houseInput ? houseInput.value.trim() : '';
    const combined = housePart
      ? (streetOrArea.toLowerCase().startsWith(housePart.toLowerCase()) ? streetOrArea : `${housePart}, ${streetOrArea}`)
      : streetOrArea;
    this.baseResolvedAddress = streetOrArea;
    this.locationLabel = combined;
    this.formattedAddress = combined;
    if (houseInput && (!houseInput.value.trim() || houseInput.dataset.autofilled === 'true')) {
      houseInput.value = combined;
      houseInput.dataset.autofilled = 'true';
    }
    this.saveLastLocation(this.pinLat, this.pinLng, this.locationLabel, this.locationSource);
    this.syncFormFields();
    this.validatePilotArea(false);
  }

  async searchAddress(query) {
    const q = (query || '').trim();
    if (!q) return;

    const parsed = this.parseGoogleMapsOrCoords(q);
    if (parsed) {
      this.centerLat = parsed.lat;
      this.centerLng = parsed.lng;
      this.zoom = Math.max(this.zoom, 17);
      this.setPin(parsed.lat, parsed.lng, 'google_maps_link', '', true);
      this.setStatusMessage('Location pinned from Google Maps link.', 'success');
      return;
    }

    if (!navigator.onLine) {
      this.setStatusMessage('⚡ Offline: Address search requires internet. Tap the map grid, use GPS, or paste coordinates (lat, lng).', 'warning');
      return;
    }

    this.setStatusMessage('🔍 Searching exact address...', 'info');

    if (this.gmap && window.google?.maps?.Geocoder) {
      try {
        const geocoder = new window.google.maps.Geocoder();
        geocoder.geocode({ address: q }, (results, status) => {
          if (status === 'OK' && results?.[0]) {
            const location = results[0].geometry.location;
            const lat = location.lat();
            const lng = location.lng();
            this.centerLat = lat;
            this.centerLng = lng;
            this.zoom = 17;
            this.setPin(lat, lng, 'google_maps_link', results[0].formatted_address || q, false);
            this.setStatusMessage('📍 Exact Google address found. Drag the pin or tap the map to adjust.', 'success');
          } else {
            this.searchAddressWithOpenStreetMap(q);
          }
        });
        return;
      } catch (e) {
        // Fall through to OpenStreetMap search.
      }
    }

    await this.searchAddressWithOpenStreetMap(q);
  }

  async searchAddressWithOpenStreetMap(q) {
    try {
      const res = await fetch(
        `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=${encodeURIComponent(q)}`,
        { headers: { Accept: 'application/json' } }
      );
      if (!res.ok) throw new Error('Search error');
      const items = await res.json();
      if (items && items.length > 0) {
        const hit = items[0];
        const lat = parseFloat(hit.lat);
        const lng = parseFloat(hit.lon);
        this.centerLat = lat;
        this.centerLng = lng;
        this.zoom = 17;
        this.setPin(lat, lng, 'map_pin', hit.display_name || q, false);
        this.setStatusMessage('📍 Map moved to searched location. Drag or click to adjust pin.', 'success');
      } else {
        this.setStatusMessage('Location not found. Try a broader area name or paste exact coordinates.', 'warning');
      }
    } catch (e) {
      this.setStatusMessage('Could not search right now. Use GPS, coordinates, or tap directly on the offline map.', 'warning');
    }
  }

  attachControls() {
    document.getElementById('btn-current-location')?.addEventListener('click', () => this.detectCurrentLocation(false));
    document.getElementById('btn-pick-on-map')?.addEventListener('click', () => this.enablePointerPickMode());
    document.getElementById('btn-mode-interactive')?.addEventListener('click', () => this.setViewMode('interactive'));
    document.getElementById('btn-mode-gmaps')?.addEventListener('click', () => this.setViewMode('gmaps_embed'));

    document.getElementById('btn-search-loc')?.addEventListener('click', () => {
      const input = document.getElementById('location-search-input');
      this.searchAddress(input?.value || '');
    });

    document.getElementById('location-search-input')?.addEventListener('keydown', (event) => {
      if (event.key === 'Enter') {
        event.preventDefault();
        this.searchAddress(event.currentTarget.value);
      }
    });

    document.getElementById('btn-zoom-in')?.addEventListener('click', () => this.changeZoom(1));
    document.getElementById('btn-zoom-out')?.addEventListener('click', () => this.changeZoom(-1));

    document.getElementById('btn-save-home-pin')?.addEventListener('click', () => {
      if (this.pinLat === null || this.pinLng === null) {
        this.setStatusMessage('Choose or search for a location before saving a home pin.', 'warning');
        return;
      }
      localStorage.setItem(this.HOME_PIN_KEY, JSON.stringify({
        lat: this.pinLat,
        lng: this.pinLng,
        label: this.locationLabel || '',
        saved_at: new Date().toISOString()
      }));
      this.updateHomePinButton();
      this.setStatusMessage('🏠 Home pin saved on this device.', 'success');
    });

    document.getElementById('btn-use-home-pin')?.addEventListener('click', () => {
      const home = this.getSavedHomePin();
      if (!home || typeof home.lat !== 'number' || typeof home.lng !== 'number') return;
      this.centerLat = home.lat;
      this.centerLng = home.lng;
      this.setPin(home.lat, home.lng, 'saved_pin', home.label || '', false);
      this.setStatusMessage('🏠 Saved home pin selected.', 'success');
    });

    document.getElementById('btn-use-registered-address')?.addEventListener('click', () => {
      const address = document.getElementById('registered-address-text')?.textContent?.trim() || '';
      this.locationLabel = address;
      this.formattedAddress = address;
      this.locationSource = 'registered_address';
      this.pinLat = null;
      this.pinLng = null;
      this.gpsAccuracy = null;
      this.locationConfirmed = true;
      this.saveLastLocation(this.centerLat, this.centerLng, address, 'registered_address');
      this.syncFormFields();
      this.redraw();
      if (address && navigator.onLine) this.geocodeRegisteredAddress(address);
      this.setStatusMessage(address ? `🏠 Registered address: ${address}` : 'No registered address is available.', address ? 'success' : 'warning');
    });

    document.getElementById('btn-confirm-location')?.addEventListener('click', () => {
      this.confirmCurrentLocation();
    });

    document.getElementById('house-number-input')?.addEventListener('input', (event) => {
      const housePart = event.currentTarget.value.trim();
      const base = this.baseResolvedAddress || this.locationLabel || '';
      if (housePart && base && !base.startsWith('Pinned Location')) {
        const cleanBase = base.replace(/^.*?,\s*(?=.*)/, (m) => m);
        this.applyResolvedAddress(this.baseResolvedAddress || base);
      } else if (housePart) {
        this.locationLabel = housePart;
        this.formattedAddress = housePart;
        this.syncFormFields();
        this.validatePilotArea(false);
      }
    });
  }

  confirmCurrentLocation() {
    this.locationConfirmed = true;
    const confirmedInput = document.getElementById('location_confirmed');
    if (confirmedInput) confirmedInput.value = 'true';
    this.syncFormFields();
    if (this.pinLat !== null && this.pinLng !== null) {
      this.setStatusMessage(
        'Collection location confirmed. Ready to submit request.',
        'success'
      );
    } else {
      this.setStatusMessage('✅ Registered address confirmed for collection.', 'success');
    }
  }

  updateHomePinButton() {
    const home = this.getSavedHomePin();
    const useButton = document.getElementById('btn-use-home-pin');
    if (useButton) useButton.style.display = home ? 'inline-block' : 'none';
  }

  detectCurrentLocation(showLoading = false) {
    if (!navigator.geolocation) {
      this.setStatusMessage('Current-location access is not supported by this browser.', 'warning');
      return;
    }
    if (!window.isSecureContext) {
      this.setStatusMessage('GPS requires a secure HTTPS connection. Please enter your pickup address manually if location access is unavailable.', 'warning');
      return;
    }
    if (showLoading) {
      this.setStatusMessage(
        navigator.onLine
          ? '📍 Locating your fresh, high-accuracy position...'
          : '⚡ Offline mode: locating from device GPS. Internet is not required.',
        'info'
      );
    }

    const applyPosition = (position, refine = false) => {
      const lat = position.coords.latitude;
      const lng = position.coords.longitude;
      this.gpsAccuracy = position.coords.accuracy || null;
      this.centerLat = lat;
      this.centerLng = lng;
      this.zoom = Math.max(this.zoom, 16);
      this.setPin(lat, lng, navigator.onLine ? 'gps' : 'offline_gps', '', true);

      if (this.gpsAccuracy) {
        const accuracy = Math.round(this.gpsAccuracy);
        const quality = accuracy <= 30 ? 'High accuracy' : (accuracy <= 100 ? 'Good accuracy' : 'Approximate accuracy');
        this.setStatusMessage(`📍 ${quality}: within ${accuracy} m. Drag the pin to adjust if needed.`, accuracy <= 100 ? 'success' : 'warning');
      }

      if (refine && this.gpsAccuracy && this.gpsAccuracy <= 30 && this.locationWatchId !== undefined) {
        navigator.geolocation.clearWatch(this.locationWatchId);
        this.locationWatchId = undefined;
      }
    };

    navigator.geolocation.getCurrentPosition(
      (position) => {
        applyPosition(position, false);

        if (position.coords.accuracy && position.coords.accuracy > 50) {
          if (this.locationWatchId !== undefined) navigator.geolocation.clearWatch(this.locationWatchId);
          this.locationWatchId = navigator.geolocation.watchPosition(
            (refined) => applyPosition(refined, true),
            () => {},
            { enableHighAccuracy: true, timeout: 15000, maximumAge: 0 }
          );
          setTimeout(() => {
            if (this.locationWatchId !== undefined) {
              navigator.geolocation.clearWatch(this.locationWatchId);
              this.locationWatchId = undefined;
            }
          }, 30000);
        }
      },
      (error) => {
        const messages = {
          1: 'Location permission was denied. Allow location access or search/tap the map instead.',
          2: 'Your fresh location is unavailable. Check GPS/Wi-Fi and try again.',
          3: 'Location request timed out. Move near a window or enable GPS, then try again.'
        };
        this.setStatusMessage(messages[error.code] || 'Could not get your location.', 'warning');
      },
      { enableHighAccuracy: true, timeout: 20000, maximumAge: 0 }
    );
  }

  parseGoogleMapsOrCoords(query) {
    const value = String(query || '').trim();
    const coordMatch = value.match(/(-?\d+(?:\.\d+)?)\s*[,.]\s*(-?\d+(?:\.\d+)?)/);
    if (coordMatch) {
      const lat = parseFloat(coordMatch[1]);
      const lng = parseFloat(coordMatch[2]);
      if (lat >= -90 && lat <= 90 && lng >= -180 && lng <= 180) return { lat, lng };
    }

    const queryMatch = value.match(/[?&](?:q|query)=(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/);
    if (queryMatch) {
      const lat = parseFloat(queryMatch[1]);
      const lng = parseFloat(queryMatch[2]);
      if (lat >= -90 && lat <= 90 && lng >= -180 && lng <= 180) return { lat, lng };
    }

    const atMatch = value.match(/@(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/);
    if (atMatch) {
      const lat = parseFloat(atMatch[1]);
      const lng = parseFloat(atMatch[2]);
      if (lat >= -90 && lat <= 90 && lng >= -180 && lng <= 180) return { lat, lng };
    }
    return null;
  }

  refreshGoogleEmbed() {
    const frame = document.getElementById('gmaps-embed-frame');
    if (!frame) return;
    const lat = this.pinLat !== null ? this.pinLat : this.centerLat;
    const lng = this.pinLng !== null ? this.pinLng : this.centerLng;
    frame.src = `https://maps.google.com/maps?q=${encodeURIComponent(`${lat},${lng}`)}&z=${this.zoom}&output=embed`;
  }

  setViewMode(mode) {
    // Visible map removed per user preference; location is handled via high-accuracy GPS & address search.
    this.viewMode = 'search_gps';
  }

  enablePointerPickMode() {
    this.pickMode = true;
    this.setViewMode('interactive');
    const pickBtn = document.getElementById('btn-pick-on-map');
    if (pickBtn) pickBtn.classList.add('active');

    const mapEls = [
      document.getElementById('leaflet-map-container'),
      document.getElementById('google-js-map-container'),
      this.canvas
    ];
    mapEls.forEach((el) => {
      if (el) el.style.cursor = 'crosshair';
    });
    if (this.gmap) {
      this.gmap.setOptions({ draggableCursor: 'crosshair' });
    }
    this.setStatusMessage(
      '🎯 Pointer selection active: Click anywhere on the map to place your pickup pin, or drag the marker to adjust.',
      'info'
    );
  }

  initLeafletMap() {
    const container = document.getElementById('leaflet-map-container');
    if (!container || !window.L) return;

    const lat = this.pinLat !== null ? this.pinLat : this.centerLat;
    const lng = this.pinLng !== null ? this.pinLng : this.centerLng;

    if (this.lmap) {
      this.lmap.invalidateSize();
      this.lmap.setView([lat, lng], this.zoom);
      if (this.lmarker) this.lmarker.setLatLng([lat, lng]);
      this.updateLeafletAccuracyCircle();
      return;
    }

    this.lmap = window.L.map(container, {
      center: [lat, lng],
      zoom: this.zoom,
      zoomControl: true
    });

    const primaryLayer = window.L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png', {
      maxZoom: 19,
      attribution: '&copy; OpenStreetMap &copy; CARTO'
    });
    let switchedFallback = false;
    primaryLayer.on('tileerror', () => {
      if (switchedFallback) return;
      switchedFallback = true;
      window.L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; OpenStreetMap contributors'
      }).addTo(this.lmap);
    });
    primaryLayer.addTo(this.lmap);

    this.lmarker = window.L.marker([lat, lng], { draggable: true }).addTo(this.lmap);
    this.lmap.on('click', (e) => {
      this.setPin(e.latlng.lat, e.latlng.lng, 'map_pin', '', true);
    });
    this.lmarker.on('dragend', (e) => {
      const pos = e.target.getLatLng();
      this.setPin(pos.lat, pos.lng, 'map_pin', '', true);
    });
    this.lmap.on('zoomend', () => {
      this.zoom = this.lmap.getZoom();
    });

    this.updateLeafletAccuracyCircle();
    setTimeout(() => this.lmap && this.lmap.invalidateSize(), 100);
  }

  updateLeafletAccuracyCircle() {
    if (!this.lmap || !window.L) return;
    if (this.laccuracyCircle) {
      this.lmap.removeLayer(this.laccuracyCircle);
      this.laccuracyCircle = null;
    }
    if (this.gpsAccuracy && this.pinLat !== null && this.pinLng !== null) {
      this.laccuracyCircle = window.L.circle([this.pinLat, this.pinLng], {
        radius: this.gpsAccuracy,
        color: '#2563eb',
        fillColor: '#2563eb',
        fillOpacity: 0.12,
        weight: 1
      }).addTo(this.lmap);
    }
  }

  initGoogleMapsJs() {
    const key = window.WASTE_GOOGLE_MAPS_API_KEY;
    if (!key) return;

    if (window.google?.maps) {
      if (!this.gmap) this.createGoogleJsMap();
      else {
        const pos = { lat: this.pinLat !== null ? this.pinLat : this.centerLat, lng: this.pinLng !== null ? this.pinLng : this.centerLng };
        this.gmap.setCenter(pos);
        this.gmap.setZoom(this.zoom);
        if (this.gmarker) this.gmarker.setPosition(pos);
      }
      return;
    }

    if (document.getElementById('waste-google-maps-script')) return;
    window.gm_authFailure = () => {
      this.useGoogleJsApi = false;
      const googleJsContainer = document.getElementById('google-js-map-container');
      if (googleJsContainer) googleJsContainer.style.display = 'none';
      if (this.canvas) this.canvas.style.display = 'block';
      this.setStatusMessage('⚠️ Google Maps API key rejected or billing not enabled. Using interactive OpenStreetMap fallback.', 'warning');
      setTimeout(() => this.redraw(), 0);
    };
    window._initWasteGoogleMap = () => this.createGoogleJsMap();
    const script = document.createElement('script');
    script.id = 'waste-google-maps-script';
    script.src = `https://maps.googleapis.com/maps/api/js?key=${encodeURIComponent(key)}&libraries=places&callback=_initWasteGoogleMap`;
    script.async = true;
    script.defer = true;
    script.onerror = () => {
      this.useGoogleJsApi = false;
      if (this.canvas) this.canvas.style.display = 'block';
      this.setStatusMessage('⚠️ Could not load Google Maps script. Using interactive fallback map.', 'warning');
      setTimeout(() => this.redraw(), 0);
    };
    document.head.appendChild(script);
  }

  createGoogleJsMap() {
    const container = document.getElementById('google-js-map-container');
    if (!container || !window.google?.maps) return;

    const pos = { lat: this.pinLat !== null ? this.pinLat : this.centerLat, lng: this.pinLng !== null ? this.pinLng : this.centerLng };
    this.gmap = new window.google.maps.Map(container, {
      center: pos,
      zoom: this.zoom,
      mapTypeControl: true,
      streetViewControl: false,
      fullscreenControl: true,
      gestureHandling: 'greedy'
    });
    this.gmarker = new window.google.maps.Marker({ position: pos, map: this.gmap, draggable: true, title: 'Selected pickup location' });
    this.gmap.addListener('click', (event) => this.setPin(event.latLng.lat(), event.latLng.lng(), 'map_pin', '', true));
    this.gmarker.addListener('dragend', (event) => this.setPin(event.latLng.lat(), event.latLng.lng(), 'map_pin', '', true));
  }
  updateModeUI() {
    const gmBtn = document.getElementById('btn-mode-gmaps');
    if (gmBtn) {
      gmBtn.title = navigator.onLine ? 'Preview pin in Google Maps' : 'Requires internet connection';
    }
  }

  setStatusMessage(msg, type = 'info') {
    const el = document.getElementById('location-status-msg');
    if (!el) return;
    const styles = {
      success: { bg: '#f0fdf4', color: '#166534', border: '#86efac' },
      warning: { bg: '#fffbeb', color: '#92400e', border: '#fde68a' },
      info: { bg: '#eff6ff', color: '#1e40af', border: '#bfdbfe' }
    };
    const st = styles[type] || styles.info;
    el.style.background = st.bg;
    el.style.color = st.color;
    el.style.borderColor = st.border;
    el.textContent = msg;
    el.style.display = 'block';
  }

  syncFormFields() {
    const latInput = document.getElementById('latitude');
    const lngInput = document.getElementById('longitude');
    const accInput = document.getElementById('location_accuracy');
    const formattedInput = document.getElementById('formatted_address');
    const labelInput = document.getElementById('location_label');
    const sourceInput = document.getElementById('location_source');
    const urlInput = document.getElementById('maps_url');
    const confirmedInput = document.getElementById('location_confirmed');

    const coordsBadge = document.getElementById('selected-coords-display');
    const accBadge = document.getElementById('selected-accuracy-display');
    const confirmedBadge = document.getElementById('location-confirmed-badge');
    const gmapsLink = document.getElementById('open-in-gmaps-link');
    const labelPreview = document.getElementById('selected-address-preview');

    const hasCoords = this.pinLat !== null && this.pinLng !== null;
    const mapsUrl = hasCoords ? `https://www.google.com/maps?q=${this.pinLat.toFixed(6)},${this.pinLng.toFixed(6)}` : '';

    if (latInput) latInput.value = hasCoords ? String(this.pinLat) : '';
    if (lngInput) lngInput.value = hasCoords ? String(this.pinLng) : '';
    if (accInput) accInput.value = (this.gpsAccuracy !== null && this.gpsAccuracy !== undefined) ? String(Math.round(this.gpsAccuracy)) : '';
    if (formattedInput) formattedInput.value = this.formattedAddress || this.locationLabel || '';
    if (labelInput) labelInput.value = this.locationLabel || '';
    if (sourceInput) sourceInput.value = this.locationSource || 'registered_address';
    if (urlInput) urlInput.value = mapsUrl;
    if (confirmedInput) confirmedInput.value = this.locationConfirmed ? 'true' : 'false';

    if (accBadge) {
      if (this.gpsAccuracy !== null && this.gpsAccuracy !== undefined && hasCoords) {
        const meters = Math.round(this.gpsAccuracy);
        accBadge.textContent = `📡 Device GPS Accuracy: ±${meters} m (drag pin to your exact house if needed)`;
        accBadge.style.display = 'block';
      } else {
        accBadge.style.display = 'none';
      }
    }

    if (confirmedBadge) {
      if (this.locationConfirmed) {
        confirmedBadge.textContent = '✅ Location confirmed for pickup';
        confirmedBadge.style.color = '#15803d';
      } else {
        confirmedBadge.textContent = 'Pending confirmation — adjust pin if needed, then click Confirm.';
        confirmedBadge.style.color = '#64748b';
      }
    }

    if (coordsBadge) {
      if (hasCoords) {
        const sourceBadges = {
          gps: 'Current GPS location detected',
          offline_gps: 'Offline GPS location detected',
          map_pin: 'Pinned pickup location',
          offline_pin: 'Offline pickup location',
          google_maps_link: 'Google Maps location selected',
          saved_pin: 'Saved home pin selected',
          cached_gps: 'Last known GPS location'
        };
        const tag = sourceBadges[this.locationSource] || 'Pickup location selected';
        coordsBadge.textContent = tag;
      } else {
        coordsBadge.textContent = 'Using Registered Address';
      }
    }

    if (labelPreview) {
      labelPreview.textContent = this.locationLabel || 'No street label resolved yet';
    }

    if (gmapsLink) {
      if (hasCoords) {
        gmapsLink.href = mapsUrl;
        gmapsLink.style.display = 'inline-flex';
      } else {
        const regAddr = document.getElementById('registered-address-text')?.textContent?.trim() || '';
        gmapsLink.href = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(regAddr)}`;
        gmapsLink.style.display = regAddr ? 'inline-flex' : 'none';
      }
    }
  }

  async geocodeRegisteredAddress(address) {
    try {
      const res = await fetch(
        `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=${encodeURIComponent(address)}`,
        { headers: { Accept: 'application/json' } }
      );
      if (!res.ok) return;
      const items = await res.json();
      if (items && items.length) {
        this.centerLat = parseFloat(items[0].lat);
        this.centerLng = parseFloat(items[0].lon);
        this.zoom = 16;
        if (this.lmap) this.lmap.setView([this.centerLat, this.centerLng], this.zoom);
        if (this.gmap) {
          this.gmap.setCenter({ lat: this.centerLat, lng: this.centerLng });
          this.gmap.setZoom(this.zoom);
        }
        this.redraw();
      }
    } catch (e) {
      // Keep the generic canvas fallback and registered address label.
    }
  }

  isPilotAreaLocation() {
    const registered = document.getElementById('registered-address-text')?.textContent?.trim() || '';
    const text = `${registered} ${this.locationLabel || ''}`.toLowerCase();
    const compact = text.replace(/[^a-z0-9]/g, '');
    return compact.includes('mosalehosahalli') || compact.includes('mhalli') || compact.includes('mosalehosahalli');
  }

  validatePilotArea(showAlert = false) {
    const allowed = this.isPilotAreaLocation();
    const submitButton = document.querySelector('#collectionForm button[type="submit"]');
    if (submitButton) submitButton.disabled = !allowed;

    if (!allowed) {
      this.setStatusMessage(
        '🚫 Collection service is not started for this location yet. Coverage is expanding soon. During this trial, submissions are limited to Mosalehosahalli / MH Halli.',
        'warning'
      );
      if (showAlert) {
        alert('Collection service is not started for this location yet. Coverage is expanding soon. Please use a Mosalehosahalli / MH Halli location during this trial period.');
      }
    }
    return allowed;
  }
}

window.pickupLocationPicker = new PickupLocationPicker();
