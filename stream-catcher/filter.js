// Manifests and whole files only. Individual HLS/DASH segments (.ts, .m4s) are
// deliberately excluded: there are hundreds per video and yt-dlp fetches them
// itself once it has the manifest. Catching them would just bury the useful hit.
const MEDIA_RE = /\.(m3u8|mpd|mp4|webm|m4v|mov|mkv|flv)(\?|#|$)/i;

function isMedia(url) {
  return MEDIA_RE.test(url);
}

if (typeof module !== "undefined") module.exports = { isMedia };
