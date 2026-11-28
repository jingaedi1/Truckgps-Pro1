import { Geolocation } from '@capacitor/geolocation';

const isNative = () => !!window.Capacitor?.isNativePlatform?.();

async function ensurePermission() {
  if (!isNative()) return;
  let permission = await Geolocation.checkPermissions();
  if (permission.location !== 'granted') {
    permission = await Geolocation.requestPermissions();
  }
  if (permission.location !== 'granted') {
    throw new Error(
      'Permisiunea GPS nu este acordată. Intră în Setări Android → Aplicații → TruckGPS Pro → Permisiuni → Locație și permite locația precisă.'
    );
  }
}

window.TruckGPSLocation = {
  async getCurrentPosition(options = {}) {
    await ensurePermission();
    const settings = {
      enableHighAccuracy: true,
      timeout: 20000,
      maximumAge: 0,
      ...options
    };
    if (isNative()) return await Geolocation.getCurrentPosition(settings);
    return await new Promise((resolve, reject) => {
      if (!navigator.geolocation) {
        reject(new Error('GPS indisponibil în acest browser.'));
        return;
      }
      navigator.geolocation.getCurrentPosition(resolve, reject, settings);
    });
  },

  async watchPosition(success, error, options = {}) {
    await ensurePermission();
    const settings = {
      enableHighAccuracy: true,
      timeout: 20000,
      maximumAge: 1000,
      ...options
    };
    if (isNative()) {
      return await Geolocation.watchPosition(settings, (position, err) => {
        if (err) {
          if (error) error(err);
          return;
        }
        if (position && success) success(position);
      });
    }
    return navigator.geolocation.watchPosition(success, error, settings);
  },

  async clearWatch(id) {
    if (id === null || id === undefined) return;
    if (isNative()) await Geolocation.clearWatch({ id });
    else if (navigator.geolocation) navigator.geolocation.clearWatch(id);
  }
};
