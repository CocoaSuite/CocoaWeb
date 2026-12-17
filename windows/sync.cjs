const fs=require('node:fs'), path=require('node:path');
const source=path.join(__dirname,'../web/index.html');
let html=fs.readFileSync(source,'utf8').replace('<link rel="manifest" href="./manifest.webmanifest">','').replace('<link rel="apple-touch-icon" href="./icon-192.png">','').replace('<script>if("serviceWorker" in navigator && location.protocol!=="file:")navigator.serviceWorker.register("./sw.js").catch(console.warn);</script>','');
fs.writeFileSync(path.join(__dirname,'index.html'),html);
