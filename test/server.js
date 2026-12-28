// Testserver: liefert die gebaute Seite aus und führt skript/Code.gs mit nachgebauten Google-Diensten aus. Sendet keine echten Mails.
const http=require('http'),fs=require('fs'),path=require('path'),vm=require('vm');
const mails=[],cache={},props={}; let kaputt=false;
const ctx={console,MailApp:{sendEmail:m=>{if(kaputt)throw Error('Mail');mails.push(m)}},CacheService:{getScriptCache:()=>({get:k=>cache[k],put:(k,v)=>{cache[k]=v}})},LockService:{getScriptLock:()=>({waitLock(){},releaseLock(){}})},PropertiesService:{getScriptProperties:()=>({getProperty:k=>props[k],setProperty:(k,v)=>{props[k]=v}})},ContentService:{MimeType:{JSON:1},createTextOutput:t=>({t,setMimeType(){return this}})}};
vm.createContext(ctx);vm.runInContext(fs.readFileSync(path.join(__dirname,'../skript/Code.gs'),'utf8'),ctx);
const ROOT=process.argv[2],art={html:'text/html; charset=utf-8',css:'text/css',js:'text/javascript',woff2:'font/woff2'};
http.createServer((q,r)=>{const u=new URL(q.url,'http://x');
 if(u.pathname==='/exec'){let b='';q.on('data',d=>b+=d).on('end',()=>{const p=Object.fromEntries(new URLSearchParams(b));r.setHeader('Access-Control-Allow-Origin','*');r.end(ctx.doPost({parameter:p}).t)});return}
 if(u.pathname==='/mails'){r.end(JSON.stringify(mails));return} if(u.pathname==='/kaputt'){kaputt=u.search==='?1';r.end('ok');return}
 let f=path.join(ROOT,u.pathname);if(f.endsWith('/'))f+='index.html';if(!fs.existsSync(f)){r.statusCode=404;r.end();return}r.setHeader('Content-Type',art[f.split('.').pop()]||'text/plain');r.end(fs.readFileSync(f))}).listen(8932);
