TRUCKGPS PRO - ANDROID APK

Acest pachet folosește codul HTML primit din repository-ul Truckgps-Pro1.
Fișierul sursă `Index.html.` a fost redenumit în `www/index.html` pentru a fi recunoscut de Capacitor.

PAȘI:
1. Încarcă în rădăcina repository-ului GitHub toate fișierele și folderele din acest ZIP.
   Structura necesară în rădăcina repository-ului:
   - package.json
   - capacitor.config.json
   - www/index.html
   - .github/workflows/android.yml
2. Confirmă că ramura principală se numește `main`.
3. Deschide GitHub > repository > Actions.
4. Alege "Build TruckGPS Pro APK" > "Run workflow".
   Alternativ, workflow-ul pornește automat după un push pe main.
5. Când apare bifă verde, deschide rularea, mergi la Artifacts și descarcă `TruckGPS-Pro-APK`.
6. Dezarhivează artifact-ul și instalează `app-debug.apk` pe Android.

NOTĂ:
- Acesta este un APK debug pentru testare, nu o versiune semnată pentru Play Store.
- GPS-ul, permisiunile de localizare și comportamentul vocal trebuie testate pe telefon după instalare.
- Codul HTML original și funcțiile sale au fost păstrate; nu s-a verificat funcționarea serviciilor externe/API în aplicația nativă.
