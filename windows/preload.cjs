const {contextBridge,ipcRenderer}=require('electron');
contextBridge.exposeInMainWorld('cocoaNative',Object.freeze({open:()=>ipcRenderer.invoke('cocoa:open'),save:(name,bytes)=>ipcRenderer.invoke('cocoa:save',name,bytes)}));
