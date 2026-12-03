const assert = require("assert");
const { isMedia } = require("./filter.js");

// catches manifests and whole files, with or without query strings
assert(isMedia("https://cdn.x.com/hls/master.m3u8"));
assert(isMedia("https://cdn.x.com/dash/manifest.mpd?token=abc"));
assert(isMedia("https://cdn.x.com/video.mp4"));
assert(isMedia("https://cdn.x.com/clip.webm#t=10"));

// ignores segments (hundreds per video, yt-dlp fetches them from the manifest)
assert(!isMedia("https://cdn.x.com/hls/seg00123.ts"));
assert(!isMedia("https://cdn.x.com/dash/chunk-4.m4s"));

// ignores everything that merely mentions a media word
assert(!isMedia("https://x.com/player.js"));
assert(!isMedia("https://x.com/mp4/watch"));
assert(!isMedia("https://x.com/style.css"));

console.log("filter ok");
