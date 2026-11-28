from pathlib import Path
import re

path = Path("www/index.html")
if not path.exists():
    raise SystemExit("Nu există www/index.html")

html = path.read_text(encoding="utf-8")

start_fn = """async function startNavigation() {
  if (!routePoints.length) {
    setStatus("Calculează mai întâi traseul.", "bad");
    openDrawer();
    return;
  }
  if (!window.TruckGPSLocation) {
    setStatus("Modulul GPS nu este încărcat.", "bad");
    return;
  }
  if (gpsWatch !== null) {
    await TruckGPSLocation.clearWatch(gpsWatch);
    gpsWatch = null;
  }
  navigationActive = true;
  followMode = true;
  offRouteCount = 0;
  currentProgress = 0;
  previousGPS = null;
  speedWarningTriggered = false;
  $("followButton").classList.add("active");
  $("maneuverProgressBar").style.width = "0%";
  $("maneuverProgressLabel").textContent = "APROPIERE DE MANEVRĂ";
  setStatus("Solicit accesul la GPS...", "good");
  try {
    gpsWatch = await TruckGPSLocation.watchPosition(
      processGPS,
      e => setStatus("EROARE GPS: " + (e.message || e), "bad"),
      { enableHighAccuracy: true, maximumAge: 1000, timeout: 20000 }
    );
    setStatus("GPS conectat. Navigație activă!", "good");
    speak("Navigație pornită. Drum bun!");
  } catch (e) {
    navigationActive = false;
    gpsWatch = null;
    setStatus("EROARE GPS: " + (e.message || e), "bad");
  }
}"""

stop_fn = """function stopNavigation() {
  navigationActive = false;
  if (gpsWatch !== null) {
    TruckGPSLocation.clearWatch(gpsWatch).catch(console.error);
    gpsWatch = null;
  }
  rerouteInProgress = false;
  offRouteCount = 0;
  stopSpeech();
  $("hazardBanner").classList.remove("show");
  $("gpsInfo").textContent = "Navigație oprită";
  $("speed").textContent = "0";
  $("liveStatus").textContent = "● GPS READY";
  setStatus("Navigație oprită.", "bad");
}"""

location_fn = """async function useCurrentLocation() {
  if (!window.TruckGPSLocation) {
    setStatus("Modulul GPS nu este încărcat.", "bad");
    return;
  }
  setStatus("Solicit poziția GPS...");
  try {
    const p = await TruckGPSLocation.getCurrentPosition({
      enableHighAccuracy: true,
      timeout: 20000,
      maximumAge: 0
    });
    const lat = p.coords.latitude;
    const lng = p.coords.longitude;
    $("origin").value = lat + "," + lng;
    lastPosition = p;
    if (!gpsMarker) createTruckMarker(lat, lng);
    else gpsMarker.setLatLng([lat, lng]);
    map.setView([lat, lng], 17);
    $("gpsInfo").textContent = "GPS activ • ±" + Math.round(p.coords.accuracy) + " m";
    $("liveStatus").textContent = "● GPS LIVE";
    if (camerasEnabled) loadCameras(lat, lng, true);
    setStatus("Poziția GPS a fost găsită!", "good");
  } catch (e) {
    setStatus("EROARE GPS: " + (e.message || e), "bad");
  }
}"""

def replace_function(source, name, next_name, replacement):
    pattern = re.compile(
        r"function\s+" + re.escape(name) + r"\s*\([^)]*\)\s*\{.*?(?=function\s+" +
        re.escape(next_name) + r"\s*\()",
        re.S
    )
    result, count = pattern.subn(lambda _: replacement + "\n", source, count=1)
    if count != 1:
        raise SystemExit("Nu am găsit funcția " + name + " în HTML. Build oprit în siguranță.")
    return result

html = replace_function(html, "startNavigation", "stopNavigation", start_fn)
html = replace_function(html, "stopNavigation", "recenterMap", stop_fn)
html = replace_function(html, "useCurrentLocation", "toggleDayNight", location_fn)

if 'src="gps-bridge.js"' not in html:
    marker = "<script>\nconst API_KEY="
    if marker not in html:
        raise SystemExit("Nu am găsit începutul scriptului principal. Build oprit.")
    html = html.replace(
        marker,
        '<script src="gps-bridge.js"></script>\n<script>\nconst API_KEY=',
        1
    )

path.write_text(html, encoding="utf-8")
print("Puntea GPS a fost integrată în HTML.")
