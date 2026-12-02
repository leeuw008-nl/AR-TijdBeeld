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

## Codecontrole maatvoering en hoekreconstructie – 2 december 2026

Bij controle van de actuele bouwscriptversie blijkt dat de bestaande proefcode de plattegrond nog niet maatvast kan reconstrueren:

- De globale omzetting gebruikt `PLAN_SCALE = 92 / 1160` en een vast middelpunt (610, 600), terwijl in dezelfde code de hoek- en binnenwandcoördinaten uit andere uitsneden worden aangeleverd. Er is geen aantoonbare transformatie tussen die verschillende uitsneden en het globale plan.
- De zuidvleugel gebruikt daarnaast een tweede pixeltransformatie (`south_plan_point`) die eerst pixelcoördinaten doorrekent naar de globale omzetting. De code documenteert niet met welke controlemaat deze omzetting is gevalideerd.
- De vier buitenhoeken worden momenteel alleen als één diagonaal gevelsegment per hoek opgebouwd. De binnenzijde bestaat uit twee korte diagonale segmenten met standaard 1,4 m opening. Dit is niet de getekende reeks schuine binnenwanden, bergplaatsen en trappen.
- De inventaris van het huidige bron-GLB bevestigt dat de vier hoofdvleugels nog rechthoekige blokken zijn; er zijn daarin geen afzonderlijke hoekvertrekken of binnenwanden aanwezig.

Conclusie: de huidige proef-GLB en de bestaande hoekcode zijn niet geschikt als maatvaste reconstructie. Er wordt geen nieuwe hoekgeometrie op basis van deze coördinaten gebouwd. Eerst moet één eenduidig assenstelsel voor de volledige plattegrond worden vastgelegd en met meerdere onafhankelijke gedrukte maatlijnen worden gecontroleerd. Daarna worden de vier hoekuitsneden afzonderlijk gevectoriseerd in datzelfde assenstelsel, inclusief buitenwand, alle binnenwanden, deurbreedtes en trappen. Het bron-GLB en de app-assets blijven onaangeroerd.
