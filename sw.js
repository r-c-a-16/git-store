// الشبكة أولاً، والنسخة المحفوظة عند انقطاع الإنترنت
const CACHE="git-store-v1";
self.addEventListener("fetch",e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=="GET"||u.origin!==location.origin||u.pathname.endsWith("admin.html"))return;
  e.respondWith(fetch(e.request).then(r=>{
    if(r.ok){const copy=r.clone();e.waitUntil(caches.open(CACHE).then(c=>c.put(e.request,copy)))}
    return r;
  }).catch(async()=>(await caches.match(e.request))||Response.error()));
});
