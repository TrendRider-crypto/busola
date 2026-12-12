// Busola Nawigator: service worker tylko po to, żeby Chrome mógł zainstalować Nawigator jako aplikację.
// Niczego nie zapisuje w pamięci podręcznej: każda strona i każde dane idą zawsze prosto z sieci.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => { e.respondWith(fetch(e.request)); });
