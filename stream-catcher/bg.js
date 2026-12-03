if (typeof importScripts === "function") importScripts("filter.js"); // Chrome only; Firefox loads filter.js via manifest

const key = tabId => `t${tabId}`;

const clear = tabId => {
  chrome.storage.session.remove(key(tabId));
  chrome.action.setBadgeText({ tabId, text: "" });
};

chrome.webRequest.onSendHeaders.addListener(
  async ({ tabId, url, requestHeaders }) => {
    if (tabId < 0 || !isMedia(url)) return;

    const k = key(tabId);
    const { [k]: hits = [] } = await chrome.storage.session.get(k);
    if (hits.some(h => h.url === url)) return;

    const header = name =>
      (requestHeaders.find(h => h.name.toLowerCase() === name) || {}).value || "";

    hits.push({
      url,
      referer: header("referer"),
      ua: header("user-agent"),
      cookie: header("cookie"),
      t: Date.now()
    });
    // ponytail: last 50 per tab, plenty for one page. Raise if a site fans out more.
    await chrome.storage.session.set({ [k]: hits.slice(-50) });
    chrome.action.setBadgeText({ tabId, text: String(hits.length) });
  },
  { urls: ["<all_urls>"] },
  ["requestHeaders", "extraHeaders"]
);

// Navigating the tab to a new video wipes the previous video's links, so the
// popup only ever shows what the page in front of you actually requested.
chrome.tabs.onUpdated.addListener((tabId, changeInfo) => {
  if (changeInfo.url) clear(tabId);
});

chrome.tabs.onRemoved.addListener(clear);

chrome.runtime.onMessage.addListener((msg, sender, respond) => {
  if (msg.clear) { clear(msg.tabId); respond(true); }
});
