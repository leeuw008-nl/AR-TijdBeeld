# Ommerschans stalcomplex – afzonderlijke proefreconstructie

Deze branch is uitsluitend bedoeld voor een controleerbare proefversie. Het bestaande model en de app-assets worden niet overschreven.

## Bronnen
- `Hoofdgebouw-Ommerschans.pdf`: historische bouwtekening, plattegrond, doorsneden en historische afbeeldingen.
- `ommerschans_stalcomplex_vormstudie.glb`: bestaand conceptueel massamodel.

## Vastgelegde eisen
- Gevelopeningen (ramen, deuren en poort) reconstrueren op basis van de historische aanzichten; geen gelijkmatig herhaalde standaardopeningen.
- De veranda heeft een aantoonbaar lager gelegen dakvlak dan het hoofddak en een zichtbare constructieve dikte.
- Binnenmuren, stalverdelingen en afzonderlijke ruimten volgen de plattegrond.
- Bestaande vier vleugels, dakvormen en hoekverbindingen blijven uitgangspunt; details worden alleen toegevoegd als de tekeningen ze ondersteunen.
- Geen wijziging van het bestaande GLB of `app/src/main/assets/ommerschans.glb`.

## Werkwijze
Eerst worden de bron-PDF en het bestaande GLB automatisch geïnspecteerd. De inspectie wordt als GitHub Actions-artifact bewaard. Daarna wordt op deze branch een afzonderlijk proef-GLB opgebouwd en gecontroleerd voordat het ter beoordeling wordt aangeboden.
