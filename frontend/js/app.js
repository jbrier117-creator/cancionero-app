const installButton = document.getElementById("installButton");
const searchInput = document.getElementById("searchInput");
const songList = document.getElementById("songList");
let deferredPrompt;

window.addEventListener("beforeinstallprompt", e => {
  e.preventDefault();
  deferredPrompt = e;
  installButton.style.display = "inline-flex";
});

installButton?.addEventListener("click", async () => {
  if (!deferredPrompt) return;
  deferredPrompt.prompt();
  const { outcome } = await deferredPrompt.userChoice;
  if (outcome === "accepted") {
    installButton.style.display = "none";
  }
  deferredPrompt = null;
});

searchInput?.addEventListener("input", () => {
  const query = searchInput.value.trim().toLowerCase();
  document.querySelectorAll("#songList li").forEach(item => {
    const text = item.textContent.toLowerCase();
    item.style.display = text.includes(query) ? "block" : "none";
  });
});

async function fetchSongs() {
  try {
    const response = await fetch("/api/songs");
    if (!response.ok) {
      songList.innerHTML = "<li>No se pudieron cargar las canciones.</li>";
      return;
    }
    const songs = await response.json();
    songList.innerHTML = songs.map(song => `<li><strong>${song.title}</strong><p>${song.artist || "Artista desconocido"}</p></li>`).join("");
  } catch (error) {
    songList.innerHTML = "<li>Error de red. Intenta de nuevo.</li>";
  }
}

if (songList) {
  fetchSongs();
}

if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("/sw.js");
}
