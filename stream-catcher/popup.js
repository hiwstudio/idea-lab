const HELPER = "http://127.0.0.1:8756";

// Referer falls back to the page URL: some players send no Referer at all, and
// an empty one is worse than none — hotlink-protected CDNs 403 every segment.
const jobFor = (h, tab) => ({
  url: h.url,
  referer: h.referer || tab.url,
  ua: h.ua,
  cookie: h.cookie,
  name: (tab.title || "video").replace(/[^\w \-]+/g, "").trim().slice(0, 80) || "video"
});

const cmdFor = job => [
  "yt-dlp",
  job.referer ? `--referer "${job.referer}"` : "",
  job.ua ? `--user-agent "${job.ua}"` : "",
  job.cookie ? `--add-header "Cookie: ${job.cookie}"` : "",
  `-o "${job.name}.%(ext)s"`,
  `"${job.url}"`
].filter(Boolean).join(" ");

const kindOf = url =>
  /\.m3u8/i.test(url) ? "HLS" : /\.mpd/i.test(url) ? "DASH" : "FILE";

// A MASTER playlist lists renditions (#EXT-X-STREAM-INF) plus the audio group,
// so yt-dlp merges video+audio by itself. A SINGLE playlist is one stream only:
// download that alone and you get video with no sound (or audio with no video).
async function label(url) {
  if (!/\.m3u8/i.test(url)) return null;
  try {
    const text = await (await fetch(url, { credentials: "include" })).text();
    return text.includes("#EXT-X-STREAM-INF");
  } catch {
    return null;
  }
}

const msg = (text, isErr) => {
  const el = document.getElementById("msg");
  el.textContent = text;
  el.className = isErr ? "err" : "";
};

(async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  document.getElementById("clear").onclick = async () => {
    await chrome.runtime.sendMessage({ clear: true, tabId: tab.id });
    window.close();
  };

  const k = `t${tab.id}`;
  const { [k]: hits = [] } = await chrome.storage.session.get(k);
  if (!hits.length) return;

  const list = document.getElementById("list");
  list.className = "";
  list.innerHTML = "";

  hits.sort((a, b) =>
    (kindOf(a.url) === "FILE") - (kindOf(b.url) === "FILE") || b.t - a.t);

  for (const h of hits) {
    const job = jobFor(h, tab);

    const div = document.createElement("div");
    div.className = "hit";
    div.innerHTML =
      `<div class="row"><span class="kind"></span>` +
      `<button class="dl">Download</button><button class="cp">Copy</button></div>` +
      `<div class="url"></div>`;
    div.querySelector(".kind").textContent = kindOf(h.url);
    div.querySelector(".url").textContent = h.url;

    div.querySelector(".dl").onclick = async () => {
      try {
        const res = await fetch(`${HELPER}/dl`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(job)
        });
        msg(res.ok ? "Downloading — see the yt-dlp window." : "Helper refused the job.", !res.ok);
      } catch {
        msg("Helper not running — start start-helper.bat", true);
      }
    };

    div.querySelector(".cp").onclick = async () => {
      await navigator.clipboard.writeText(cmdFor(job));
      msg("Command copied.");
    };

    list.appendChild(div);

    label(h.url).then(isMaster => {
      if (isMaster === null) return;
      div.querySelector(".kind").textContent =
        kindOf(h.url) + (isMaster ? " — MASTER, use this one" : " — SINGLE stream, needs muxing");
      if (isMaster) div.classList.add("master");
    });
  }
})();
