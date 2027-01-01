// The toolbar button. Safari loads this when the button is clicked and when the
// browser starts, then unloads it again. Blocking doesn't depend on it: youtube.js
// always runs, and only "off" has to be registered.
const OFF = {
  id: 'off', js: ['off.js'], matches: browser.runtime.getManifest().host_permissions,
  runAt: 'document_start', world: 'MAIN', allFrames: true, persistAcrossSessions: true,
};
const isOn = async () => (await browser.storage.local.get({ on: true })).on;

async function apply(on) {
  const name = on ? 'on' : 'off';
  await browser.action.setIcon({ path: { 16: `${name}-16.png`, 32: `${name}-32.png`, 48: `${name}-48.png`, 64: `${name}-64.png` } });
  await browser.action.setTitle({ title: `Ad Blocker is ${name}` });
  const registered = (await browser.scripting.getRegisteredContentScripts({ ids: [OFF.id] })).length > 0;
  if (!on && !registered) await browser.scripting.registerContentScripts([OFF]);
  if (on && registered) await browser.scripting.unregisterContentScripts({ ids: [OFF.id] });
  await browser.declarativeNetRequest.updateEnabledRulesets(on ? { enableRulesetIds: ['watch'] } : { disableRulesetIds: ['watch'] });
}

browser.action.onClicked.addListener(async (tab) => {
  const on = !(await isOn());
  await browser.storage.local.set({ on });
  await apply(on);
  if (tab?.id != null) browser.tabs.reload(tab.id);
  // The rules for all other sites live in the content blocker, which the app's side switches
  await browser.runtime.sendNativeMessage('local.adblocker', { on });
});
browser.runtime.onInstalled.addListener(async () => apply(await isOn()));
browser.runtime.onStartup.addListener(async () => apply(await isOn()));
