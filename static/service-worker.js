const CACHE_NAME = 'expenses-v1';
const ASSETS = [
  '/',
  '/static/manifest.webmanifest',
  // '/static/icons/icon-192.png',
  // '/static/icons/icon-512.png'
  // add other static CSS/JS routes you need cached
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS)));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(self.clients.claim());
});

self.addEventListener('fetch', e => {
  e.respondWith(
    caches.match(e.request).then(r => r || fetch(e.request).catch(() => caches.match('/')))
  );
});
