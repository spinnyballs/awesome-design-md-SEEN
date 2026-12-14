const { app, BrowserWindow, shell } = require('electron');
const path = require('path');
function create() {
  const win = new BrowserWindow({ width: 1440, height: 900, title: 'DESIGN.md mixer', autoHideMenuBar: true, webPreferences: { contextIsolation: true } });
  win.webContents.setWindowOpenHandler(({ url }) => { shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => { if (!url.startsWith('file:')) { e.preventDefault(); shell.openExternal(url); } });
  win.loadFile(path.join(__dirname, 'index.html'));
}
app.whenReady().then(create);
app.on('window-all-closed', () => app.quit());
