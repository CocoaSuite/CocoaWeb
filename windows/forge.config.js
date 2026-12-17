const path=require('node:path');
module.exports={packagerConfig:{asar:true,icon:path.join(__dirname,'icon.ico'),executableName:'CocoaWeb'},makers:[{name:'@electron-forge/maker-squirrel',config:{name:'CocoaWeb',setupExe:'CocoaWeb-Setup.exe',setupIcon:path.join(__dirname,'icon.ico')}}]};
