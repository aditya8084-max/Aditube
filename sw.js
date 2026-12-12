/* v11: HTML hamesha network se fresh aaye, purani cached file na chale */
self.addEventListener('install',function(){self.skipWaiting()});
self.addEventListener('activate',function(e){e.waitUntil(self.clients.claim())});
self.addEventListener('fetch',function(e){
  var r=e.request;
  if(r.mode==='navigate'||/\.html(\?|$)/.test(r.url)){e.respondWith(fetch(r.url,{cache:'reload'}).catch(function(){return fetch(r)}))}
  else e.respondWith(fetch(r));
});
