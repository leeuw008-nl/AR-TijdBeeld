De broninspectie wordt uitgebreid met de volledige geometrie-inventaris en een ongewijzigde kopie van het concept-GLB. Deze bestanden blijven uitsluitend in het inspectie-artifact; het bronmodel wordt niet aangepast.

Vervolgstap: de zuidvleugel is als afzonderlijke proefgeometrie ingedeeld met vertrekken, bergplaatsen, echte deuropeningen en twee trappen, op basis van de plattegrond op pagina 1. De nieuwe indeling vervangt de eerdere generieke, gelijkmatig verdeelde stalboxwanden in de vier buitenvleugels. De geometrie blijft voorlopig en wordt na rendercontrole verder ingemeten.


## Broncontrole afgeronde hoeken – 2 december 2026

De originele bouwtekening (pagina 1, plattegrond) is rechtstreeks uit het GitHub Actions-artifact op hoge resolutie gecontroleerd. De eerdere proefcode bevatte hoekmaten die niet overeenkomen met de maatlijnen op de tekening. Die maten mogen dus niet als gevalideerd worden beschouwd en de proefgeometrie is niet geschikt voor beoordeling als correcte reconstructie.

Afleesbare maatlijnen bij de buitenhoeken:
- Noordwest: terugligging boven en links circa 5,26 m; de hoek bevat meerdere afzonderlijke schuine binnenwanden en bergplaatsen (o.a. 8, 9, 10 en 11), plus een getekende trap.
- Noordoost: bovenzijde 4,30 m en rechterzijde 5,36 m; diagonale hoekwand circa 5,80 m; meerdere binnenwanden vormen afzonderlijke bergplaatsen (70–73) en een trap.
- Zuidwest: linkerzijde 5,35 m en onderzijde 5,20 m; meerdere schuine binnenwanden vormen bergplaatsen 22–25; een trap is ingetekend.
- Zuidoost: rechterzijde 5,34 m en onderzijde 5,57 m; diagonale hoekwand circa 5,80 m; binnenwanden vormen bergplaatsen 53–56 en een trap.

Belangrijk voor de volgende modelleeriteratie:
1. Niet vier identieke eenvoudige afschuiningen toepassen.
2. Per hoek de buitenste diagonale gevel en alle afzonderlijke schuine binnenwanden uit de plattegrond modelleren.
3. De wandopeningen en aansluitingen naar de binnenplaats exact op de tekening leggen; de doorgang moet de getekende deurbreedte behouden.
4. De hoekcompartimenten als echte ruimten modelleren, niet als decoratieve diagonale lijntjes.
5. Eerst de volledige plattegrond op schaal kalibreren aan de gedrukte maatlijnen. De eerdere 92 m / 1160 px-transformatie in de proefscript is niet bewezen en wordt niet als maatbasis gebruikt.

Het bestaande bron-GLB en de app-assets blijven ongewijzigd. De huidige proef-GLB wordt niet gepresenteerd als correcte eindversie. Eerst volgt een maatvaste vectortracering van de vier hoeken, daarna pas een nieuwe afzonderlijke GLB-proef en rendercontrole.
