const CACHE_NAME = 'ls-shell-v1';
const STATIC_ASSETS = [
  '/',
  '/index.html',
  '/manifest.webmanifest',
  '/icons/icon.svg',
  '/icons/icon-192.png',
  '/icons/icon-512.png',
];

const NETWORK_FIRST_PATHS = [
  '/api/v2/subjects',
  '/api/v2/notifications',
  '/api/v2/allure/runs',
];

// Matches /api/v2/subjects/*/reports/traceability
const TRACEABILITY_PATTERN = /^\/api\/v2\/subjects\/[^/]+\/reports\/traceability$/;

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(STATIC_ASSETS))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

function isNetworkFirstRequest(url) {
  const pathname = new URL(url).pathname;

  // Check exact matches
  if (NETWORK_FIRST_PATHS.includes(pathname)) return true;

  // Check traceability pattern
  if (TRACEABILITY_PATTERN.test(pathname)) return true;

  return false;
}

function isMutatingMethod(method) {
  return ['POST', 'PUT', 'PATCH', 'DELETE'].includes(method.toUpperCase());
}

self.addEventListener('fetch', (event) => {
  const { request } = event;
  const url = new URL(request.url);

  // Only handle same-origin requests
  if (url.origin !== self.location.origin) return;

  // Never cache mutating methods
  if (isMutatingMethod(request.method)) return;

  // Network-first for API endpoints
  if (isNetworkFirstRequest(request.url)) {
    event.respondWith(
      fetch(request)
        .then((response) => {
          // Cache successful responses
          if (response.ok) {
            const responseClone = response.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(request, responseClone));
          }
          return response;
        })
        .catch(() => caches.match(request))
    );
    return;
  }

  // Cache-first for static assets
  event.respondWith(
    caches.match(request).then((cached) => {
      if (cached) return cached;
      return fetch(request).then((response) => {
        if (response.ok) {
          const responseClone = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(request, responseClone));
        }
        return response;
      });
    })
  );
});