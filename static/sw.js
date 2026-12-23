const CACHE_NAME = 'waste-helper-v4.3';
const TILE_CACHE_NAME = 'waste-helper-tiles-v2';
const STATIC_ASSETS = [
  '/',
  '/awareness',
  '/classification',
  '/schedules',
  '/request',
  '/manifest.json',
  '/static/css/modern-theme.css',
  '/static/icons/waste-recycling.svg',
  '/static/images/wet-organic.jpg',
  '/static/images/dry-recyclables.jpg',
  '/static/images/hazardous-batteries.jpg',
  '/static/images/e-waste.jpg',
  '/static/images/other-rejects.jpg',
  '/static/js/i18n.js',
  '/static/js/offline-sync.js',
  '/static/js/notifications.js',
  '/static/js/ai-widget.js',
  '/static/js/location-picker.js'
];

// Install Event: Cache Core Resources
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      console.log('[ServiceWorker] Pre-caching static assets');
      return cache.addAll(STATIC_ASSETS).catch((err) => {
        console.warn('[ServiceWorker] Some pre-cache assets could not be loaded immediately:', err);
      });
    }).then(() => self.skipWaiting())
  );
});

// Activate Event: Clean old caches
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames.map((name) => {
          if (name !== CACHE_NAME && name !== TILE_CACHE_NAME) {
            console.log('[ServiceWorker] Removing old cache:', name);
            return caches.delete(name);
          }
        })
      );
    }).then(() => self.clients.claim())
  );
});

// Fetch Event: Network-first with cache fallback
self.addEventListener('fetch', (event) => {
  // Only handle GET requests
  if (event.request.method !== 'GET') return;

  const url = new URL(event.request.url);

  // Cache OpenStreetMap & Carto map tiles for offline neighborhood map viewing
  if (url.hostname.endsWith('tile.openstreetmap.org') || url.hostname.endsWith('basemaps.cartocdn.com')) {
    event.respondWith(
      caches.open(TILE_CACHE_NAME).then((cache) => {
        return cache.match(event.request).then((cachedTile) => {
          const networkFetch = fetch(event.request).then((networkResponse) => {
            if (networkResponse && networkResponse.status === 200) {
              cache.put(event.request, networkResponse.clone());
            }
            return networkResponse;
          }).catch(() => cachedTile || new Response('', { status: 504 }));
          return cachedTile || networkFetch;
        });
      })
    );
    return;
  }

  // Never cache login, dashboard, feedback, or OTP pages: these contain
  // session-specific content and must always be fetched from the server.
  const privatePages = new Set([
    '/user-login', '/register', '/user-dashboard', '/verify-otp',
    '/forgot-password', '/reset-password', '/change-password', '/add-email'
  ]);
  if (url.pathname.startsWith('/api/') || url.pathname.startsWith('/admin') ||
      url.pathname.startsWith('/portal-admin') || privatePages.has(url.pathname)) {
    return;
  }

  event.respondWith(
    fetch(event.request)
      .then((networkResponse) => {
        if (networkResponse && networkResponse.status === 200 && !networkResponse.redirected) {
          const responseToCache = networkResponse.clone();
          caches.open(CACHE_NAME).then((cache) => {
            cache.put(event.request, responseToCache);
          });
        }
        return networkResponse;
      })
      .catch(() => {
        // Network failed (offline) -> serve from cache
        return caches.match(event.request).then((cachedResponse) => {
          if (cachedResponse) {
            return cachedResponse;
          }
          // Fallback to home page if navigating
          if (event.request.mode === 'navigate') {
            return caches.match('/');
          }
          return new Response('Network offline', { status: 503, statusText: 'Service Unavailable' });
        });
      })
  );
});
