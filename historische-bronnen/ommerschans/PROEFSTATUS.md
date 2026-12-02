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

## Volledige plattegrond opnieuw gecontroleerd – 2 december 2026

De volledige hoge-resolutiescan van pagina 1 is nu opnieuw bekeken, niet alleen de vier hoekuitsneden. De plattegrond staat op het onderste deel van het blad en toont het volledige vierzijdige complex, alle vier de hoekpartijen, de lange vleugels, de binnenplaats en de afzonderlijke ruimten. De eerder bekeken hoekuitsneden zijn dus onderdeel van één samenhangende plattegrond.

De tekening vermeldt bij figuur 2 een schaalnotitie van 1:200. Die notitie is een nuttige onafhankelijke controle, maar is op zichzelf nog geen pixel-naar-meterkalibratie: de scan-/PDF-afmetingen en de exacte eindpunten van meerdere maatlijnen moeten eerst worden gecontroleerd. De huidige proefcode gebruikt een niet-onderbouwde 92 m / 1160 px-schaal en een willekeurig gekozen planmiddelpunt; die transformatie wordt verworpen.

De juiste vervolgstap is nu vastgelegd als meetprocedure:
1. Gebruik uitsluitend pixelcoördinaten uit de originele volledige pagina-1-scan (3660 × 6002 px), niet uit afzonderlijk herschaalde hoekuitsneden.
2. Leg de twee assen vast langs de horizontale en verticale hoofdrichtingen van de plattegrond; bepaal oorsprong op één reproduceerbaar snijpunt van de hoofdassen.
3. Meet ten minste drie onafhankelijke, duidelijk leesbare maatlijnen verspreid over het plan, waaronder één horizontale en één verticale maat. Controleer of de daaruit berekende schaalfactoren onderling overeenkomen.
4. Gebruik de schaalnotitie 1:200 als kruiscontrole op de scanmaat, niet als vervanging van de maatlijncontrole.
5. Pas na die controle worden de buitencontour en de vier hoekuitsneden in één gedeeld coördinatenstelsel gevectoriseerd.

Er is in deze stap nog geen schaalfactor of totale gebouwmaat als bewezen vastgelegd. De volledige tekening maakt de benodigde meetankers zichtbaar, maar een nieuwe GLB op basis van een nog onbewezen schaal zou dezelfde fout herhalen. Bronmodel en app-assets blijven ongewijzigd.


## Meetankers op originele scan gelokaliseerd – 2 december 2026

De volgende controle is uitgevoerd op de originele pagina-1-scan (3660 × 6002 px), met uitsneden die rechtstreeks uit die scan zijn gemaakt. De maatteksten zijn daardoor niet afkomstig uit afzonderlijk herschaalde hoekbestanden.

Op de zuidelijke vleugel en de zuidhoeken zijn nu meerdere leesbare maatankers teruggevonden:
- Zuidwestelijke hoek: verticale maat 6,20 m; daarnaast zijn maattekens bij de schuine hoekwanden zichtbaar.
- Zuidoostelijke hoek: verticale maat 5,70 m; de schuine buitenwand is gemaatvoerd op 5,54 m; daarnaast staat bij de binnenste schuine wand 4,80 m.
- In het middendeel van de zuidvleugel zijn de horizontale maatteksten 45,60 m en 45,75 m leesbaar. In het centrale doorgangsdeel staat ook 20,63 m.

Dit is een verbetering ten opzichte van de vorige stap: er zijn nu concrete, leesbare maatankers om op de originele scan te lokaliseren. Het is echter nog geen afgeronde pixelkalibratie. Voor elk anker moeten de twee exacte maatlijn-eindpunten in de volledige scan worden vastgelegd; vervolgens moeten de pixelafstanden worden berekend en vergeleken. Ook moet worden gecontroleerd of de maat 45,60/45,75 m werkelijk de bedoelde maatlijn over de volledige getekende afstand betreft en niet een deelmaat.

Daarom is er nog geen definitieve px/m-factor vastgesteld en is er geen GLB gegenereerd. De huidige proefgeometrie blijft buiten gebruik voor maatvaste conclusies. Het oorspronkelijke GLB en de app-assets blijven ongewijzigd.


## Eerste maatlijn-eindpunten op scan gepositioneerd – 2 december 2026

De zuidvleugel is nu als uitsnede uit de originele scan (niet herschaald) op pixelcoördinaten onderzocht. De twee lange horizontale maatlijnen zijn als kandidaat-meetankers gelokaliseerd. Coördinaten hieronder zijn benaderde posities van de maatlijn-eindpunten in het volledige scanraster; de oorsprong linksboven is (0,0):

- Maattekst 45,60 m: westelijk eindpunt circa (580, 5065), oostelijk eindpunt circa (1760, 5065). Gemeten pixelafstand circa 1180 px, dus circa 25,88 px/m.
- Maattekst 45,75 m: westelijk eindpunt circa (1850, 5065), oostelijk eindpunt circa (3050, 5065). Gemeten pixelafstand circa 1200 px, dus circa 26,23 px/m.

Deze twee uitkomsten verschillen ongeveer 1,4%. Dat is te groot om zonder nader onderzoek als één uniforme schaal te accepteren. De scan vertoont lichte perspectief-/vervormingsinvloed en de exacte snijpunten van de maatlijn met de hulplijnen moeten nog op pixelniveau worden verfijnd. De huidige waarden zijn daarom kandidaatmetingen, geen gevalideerde kalibratie.

De eerstvolgende controle is de onafhankelijke verticale maatvoering bij de zuidwest- en zuidoosthoek op hetzelfde volledige scanraster te lokaliseren. Daarna kan worden vastgesteld of sprake is van scanvervorming, een verkeerd gekozen maatlijn-eindpunt of een interpretatiefout in de maattekst. Tot die tijd blijft elke definitieve px/m-factor en nieuwe GLB achterwege. Het bron-GLB en de app-assets blijven ongewijzigd.


## Verticale zuidhoekmaten opnieuw gelezen – 2 december 2026

Bij vergroting van de originele scan zijn de verticale maatteksten opnieuw gecontroleerd. Dit corrigeert een eerdere onjuiste lezing:

- Zuidwest: de verticale buitenmaat leest **6,20 m**. De maatlijn loopt langs de buitenzijde links van bergplaats 22.
- Zuidoost: de verticale buitenmaat rechts leest **6,34 m** (niet 5,70 m). De tekst **5,70 m** staat binnen de vleugel bij bergplaats 56 en is een andere maat.
- Zuidoost: de ondermaat leest **5,37 m**; de diagonale maat is **5,54 m**; de maat bij de binnenste schuine wand leest **4,80 m**.

De maatlijn-eindpunten zijn in deze controle nog niet nauwkeurig genoeg vastgelegd om px/m te berekenen. Een eerste visuele pixelmeting van de twee verticale buitenmaten lijkt bovendien niet dezelfde schaal op te leveren als de eerder onderzochte horizontale maatlijnen. Dat kan wijzen op perspectief-/scanvervorming, maar ook op een nog verkeerd gekozen eindpunt. Ik trek daarom geen schaalconclusie uit deze benaderingen.

Belangrijk: de eerder genoteerde kandidaatmetingen 45,60 m en 45,75 m blijven onbevestigd; de huidige zuidelijke uitsneden laten ook andere maatteksten zien, waaronder 47,80 m en 47,95 m. Deze lange maatlijnen moeten dus opnieuw vanaf de originele scan worden geïdentificeerd voordat ze voor kalibratie gebruikt worden. Er is geen nieuwe GLB gemaakt en het bron-GLB en de app-assets zijn ongewijzigd.


## Onafhankelijke verticale controle op volledige scan – 2 december 2026

De uitsneden van de zuidwest- en zuidoosthoek zijn met template matching teruggeplaatst op de originele pagina-1-scan. Daarmee zijn de uitsnedecoördinaten herleidbaar naar hetzelfde scanraster van 3660 × 6002 px; de uitsneden zelf zijn 2× vergroot, maar de meting hieronder is op de originele scan gedaan.

Kandidaat-eindpunten van de verticale buitenmaatlijnen:
- Zuidwest, maattekst 6,20 m: maatlijn ongeveer op x=290 px, van y=5060 tot y=5250 px. Pixelafstand circa 190 px; voorlopige lokale schaal circa 30,6 px/m.
- Zuidoost, maattekst 6,34 m: maatlijn ongeveer op x=3375 px, van y=5250 tot y=5390 px. Pixelafstand circa 140 px; voorlopige lokale schaal circa 22,1 px/m.

De lokale schaalverschillen zijn zeer groot (ongeveer 28%). De verticale maatlijnen zijn dus geen bevestiging van één uniforme px/m-factor. Mogelijke oorzaken zijn een verkeerd geïdentificeerd maatlijn-eindpunt, sterke papier-/scanvervorming of een verkeerde interpretatie van één van de maatteksten. De tekening is fotografisch/gescand en toont zichtbare randvervorming; daarom moet eerst de geometrische vervorming van het blad worden onderzocht en de maatlijn-eindpunten nauwkeuriger worden vastgesteld.

Conclusie: de eerdere globale pixelkalibratie blijft verworpen. De scan kan niet zonder rectificatie als één uniform metrisch raster worden gebruikt. De volgende stap is het bepalen van de blad-/tekenvlakvervorming met rechte referentielijnen en de schaalnotitie 1:200, gevolgd door herhaalde meting van meerdere maatlijnen in verschillende delen van het blad. Er wordt nog geen nieuwe GLB gemaakt; het oorspronkelijke GLB en de app-assets blijven ongewijzigd.


## Controle op blad- en tekenvlakvervorming – 2 december 2026

De originele scan (3660 × 6002 px) is opnieuw onderzocht met lange rechte lijnen in het plangebied. Dit is een controle van de geometrische vorm, niet van de metrische schaal.

Waarnemingen uit de lijnanalyse:
- Een lange horizontale lijn langs de zuidelijke buitenzijde is circa 2452 px lang en heeft in de scan een helling van praktisch 0°.
- Lange verticale hoofdstructuurlijnen hebben hellingen van ongeveer 0,1° tot 0,2° ten opzichte van verticaal.
- De hoofdstructuur is dus in het scanraster vrijwel haaks en de lange lijnen blijven recht. In deze controle is geen aanwijzing gevonden voor een sterke trapeziumvervorming van het tekenvlak die het eerder berekende schaalverschil van circa 28% kan verklaren.

Dit betekent dat de eerdere hypothese van sterke perspectiefvervorming niet is aangetoond en niet als verklaring mag worden gebruikt. De afwijkende verticale schaaluitkomsten zijn waarschijnlijker het gevolg van onjuist gekozen maatlijn-eindpunten of het verwarren van buitenmaat- en binnenmaatlijnen. De eerdere verticale pixelafstanden van circa 190 px en 140 px zijn daarom niet geldig als schaalmetingen.

De maatvoering wordt opnieuw geïnterpreteerd vanaf de volledige scan. Daarbij worden alleen maatlijnen gebruikt waarvan beide eindpunten zichtbaar aansluiten op de bijbehorende hulplijnen. Een maattekst die dicht bij een ruimte staat, wordt niet automatisch aan de buitencontour gekoppeld. De schaalnotitie 1:200 blijft een onafhankelijke kruiscontrole.

Er is nog geen definitieve px/m-factor vastgesteld. Er wordt geen GLB gegenereerd totdat minimaal drie goed geïdentificeerde maatlijnen in beide hoofdrichtingen onderling overeenkomen. Het bron-GLB en de app-assets blijven ongewijzigd.


## Heridentificatie zuidelijke maatlijnen – correctie op eerdere metingen – 2 december 2026

De zuidelijke strook van de originele pagina-1-scan is opnieuw bekeken op volledige resolutie. Daarbij zijn de maatteksten en hun positie ten opzichte van de maatlijnen gecontroleerd. De eerdere verticale interpretaties van **6,20 m** en **6,34 m** waren onjuist: die getallen zijn niet de buitenmaten van de zuidhoeken. De maatvoering die bij de zuidelijke buitenhoeken hoort, leest **5,35 m links** en **5,34 m rechts**. De eerdere pixelafstanden van 190 px en 140 px mogen dus niet met 6,20 m en 6,34 m worden gedeeld.

De zuidelijke maatketen laat nu onderling bruikbare controleparen zien:
- Zuidwest buitenzijde: verticaal **5,35 m**; onderzijde **5,20 m**.
- Zuidoost buitenzijde: verticaal **5,34 m**; onderzijde **5,37 m**.
- De maatlijnlengten van deze vier korte buitenmaten zijn op het originele scanraster visueel circa **135–140 px**. Dat geeft een lokale indicatie van ongeveer **25,2–26,2 px/m**. De vier metingen zijn daarmee onderling consistent binnen de nauwkeurigheid waarmee de dunne maatlijn-eindpunten in deze scan kunnen worden aangewezen.

De twee lange horizontale maten boven de zuidvleugel blijven leesbaar als **45,60 m** en **45,75 m**. De eerder opgegeven kandidaatpixelafstanden van circa 1180 en 1200 px komen overeen met ongeveer **25,9 en 26,2 px/m**. Dit sluit aan bij de korte zuidelijke controlematen; het eerdere verschil van circa 28% kwam voort uit het koppelen van verkeerde maatteksten aan de buitenmaatlijnen, niet uit aangetoonde sterke perspectiefvervorming.

**Voorlopige conclusie:** de zuidelijke strook ondersteunt een schaal in de orde van **26 px/m**. Dit is nog geen definitieve kalibratie van het hele blad: de exacte eindpunten moeten nog nauwkeuriger worden vastgelegd en minstens één onafhankelijke verticale maatlijn elders op het plan moet dezelfde schaal bevestigen. De schaalnotitie 1:200 blijft een kruiscontrole. De eerdere beweringen dat de zuidwest- en zuidoost-buitenmaten 6,20 m en 6,34 m waren, zijn hiermee expliciet ingetrokken.

Er is nog geen nieuwe GLB gemaakt. Het oorspronkelijke GLB, de app-assets en de bestaande proefbestanden zijn niet gewijzigd.


## Onafhankelijke verticale schaalcontrole – 2 december 2026

De originele pagina-1-scan is opnieuw bekeken op volledige resolutie, nu gericht op de westelijke vleugel. Daar staat een verticale maatketen langs de stalvakken. De maattekst **45,60 m** is in deze zone zichtbaar en vormt een kandidaat voor een onafhankelijke verticale controle naast de horizontale zuidvleugelmaten 45,60 m en 45,75 m.

Belangrijke beperking: de dunne maatlijn en de exacte aansluiting op de eindmarkeringen zijn in de huidige scanweergave nog niet betrouwbaar genoeg af te bakenen om een reproduceerbaar pixelinterval te publiceren. Ik tel deze verticale maat daarom nog niet mee als een geslaagde schaalcontrole. De eerdere schaalindicatie van circa 26 px/m blijft voorlopig uitsluitend ondersteund door de zuidelijke maatketen en de lange horizontale kandidaten.

Vervolg: de twee eindmarkeringen van de verticale 45,60 m-maatlijn op de originele rasterafbeelding afzonderlijk vastleggen en de pixelafstand berekenen. Daarna vergelijken met 45,60 m horizontaal. Als beide richtingen overeenkomen, kan een gemeenschappelijke schaalfactor worden vastgesteld; zo niet, dan moet eerst de scan/geometrische referentie worden onderzocht.

Er is geen GLB gegenereerd of gewijzigd. Het bronmodel en de app-assets blijven ongewijzigd.


## Hercontrole westelijke verticale maat – kandidaat 45,60 m ingetrokken – 2 december 2026

De westelijke vleugel is opnieuw onderzocht met uitsneden die rechtstreeks uit de originele scan (3660 × 6002 px) zijn gemaakt. De eerdere koppeling van de maattekst **45,60 m** aan een verticale maatlijn van de westvleugel kan niet worden bevestigd. De tekst staat in een zone met meerdere parallelle maat- en hulplijnen; de twee eindmarkeringen van een bijbehorende verticale maatlijn zijn niet eenduidig te volgen. Daarom wordt deze kandidaat ingetrokken als onafhankelijke verticale schaalcontrole.

In de volledige westelijke strook zijn wel andere lange maatteksten zichtbaar, waaronder **87,85 m** en **86,50 m** langs de lengterichting van de binnenplaats/hoofdstrook. Ook hiervoor zijn in deze stap de exacte eindpunten en de precieze maatlijnkoppeling nog niet bewezen. Ik gebruik deze waarden dus niet voor een pixel-per-meterberekening.

Correctie op de vorige statusparagraaf “Onafhankelijke verticale schaalcontrole”: er is géén aangetoonde verticale maatlijn van 45,60 m vastgesteld. De zuidelijke indicatie van circa 26 px/m blijft voorlopig; zij is nog niet onafhankelijk in de verticale richting bevestigd. Er wordt geen GLB gegenereerd totdat de maatlijnidentificatie en de schaalcontrole in beide hoofdrichtingen reproduceerbaar zijn.

Het bron-GLB, de app-assets en bestaande proefbestanden blijven ongewijzigd.


## Nieuwe kandidaat voor verticale maatcontrole: westvleugel 90,66 m – 2 december 2026

Na het intrekken van de onzekere 45,60 m-koppeling is de volledige westelijke vleugel opnieuw bekeken. In de maatketen langs de lange buitenzijde is de maattekst **90,66 m** zichtbaar. Deze maat lijkt betrekking te hebben op de lange lengterichting van de westelijke vleugel en is daarmee een betere kandidaat voor een onafhankelijke verticale controle dan de eerder gebruikte 45,60 m.

De maatlijn is in een uitsnede uit de originele scan zichtbaar over vrijwel de gehele lengte van de vleugel. De eindpunten zijn in deze stap echter nog niet nauwkeurig genoeg geïsoleerd om een betrouwbare pixelafstand te publiceren: de maatketen bevat meerdere tussenliggende hulplijnen, maatstrepen en aansluitingen bij de hoekpartijen. Een ruwe afstand uit de uitvergrote uitsnede zou daarom schijnnauwkeurigheid geven.

De status is dus:
- **90,66 m**: leesbare kandidaat-maattekst langs de westelijke lengterichting.
- Exacte twee eindpunten: nog te bevestigen op het originele scanraster.
- Pixelafstand en px/m: nog niet vastgesteld.
- De zuidelijke indicatie van circa 26 px/m blijft voorlopig en is nog niet onafhankelijk verticaal bevestigd.

Vervolg: de twee buitenste eindmarkeringen van de 90,66 m-maatketen afzonderlijk lokaliseren op de volledige scan en controleren of de maat werkelijk de volledige westelijke lengte omvat. Pas daarna wordt de pixelafstand berekend en met de zuidelijke maatankers vergeleken. Er wordt geen GLB gegenereerd; bron-GLB en app-assets blijven ongewijzigd.


## Controle verticale maatketen middenas – 90,66 m nog niet meetbaar – 2 december 2026

De centrale verticale maatketen is op de originele pagina-1-scan opnieuw vergroot onderzocht. De maattekst leest als **90,66 m** en staat langs de centrale noord-zuidrichting van het plan. Deze maatketen is duidelijker zichtbaar dan de eerder onderzochte westelijke 45,60 m-kandidaat.

De eindpunten zijn echter niet zonder interpretatie aan één maatlijn te koppelen. Aan de bovenzijde lopen meerdere horizontale constructie-, gevel- en hulplijnen dicht bij elkaar; aan de onderzijde kruist de maatketen eveneens meerdere lijnen en aansluitingen. De zichtbare markeringen kunnen daardoor niet met voldoende zekerheid als precies de twee eindmarkeringen van de 90,66 m-maat worden aangewezen. Een pixelafstand en px/m-uitkomst zouden op dit moment niet reproduceerbaar zijn.

Conclusie:
- 90,66 m is een leesbare kandidaat-maattekst bij de centrale verticale maatketen.
- De maatlijnkoppeling en beide exacte eindpunten zijn nog niet bewezen.
- Er wordt daarom geen verticale px/m-waarde berekend en de voorlopige circa 26 px/m uit de zuidelijke strook wordt niet als volledig gevalideerd beschouwd.

De volgende bruikbare stap is niet nog een ruwe afstand schatten, maar de maatketen op de originele tekening vergelijken met de bijbehorende doorsnede-/asreferenties en vaststellen welke twee eindmarkeringen de maat 90,66 m begrenzen. Tot die tijd geen maatvaste GLB-generatie. Bron-GLB, app-assets en bestaande proefbestanden blijven ongewijzigd.


## Verticale hoofdlengte 90,66 m op originele scan ingemeten – 2 december 2026

De westelijke buitenzijde is nu op de volledige pagina-1-scan gecontroleerd met de maatketen onder de westvleugel. Anders dan bij de eerdere onzekere 45,60 m- en 90,66 m-kandidaten is hier de maatlijn zelf te volgen: de onderste gestreepte maatlijn loopt tussen twee duidelijke kruisvormige eindmarkeringen bij de uiterste hoek-/gevelreferenties van de westelijke vleugel. De maattekst **90,66 m** staat direct bij deze totale maatlijn.

De maatlijn is in een uitsnede uit de originele scan gecontroleerd en teruggezet naar de coördinaten van het volledige raster (3660 × 6002 px). De eindmarkeringen liggen bij benadering op:
- noordelijk eindpunt: (x ≈ 810, y ≈ 2455) px;
- zuidelijk eindpunt: (x ≈ 812, y ≈ 5250) px.

De verticale pixelafstand is daarmee circa **2795 px**. De daaruit volgende lokale schaal is:

**2795 px ÷ 90,66 m = circa 30,83 px/m.**

De maatlijn loopt over de volledige lengte tussen de twee buitenste hoekreferenties; de tussenliggende maatketen met deelmaten staat erboven en is niet als eindpunt van de totale maat gebruikt. De identificatie is daarmee aanzienlijk beter onderbouwd dan de eerdere verticale kandidaten.

Belangrijke consequentie: deze uitkomst wijkt af van de eerder geschatte zuidelijke indicatie van circa 26 px/m. Die eerdere pixelafstanden van 135–140 px waren visuele benaderingen en zijn niet nauwkeurig genoeg om als schaalcontrole te blijven gelden. Ze worden daarom niet als bevestiging van 30,83 px/m beschouwd; de zuidelijke maatankers moeten opnieuw op dezelfde manier op hun exacte kruis-/pijlmarkeringen worden ingemeten.

Voorlopige status: **30,83 px/m is nu een onderbouwde lokale schaal langs de westelijke hoofdlengte**, maar nog geen definitieve uniforme schaal voor het volledige blad. De volgende controle is een goed geïdentificeerde horizontale totale maatlijn met twee duidelijke eindmarkeringen. Pas als die onafhankelijk dezelfde schaal oplevert, wordt één gemeenschappelijke pixel-naar-metertransformatie vastgelegd. Er wordt nog geen GLB gegenereerd; bron-GLB en app-assets blijven ongewijzigd.


## Eerste horizontale tegenmeting – zuidelijke maatketen 47,80 m en 47,95 m – 2 december 2026

Als onafhankelijke tegenmeting op de verticale westelijke hoofdlengte van 90,66 m is de horizontale maatketen langs de zuidvleugel opnieuw op de originele pagina-1-scan bekeken. De lange maatteksten **47,80 m** en **47,95 m** zijn in de zuidelijke zone zichtbaar. Dit zijn de relevante kandidaten voor een horizontale controle; de eerdere aanduidingen 45,60 m en 45,75 m zijn niet als bewezen totale horizontale meetlijnen gehandhaafd.

De scan laat in deze zone meerdere parallelle horizontale lijnen zien: buitenmaatlijnen, binnenmaatlijnen, hulplijnen en maatketens met deelmaten. Bij de huidige inspectie kan niet met voldoende zekerheid worden vastgesteld welke exacte twee eindstrepen bij elk van de maatteksten 47,80 m en 47,95 m horen. Daarom wordt nog geen pixelafstand en geen horizontale px/m-waarde gepubliceerd. Een afstand tussen alleen de zichtbare hoek- of gevelpunten zou niet noodzakelijk de gemaatvoerde afstand zijn.

Stand van zaken:
- Verticale westelijke maat 90,66 m: voorlopig ingemeten op circa 2795 px, dus circa 30,83 px/m; eindpunten zijn als buitenste maatmarkeringen geïnterpreteerd.
- Horizontale zuidelijke kandidaten 47,80 m en 47,95 m: maatteksten leesbaar, maar de exacte bijbehorende eindmarkeringen zijn nog niet eenduidig vastgesteld.
- Een uniforme schaalfactor voor het hele plan is dus nog niet bewezen.

Vervolg: de zuidelijke maatketen afzonderlijk traceren op de volledige scan, met onderscheid tussen buitenste maatlijn, binnenste maatlijn en hulplijnen. Pas wanneer de twee eindmarkeringen van één horizontale maat ondubbelzinnig zijn geïdentificeerd, wordt de pixelafstand gemeten en vergeleken met 30,83 px/m. Er wordt geen GLB gegenereerd; bron-GLB en app-assets blijven ongewijzigd.


## Interpretatie horizontale zuidmaatketen – twee afzonderlijke vleugelspanningen – 2 december 2026

De zuidelijke maatketen is opnieuw in samenhang bekeken, inclusief beide helften van de onderzijde. Daarbij is een belangrijk onderscheid zichtbaar: **47,80 m** links en **47,95 m** rechts zijn afzonderlijke horizontale maatopschriften aan weerszijden van het centrale doorgangs-/middengebied. Ze vormen niet één doorlopende maatlijn van 95,75 m. De maatvoering lijkt per zijde de afstand tussen een buitenste hoekreferentie en een centrale dwarsreferentie te beschrijven.

De horizontale lijnen lopen echter door meerdere constructie- en maatketens. De centrale referentie is niet simpelweg de zichtbare middengevel: er staan verspringende hulplijnen en maatverlengingen bij de centrale doorgang. Ook bij de buitenhoeken vallen de buitencontour, de korte hoekmaat (5,20 m links en 5,37 m rechts) en de lange maatketen dicht bij elkaar. Daarom zijn de exacte eindmarkeringen van de 47,80 m- en 47,95 m-maten nog niet betrouwbaar als pixelcoördinaten vastgelegd.

Dit corrigeert de eerdere formulering waarin deze twee maten alleen als mogelijke horizontale totale maten werden genoemd. Ze moeten afzonderlijk per vleugelhelft worden gecontroleerd. Er wordt nog geen horizontale px/m-waarde berekend en de verticale indicatie 30,83 px/m is nog niet horizontaal bevestigd.

Vervolg: de twee afzonderlijke maattrajecten op de originele scan terugplaatsen en per traject de maatverlengingen volgen tot hun eindmarkeringen; daarna de pixelafstand van elk traject afzonderlijk meten. Als beide horizontale uitkomsten onderling overeenkomen en aansluiten op de verticale controle, kan de schaal worden vastgesteld. Geen GLB gegenereerd; bron-GLB en app-assets blijven ongewijzigd.


## Pixeltracering horizontale zuidmaattrajecten – voorlopige eindpunten – 2 december 2026

De twee zuidelijke maattrajecten zijn nu op de originele pagina-1-scan (3660 × 6002 px) afzonderlijk teruggeplaatst. De onderste maatlijn is gevolgd, niet de hogere maatketen langs de gevel. De zichtbare maatverlengingen wijzen op twee trajecten:
- links: maattekst **47,80 m**, van de buitenste zuidwestelijke maatverlenging naar de centrale referentie;
- rechts: maattekst **47,95 m**, van de centrale referentie naar de buitenste zuidoostelijke maatverlenging.

Op basis van de scan zijn de eindposities voorlopig ongeveer:
- links: x ≈ 265 px tot x ≈ 1770 px; horizontale afstand circa **1505 px**;
- rechts: x ≈ 1770 px tot x ≈ 3320 px; horizontale afstand circa **1550 px**.

Dit geeft als ruwe lokale indicaties:
- 1505 ÷ 47,80 ≈ **31,49 px/m**;
- 1550 ÷ 47,95 ≈ **32,33 px/m**.

Deze twee uitkomsten liggen dicht bij elkaar, maar zijn nog niet nauwkeurig genoeg om als bevestigde horizontale schaal te gelden. De maatverlengingen lopen bij het centrale doorgangsgebied samen met andere constructielijnen; de buitenste eindmarkeringen zijn dun en de exacte snijpunten moeten nog op subpixel-/lijnmiddelpuntniveau worden bepaald. De huidige benaderingen zijn daarom geen definitieve meetwaarden.

Vergelijking met de verticale kandidaat 90,66 m (circa 30,83 px/m): de horizontale indicaties liggen ongeveer 2–5% hoger. Dat verschil kan nog door de benaderde eindpunten komen; het is geen bewijs voor scanvervorming en ook geen reden om de schaal al te corrigeren.

Vervolg: de twee horizontale eindpunten en de twee verticale eindpunten met dezelfde lijnmiddelpuntmethode verfijnen, daarna de px/m-waarden opnieuw berekenen. Tot die controle is afgerond, blijft de gemeenschappelijke schaal onbewezen en wordt geen GLB gegenereerd. Bron-GLB en app-assets blijven ongewijzigd.


## Verfijning horizontale zuidmaattrajecten op origineel raster – 2 december 2026

De zuidelijke maatketen is opnieuw rechtstreeks uit de originele scan (3660 × 6002 px) uitgesneden, zonder tussentijdse herschaling. De maatverlengingen zijn gevolgd tot de verticale markeringen aan de uiteinden van de onderste maatlijn. De vorige grove schattingen van 1505 en 1550 px worden hiermee vervangen door de volgende voorlopige lijnmiddelpuntcoördinaten:

- **47,80 m links:** westelijk eindpunt circa x=82 px; centraal eindpunt circa x=1592 px. Horizontale afstand circa **1510 px**. Schaal: 1510 / 47,80 = **31,59 px/m**.
- **47,95 m rechts:** centraal eindpunt circa x=1754 px; oostelijk eindpunt circa x=3220 px. Horizontale afstand circa **1466 px**. Schaal: 1466 / 47,95 = **30,57 px/m**.

De twee centrale eindpunten liggen niet op exact dezelfde x-coördinaat: de centrale doorgang/maatketen bevat een eigen breedte en verspringende hulplijnen. Daarom zijn de linker- en rechtertrajecten afzonderlijk gemeten en niet samengevoegd tot één totale maat.

Vergelijking:
- verticale 90,66 m-maat: circa 30,83 px/m (op basis van de eerder vastgelegde eindpunten);
- horizontaal links: circa 31,59 px/m (+2,5%);
- horizontaal rechts: circa 30,57 px/m (-0,8%).

De rechter horizontale uitkomst sluit binnen circa 1% aan op de verticale meting. De linker uitkomst wijkt circa 2,5% af. Dat kan nog voortkomen uit de dunne maatverlengingen, de precieze positie van de kruis-/pijlmarkeringen of een lichte lokale schaalvariatie. Dit is voldoende om de eerdere zeer grove 26 px/m-indicatie te verwerpen, maar nog niet voldoende om één exacte uniforme schaalfactor voor het hele blad vast te leggen.

Volgende controle: de verticale 90,66 m-eindpunten opnieuw met dezelfde lijnmiddelpuntmethode lokaliseren en controleren of de maat werkelijk tussen de twee gekozen uiterste markeringen loopt. Daarna kan worden besloten of een globale schaal rond 31 px/m verantwoord is, of dat lokale rectificatie nodig is. Geen GLB gegenereerd; bron-GLB en app-assets blijven ongewijzigd.


## Correctie hercontrole verticale maat 90,66 m – 2 december 2026

De eerder vastgelegde verticale pixelmeting van circa 2795 px (van ongeveer x=810, y=2455 tot x=812, y=5250) is **ingetrokken**. Bij hercontrole op de originele pagina-1-scan (3660 × 6002 px) blijkt dat deze x-positie samenvalt met een gebouwgevel/constructielijn en niet aantoonbaar met de bedoelde buitenste maatlijn. De eerder berekende 30,83 px/m is daarom geen geldige verticale schaalreferentie en mag niet worden gebruikt voor de modelbouw.

De verticale maatvoering in dit gebied bevat meerdere parallelle gevel-, maat- en hulplijnen. De exacte maatlijn die bij het opschrift 90,66 m hoort, en vooral de twee bijbehorende eindmarkeringen, zijn met de huidige identificatie niet ondubbelzinnig vastgesteld. Er wordt daarom geen nieuwe verticale pixelafstand of px/m-waarde opgegeven.

Gevolg voor de schaalbeoordeling: de eerdere vergelijking met 31,59 px/m (links) en 30,57 px/m (rechts) is vervallen. Ook deze horizontale waarden blijven voorlopig; hun eindmarkeringen zijn nog niet definitief bevestigd. Er is op dit moment **geen bewezen gemeenschappelijke schaalfactor**. Geen GLB gegenereerd; het oorspronkelijke GLB en de app-assets blijven ongewijzigd.

Vervolg: eerst de volledige maatketen op de originele tekening identificeren aan de hand van de maattekst, hulplijnen en eindmarkeringen; pas daarna pixelafstanden meten. Niet terugvallen op de eerder gekozen x=810-gevelpositie.


## Lokalisatie maatlijn 90,66 m – westelijke buitenzijde – 2 december 2026

Het opschrift **90,66 m** is teruggevonden bij de buitenste verticale maatvoering aan de westzijde (links) van het stalcomplex. Het hoort niet bij de centrale doorgang en ook niet bij de gevelpositie x≈810 uit de eerdere onjuiste meting.

De maatlijn is de buitenste, gestreepte verticale maatlijn links van de westelijke gevel. De relevante trajectgrenzen lijken de ster-/kruismarkeringen ter hoogte van de twee uiteinden van de rechte westelijke vleugelzijde te zijn: boven bij de overgang van de noordwestelijke schuine hoek naar de rechte westgevel, en onder bij de overgang van de rechte westgevel naar de zuidwestelijke schuine hoek. De daarnaast vermelde korte hoekmaten (boven circa 5,26 m en onder circa 5,35 m) horen bij afzonderlijke aansluitende maattrajecten en mogen niet in de 90,66 m worden opgenomen.

Dit is nu de juiste maatlijn om verder te onderzoeken, maar de exacte lijnmiddelpuntcoördinaten van beide stermarkeringen zijn nog niet vastgesteld. Daarom wordt nog geen nieuwe pixelafstand of px/m-schaal berekend. De horizontale kandidaatmetingen blijven eveneens voorlopig. Er is nog geen bewezen gemeenschappelijke schaalfactor en er wordt geen GLB gegenereerd. Het oorspronkelijke GLB en de app-assets blijven ongewijzigd.

Vervolg: op de originele scan de middelpunten van de bovenste en onderste stermarkering op deze buitenste maatlijn nauwkeurig bepalen, daarna de verticale afstand delen door 90,66 m en vergelijken met onafhankelijk vastgestelde horizontale maattrajecten.


## Hertracering westelijke buitenmaat 90,66 m – voorlopige pixelmiddens – 2 december 2026

De westelijke maatlijn is opnieuw bekeken op de originele pagina-1-scan (3660 × 6002 px), met afzonderlijke vergrotingen van de boven- en onderaansluiting. De maatlijn is nu te volgen als de buitenste verticale maatketen links van de westelijke gevel, met de ster-/kruismarkeringen bij de overgangen naar de schuine hoekdelen als uiterste referenties.

Voorlopige middelpunten in de coördinaten van de originele scan:
- bovenste markering: circa **(245, 2302) px**;
- onderste markering: circa **(250, 5250) px**.

De rechte afstand tussen deze benaderde middelpunten is circa **2948 px**. Gedeeld door de opgegeven maat 90,66 m geeft dit **32,52 px/m**. Dit is een nieuwe, beter aan de buitenste maatmarkeringen gekoppelde kandidaat en vervangt de eerdere foutieve verticale meting van 2795 px / 30,83 px/m.

De uitkomst is nog voorlopig: de stermarkeringen zijn handgetekend en de exacte lijnmiddens kunnen enkele pixels verschuiven. Bovendien zijn de twee horizontale trajecten van 47,80 m en 47,95 m nog niet met dezelfde zekerheid aan hun eindmarkeringen gekoppeld. De voorlopige horizontale waarden 31,59 en 30,57 px/m wijken respectievelijk circa 2,9% en 6,4% af van 32,52 px/m. Dit is te veel om nu zonder nadere controle één uniforme schaal als bewezen te verklaren.

Er is dus nog geen definitieve gemeenschappelijke schaalfactor. Geen GLB gegenereerd; het oorspronkelijke GLB en de app-assets blijven ongewijzigd.

Vervolg: controleer de horizontale zuidmaattrajecten opnieuw op hun werkelijke eindmarkeringen, en bepaal daarna of een uniforme schaal rond 32,5 px/m door onafhankelijke maten wordt ondersteund.


## Hercontrole horizontale zuidmaatvoering 47,80 m en 47,95 m – 2 december 2026

De zuidelijke maatvoering is opnieuw op de originele scan bekeken met een brede uitsnede waarin zowel de westelijke hoek, het centrale bouwdeel als de oostelijke hoek zichtbaar zijn. De eerdere pixelcoördinaten (47,80 m: x≈82–1592; 47,95 m: x≈1754–3220) zijn **niet bruikbaar als bevestigde eindpunten**. Ze zijn niet aantoonbaar gekoppeld aan de twee eindmarkeringen van de maattrajecten en worden daarom ingetrokken als meetbasis.

De tekening laat zien dat de maatteksten 47,80 m en 47,95 m onder de zuidelijke vleugelhelften staan, maar dat de maatketens in de buurt van het midden worden onderbroken/versprongen door het centrale bouwdeel en bij de buitenhoeken door de afzonderlijke hoekmaten (west circa 5,20 m; oost circa 5,37 m). De lange maattrajecten moeten daarom worden gevolgd via hun eigen maatverlengingen en eindmarkeringen, niet via de zichtbare geveluiteinden of de eerdere geschatte x-coördinaten.

In deze hercontrole zijn de maatteksten en hun globale positie bevestigd, maar zijn de exacte twee eindmarkeringen van elk 47,80 m- en 47,95 m-traject nog niet met voldoende zekerheid geïdentificeerd. Er worden daarom geen nieuwe horizontale pixelafstanden of px/m-waarden opgegeven. De verticale kandidaat 32,52 px/m blijft voorlopig; hij is nog niet onafhankelijk horizontaal bevestigd.

Conclusie: er is nog geen bewezen gemeenschappelijke schaalfactor. Geen GLB gegenereerd; het oorspronkelijke GLB en de app-assets blijven ongewijzigd.

Vervolg: de zuidelijke maatketen segment voor segment traceren vanaf de ster-/kruismarkeringen en hulplijnen, eerst links (47,80 m), daarna rechts (47,95 m). Pas na vaststelling van alle vier eindpunten opnieuw rekenen.


## Lokalisatie centrale eindmarkering linker zuidmaat 47,80 m – 2 december 2026

De centrale aansluiting van de onderste maatketen is opnieuw uitvergroot op de originele scan. De maatlijn bij **47,80 m** loopt tot de ster-/kruismarkering aan de westzijde van het afzonderlijke traject **3,34 m**. Deze markering ligt op de overgang waar de maatketen naar de centrale/oostelijke deelmaat verspringt. De markering is te onderscheiden van de gevelhoek erboven en van de verticale hulplijn die verder naar beneden doorloopt.

De centrale eindmarkering is voorlopig gelokaliseerd op ongeveer **x≈1540 px, y≈5417 px** in de originele pagina-1-scan. Dit is een benadering van het midden van de handgetekende stermarkering, geen definitieve subpixelmeting. De maatlijn van 3,34 m begint bij deze markering en loopt oostwaarts naar de volgende stermarkering; die 3,34 m hoort niet bij de 47,80 m.

Het westelijke eindpunt van de 47,80 m-maat is nog niet nauwkeurig genoeg vastgesteld. Daarom wordt geen totale pixelafstand of px/m-waarde berekend. De kandidaat-schaal 32,52 px/m blijft voorlopig en is nog niet horizontaal bevestigd. Geen GLB gegenereerd; het bron-GLB en de app-assets blijven ongewijzigd.

Vervolg: het westelijke eindpunt op dezelfde onderste maatlijn identificeren en daarna pas de afstand tussen beide markeringen meten.


## Westelijk eindpunt linker maat 47,80 m – 2 december 2026

Bij herinspectie van de volledige onderste maatketen is het westelijke aansluitpunt van de maat 47,80 m zichtbaar op de ster-/kruismarkering waar de maat 5,20 m eindigt en de lange maatketen oostwaarts verdergaat. In de originele pagina-1-scan ligt dit punt bij benadering op **x≈390 px, y≈5420 px**. De maat 5,20 m ligt westelijk daarvan en is een afzonderlijke maat; deze hoort niet bij 47,80 m.

De eerder genoemde x≈250 px is dus niet het westelijke eindpunt van 47,80 m, maar hoort bij het westelijke begin van de afzonderlijke 5,20 m-maatketen. Dit corrigeert de voorlopige lokalisatie uit de vorige notitie.

De voorlopige centrale markering uit de vorige notitie (x≈1540 px) geeft samen met dit westelijke punt een ruwe horizontale afstand van circa 1150 px. Die afstand zou voor 47,80 m neerkomen op circa 24 px/m en wijkt sterk af van de nog onbevestigde verticale kandidaat-schaal 32,52 px/m. Dit is een duidelijke aanwijzing dat ten minste één eindpunt of de interpretatie van de maatketen nog niet definitief vaststaat. Daarom wordt geen schaalwaarde vastgesteld en geen GLB gegenereerd.

Bron-GLB en app-assets blijven ongewijzigd. Vervolg: de centrale stermarkering en de maattekst 3,34 m opnieuw in samenhang controleren voordat een pixelafstand of schaal wordt gebruikt.


## Hercontrole centrale aansluiting 47,80 m / 3,34 m – 2 december 2026

De eerdere lokalisatie van de centrale eindmarkering op **x≈1540 px** is bij herinspectie van de originele scan onjuist gebleken en wordt ingetrokken. De maatlijn van 47,80 m loopt oostwaarts door tot de ster-/kruismarkering die tevens het westelijke beginpunt is van de afzonderlijke maat **3,34 m**. Deze gedeelde markering ligt bij benadering op **(1765, 5418) px**. Het oostelijke eindpunt van 3,34 m ligt rond **(1852, 5418) px**.

De westelijke markering van 47,80 m is in de uitsnede rond **(420, 5420) px** te zien. De ruwe afstand tussen deze twee markeringen is daarmee circa **1345 px**, wat voor 47,80 m ongeveer **28,1 px/m** oplevert. Dit wijkt circa 13,5% af van de voorlopige verticale kandidaat van 32,52 px/m. De pixelcoördinaten zijn benaderingen van handgetekende markeringen; deze uitkomst is dus een signaal dat de schaal/maatinterpretatie opnieuw moet worden onderzocht, geen definitieve schaalmeting.

De maat 3,34 m is een eigen vervolgtraject en hoort niet bij de 47,80 m. De eerdere x≈1540 px en de daaruit berekende afstand van circa 1150 px zijn ingetrokken. Geen GLB gegenereerd; bron-GLB en app-assets blijven ongewijzigd.


## Correctie maatlijn 47,80 m na herinspectie rechter aansluiting – 2 december 2026

De in de vorige notitie genoemde eindmarkering rond **(1765, 5418) px** is niet als eindpunt van 47,80 m bevestigd. De maat **3,34 m** staat bij een afzonderlijk maattraject verder naar rechts; de gedeelde-markeringinterpretatie uit de vorige notitie wordt ingetrokken.

De vergroting van de scan tussen x=900 en x=1950 laat zien dat de gestreepte horizontale maatlijn op de hoogte van het opschrift **47,80** doorloopt langs meerdere verticale hulplijnen. De markeringen en hulplijnen in het centrale gedeelte behoren aan overlappende maatketens. De stermarkering bij de maat 3,34 m mag daarom niet zonder aanvullend bewijs als eindpunt van 47,80 m worden gebruikt. Ook de eerder opgegeven westelijke positie rond x≈420 px is slechts een voorlopige aansluiting en vormt nog geen gevalideerd eindpunt.

Daarmee vervallen de eerder berekende afstand van circa 1345 px en de afgeleide schaal van circa 28,1 px/m. Er is op dit moment geen betrouwbare horizontale pixelafstand voor 47,80 m vastgesteld. De afwijking ten opzichte van de verticale kandidaat 32,52 px/m kan dus nog niet als echte schaalafwijking worden geïnterpreteerd; eerst moeten de maatketens en hun eigen eindmarkeringen ondubbelzinnig worden gescheiden.

Geen GLB gegenereerd. Bron-GLB en app-assets blijven ongewijzigd.


### Aanvullende controle maatketen 47,80 m — 2 december 2026
- De centrale verticale hulplijn bij de gevel ter hoogte van de lokale maat 6,75 m kruist de horizontale stippellijn waarop 47,80 m staat; die kruising is geen zichtbaar eindmarkering van 47,80 m.
- De maat 3,34 m heeft in het oostelijker deel twee afzonderlijke ster-/kruismarkeringen als begrenzing. Deze markeringen mogen niet zonder bewijs als eindpunten van 47,80 m worden overgenomen.
- De horizontale maatketen blijft daarom topologisch onopgelost: de exacte eindmarkeringen van 47,80 m zijn met deze uitsnede nog niet betrouwbaar aanwijsbaar. Er wordt geen pixelafstand of schaalfactor afgeleid.
- Vervolg: de maatlijn verder naar links en rechts volgen op de volledige scan en de ster-/kruismarkeringen koppelen aan hun eigen verlenglijnen. Tot die tijd geen maatvaste geometrie of GLB bouwen.


### Controle volledige horizontale maatketen op pagina 1 — 2 december 2026
- De volledige scan over de onderste maatlijn is in één doorlopend beeld gecontroleerd, met aansluitende uitsneden van de linker- en rechterhelft.
- De maatopschriften zijn in de leesvolgorde zichtbaar als 5,20 m – 47,80 m – 3,34 m – 47,95 m – 5,37 m. Dit bevestigt dat 47,80 m en 47,95 m afzonderlijke maatsegmenten zijn, met 3,34 m ertussen; ze vormen niet samen één horizontale maat.
- De verlenglijnen lopen op verschillende hoogten door naar onderliggende maatketens en lokale gevelmaten. Alleen het midden van een opschrift of een kruising met zo'n verlenglijn gebruiken is dus onvoldoende om een eindpunt vast te stellen.
- De scan toont de volgorde van de maatsegmenten, maar bij de huidige resolutie is de koppeling van de ster-/kruismarkeringen aan de exacte eindpunten van 47,80 m nog niet sluitend bewezen. Daarom blijven de eerder ingetrokken pixelafstanden en schaalfactoren ingetrokken.
- Geen maatvaste geometrie of GLB gegenereerd; het bronmodel blijft ongewijzigd.


### Verticale maatketen westzijde — visuele controle 2 december 2026
- Op de volledige pagina 1 is de westelijke verticale maatketen opnieuw bekeken, inclusief vergrote uitsneden van de bovenste en onderste hoek.
- De maatopschriften 5,26 m (boven), 90,66 m (lang middendeel) en 5,55 m (onder) zijn afzonderlijk zichtbaar. De 5,26 m en 5,55 m zijn hoek-/aansluitmaten en mogen niet bij 90,66 m worden opgeteld als onderdeel van hetzelfde maatsegment.
- De 90,66 m is daarmee een bruikbare kandidaat voor de rechte verticale maat tussen de overgangsmarkeringen van de schuine hoekdelen. De exacte pixelcoördinaten van beide eindpunten zijn in deze controle nog niet met voldoende zekerheid vastgelegd; daarom is geen px/m-schaal berekend.
- De eerder ingetrokken kandidaat van 2795 px en 30,83 px/m blijft ingetrokken; deze mag niet opnieuw als bewezen schaal worden gebruikt zonder onafhankelijke endpointmeting.
- De horizontale maatketen 47,80 m blijft eveneens onopgelost. Geen maatvaste geometrie of GLB gegenereerd; het bronmodel blijft ongewijzigd.


### Hercontrole eindpunten verticale maat 90,66 m — 2 december 2026
- Op de originele pagina-1 scan (3660 × 6002 px) zijn beide ster-/kruismarkeringen van de westelijke verticale maat afzonderlijk vergroot geïnspecteerd.
- Bovenste eindpunt: circa (247, 2452) px, bij de overgang van de bovenste schuine hoek naar het rechte westelijke geveldeel.
- Onderste eindpunt: circa (252, 5250) px, bij de overgang van het rechte westelijke geveldeel naar de onderste schuine hoek.
- De verticale pixelafstand is daarmee circa 2798 px. Gedeeld door de opgegeven maat 90,66 m levert dit een voorlopige lokale schaal van circa 30,86 px/m.
- Correctie: de eerdere kandidaat gebruikte ten onrechte een bovenpunt rond y=2302, dat bij de bovenste hoekmaat 5,26 m hoort. Dat punt is geen beginpunt van de 90,66 m-maat. De oude 2795 px / 30,83 px/m waarde is dus niet geldig als meting; de nieuwe meting is een hernieuwde, gecorrigeerde kandidaat met andere eindpunten.
- De eindpunten zijn op de scan visueel herkenbaar, maar de schaal blijft voorlopig totdat een onafhankelijke horizontale maatketen dezelfde px/m oplevert en mogelijke scanvervorming is uitgesloten. De horizontale maat 47,80 m is nog niet sluitend gemeten.
- Geen maatvaste geometrie of GLB gegenereerd; het bronmodel blijft ongewijzigd.


### Onafhankelijke horizontale schaalcontrole na verticale kandidaat 30,86 px/m — 2 december 2026
- De onderste horizontale maatketen is opnieuw op de originele scan gecontroleerd met een uitsnede op oorspronkelijke coördinaten (x=850–2150, y=5350–5500).
- De maatopschriften 47,80 m en 3,34 m zijn afzonderlijk zichtbaar. De horizontale stippellijn en de bijbehorende verlenglijnen lopen echter dicht langs/door meerdere andere maat- en gevelhulplijnen.
- De vermoedelijke grensmarkeringen zijn op deze uitsnede niet eenduidig genoeg aan uitsluitend de maat 47,80 m te koppelen. Daarom is geen horizontale pixelafstand berekend en kan 30,86 px/m niet onafhankelijk bevestigd of verworpen worden.
- De verticale waarde 30,86 px/m blijft dus uitsluitend een voorlopige kandidaat op basis van de westelijke 90,66 m-maat. Geen definitieve schaal, geen maatvaste geometrie en geen nieuw GLB.
- Vervolgcontrole moet de volledige maatketen op een hogere-resolutie bron of een duidelijker scan vergelijken, met expliciete identificatie van beide eindmarkeringen en controle op eventuele scanvervorming.


### Bronkwaliteit bouwtekening — onderzoek naar oorspronkelijke ingesloten scan — 2 december 2026
- Het PDF-bestand `Hoofdgebouw-Ommerschans.pdf` is aanwezig op de proefbranch (4.205.896 bytes; blob SHA `56085232013c3e6b22754e971c869285984e9a9d`). De eerdere inspectie-artifact bevatte PNG's die met PyMuPDF op 2× zijn gerenderd; die PNG-resolutie bewijst op zichzelf niet wat de oorspronkelijke ingesloten scanresolutie is.
- De inspectieworkflow is aangepast om per PDF-pagina de oorspronkelijke ingesloten afbeeldingen rechtstreeks uit het PDF-bestand te extraheren en hun pixelafmetingen, kleurinformatie en bestandsgrootte in het inspectierapport op te nemen.
- De workflow bewaart deze bronafbeeldingen als apart artifact. De automatische GLB-proefbouw is tijdelijk uitgeschakeld zolang de maatvoering en schaal niet onafhankelijk zijn bevestigd. Het bestaande bron-PDF en bron-GLB zijn niet gewijzigd.
- De oorspronkelijke afbeeldingsresolutie en eventuele vectorinhoud kunnen pas worden beoordeeld na voltooiing en inspectie van het nieuwe workflow-artifact. Er is nog geen conclusie over een scherpere bron gemaakt.


## Privaatgebouw en mestbak op de binnenplaats — brontracering — 2 december 2026

De originele ingesloten scan van pagina 1 (3659 × 6001 px) is op de centrale binnenplaats uitvergroot. Daarop zijn het afzonderlijke gebouw met het opschrift **“Privaat”** en de daaronder getekende **“Mestbak”** herkenbaar. Deze onderdelen worden als afzonderlijke objecten opgenomen in de reconstructie; de mestbak wordt dus niet als onderdeel van het privaatgebouw gemodelleerd.

Afleesbare gegevens van het privaatgebouw:
- Bovenmaat: **3,65 m**.
- Dieptemaat van het getekende blok met de drie cabines: **2,75 m**.
- De maat **0,88 m** staat tussen de achterliggende referentielijn en de achterzijde van het cabineblok; deze maat mag niet zonder meer bij de gebouwdiepte worden opgeteld.
- De plattegrond toont **drie naast elkaar gelegen cabines**, twee tussenwanden en **drie afzonderlijk getekende toiletpotten**.
- Een leiding/afvoer is schematisch naar een afzonderlijk aansluitpunt getekend. Dit wordt als broninformatie bewaard; de precieze technische uitvoering is niet volledig uit deze plattegrond af te leiden.

De afzonderlijke mestbak is op dezelfde plattegrond bemaat op **4,60 m × 3,50 m**. De contour is U-vormig/open aan één zijde in de tekening; die vorm moet behouden blijven en mag niet als een gesloten rechthoek worden vereenvoudigd.

De plattegrond legt de horizontale indeling en onderlinge positie vast, maar bevat hier geen betrouwbare gevelaanzichten of hoogtematen voor het privaat. Hoogte, dakvorm, materiaal en exacte deur-/toegangsuitwerking blijven daarom onbevestigd totdat een aanvullende historische afbeelding of maatbron die gegevens ondersteunt. De foto’s op pagina 2 en 3 tonen het hoofdgebouw, niet het privaatgebouw, en worden niet als bewijs voor de vorm van het privaat gebruikt.

De locatie van het privaat en de mestbak is zichtbaar midden op de binnenplaats. De exacte metrische plaatsing in het globale assenstelsel wordt pas vastgelegd nadat de schaal en coördinatentransformatie van de volledige plattegrond zijn gevalideerd. Er wordt in deze stap geen GLB gegenereerd of gewijzigd. Het bestaande bron-GLB en de app-assets blijven onaangeroerd.


## Eerste pixeltracering privaat en mestbak — 2 december 2026

De detailuitsnede van de originele pagina-1-scan is gebruikt om de plattegrondonderdelen afzonderlijk te registreren. De eerste contourregistratie staat in `historische-bronnen/ommerschans/privaat_mestbak_geometrie.json`, in het lokale pixelraster van de uitsnede (1000 × 1400 px):

- Privaat: buitencontour als afzonderlijke rechthoek, twee tussenwanden en de drie toiletpotcentra apart geregistreerd.
- Mestbak: de scan toont twee tegenover elkaar liggende U-vormige wanddelen. Deze zijn als afzonderlijke contourdelen geregistreerd; ze worden niet samengevoegd tot een gesloten rechthoek.
- De maatlijnen en de 0,88 m-referentieafstand zijn niet als onderdeel van de fysieke buitencontour opgenomen.

Dit is een eerste handmatige pixeltracering op de detailuitsnede. De coördinaten zijn nadrukkelijk nog niet metrisch gekalibreerd en nog niet gekoppeld aan het globale assenstelsel van het complex. De lijnposities en wanddiktes moeten op de originele volledige scan worden verfijnd. Ook zijn er geen hoogtes of dakvormen toegevoegd. Er is nog geen GLB gegenereerd of gewijzigd; het bron-GLB en de app-assets blijven onaangeroerd.


## Correctie maat privaat na herlezing originele detailuitsnede — 2 december 2026

Bij herlezing van de originele uitsnede `privaat-close.png` is vastgesteld dat de verticale maattekst naast het cabineblok **1,75 m** leest, niet 2,75 m. De juiste buitenmaat van het privaat/cabineblok is dus **3,65 × 1,75 m**. De maat **0,88 m** is een afzonderlijke afstand tot de achterliggende referentielijn en wordt niet bij de dieptemaat opgeteld.

De eerdere statusnotitie waarin 2,75 m werd vermeld, is hiermee expliciet gecorrigeerd. De machineleesbare geometriespecificatie `privaat_mestbak_geometrie.json` is bijgewerkt. De mestbak blijft als twee tegenover elkaar liggende U-vormige wanddelen vastgelegd, conform de tekening; dit is geen gesloten rechthoek. Er is nog geen GLB gegenereerd of gewijzigd.


## Overlaycontrole pixelcontouren privaat en mestbak — 2 december 2026

De pixelcontouren uit `privaat_mestbak_geometrie.json` zijn als overlay op `privaat-close.png` gecontroleerd. De buitencontour van het privaat, de twee scheidingswanden en de drie toiletpotcentra vallen op de bedoelde getekende onderdelen. Ook de mestbakcontour volgt de twee afzonderlijke tegenover elkaar liggende U-vormige wanddelen. De centrale ruimte ertussen blijft open; de contour is dus niet die van één gesloten rechthoek.

Deze controle bevestigt alleen de registratie binnen de detailuitsnede. De pixelcoördinaten zijn nog niet omgezet naar meters in het globale assenstelsel van het complex. Daarvoor moet de uitsnede via herkenbare vaste punten teruggeplaatst worden op de originele volledige scan en moet de globale schaal afzonderlijk worden gevalideerd. Er wordt nog geen GLB gegenereerd of gewijzigd.


## Aanvullende doorsnede privaatgebouwtje — hoogtematen — 2 december 2026

De gebruiker heeft een aanvullende doorsnedetekening van het privaatgebouwtje aangeleverd. De blauwe maatgetallen zijn in centimeters. Hieruit zijn de volgende verticale maten overgenomen:
- **2,00 m** bij de lage zijde van het hellende dak.
- **2,46 m** bij de hoge zijde van het hellende dak.
- Hoogteverschil tussen beide dakzijden: **0,46 m**.
- **1,86 m** voor de rechter constructie/het deurvlak.
- **0,56 m** voor het lage binnenmuurtje.

Verder zijn de horizontale maten **0,87 m** en **0,76 m** afleesbaar. De deurpaneelverdeling toont van boven naar beneden segmentmaten **0,22 / 0,11 / 0,50 / 0,11 / 0,69 / 0,11 m**. De precieze geometrische koppeling van de twee horizontale maten aan de dakoverspanning is nog niet vastgesteld. Daarom is de schuine daklengte nog niet berekend of vastgelegd.

De eerdere status dat dakvorm en dakhoogte onbekend waren, is hiermee gedeeltelijk achterhaald: de doorsnede toont een enkel hellend dak en geeft beide verticale dakhoogten. Materiaal, wanddiktes en exacte daklengte blijven onbevestigd. Het bron-GLB en de app-assets zijn niet gewijzigd; er is nog geen nieuw GLB gegenereerd.


## Afleiding dakprojectie en schuine daklengte privaat — 2 december 2026

De door de gebruiker aangeleverde doorsnede is op afbeeldingspixels nagemeten. De verticale maat 200 cm beslaat circa 228 px en de maat 246 cm circa 281 px; beide leveren vrijwel dezelfde schaal (circa 1,14 px/cm). De zichtbare horizontale projectie tussen de linker- en rechter dakrand is circa 212 px. Daaruit volgt bij benadering:
- Horizontale dakprojectie: **circa 1,86 m**.
- Verticaal hoogteverschil: **0,46 m** (expliciet bemaat).
- Berekende schuine daklengte: **circa 1,92 m**.
- Berekende dakhelling: **circa 13,9°**.

De horizontale projectie en schuine lengte staan niet als afzonderlijke maat op de tekening; het zijn afleidingen uit de pixelschaal. Door lijnbreedte, scanvervorming en keuze van de dakrand-eindpunten moeten deze als benaderingen worden behandeld. De plattegronddiepte van 1,75 m blijft de maat van het cabineblok; de circa 1,86 m betreft de dakprojectie in deze doorsnede en suggereert beperkte overstek. De GLB-proef mag deze waarden als voorlopige geometrische maatvoering gebruiken, maar moet ze als geschat markeren. Bron-GLB en app-assets blijven ongewijzigd.


## Correctie voorwand privaat — 2 december 2026

Bij controle van de eerste zelfstandige privaat-proef is vastgesteld dat de voorwand in het bouwscript ten onrechte verticaal was gemodelleerd. De doorsnede laat zien dat de voorzijde naar voren helt. Het script is daarom aangepast: de bovenrand van de voorwand staat voorlopig circa **0,08 m naar voren** ten opzichte van de voet. Deze verplaatsing is op basis van de zichtbare scheefstand in de aangeleverde doorsnede uit pixels afgeleid en is **geen expliciet bemate maat**. De waarde is dus voorlopig en moet in een render naast de bronafbeelding worden gecontroleerd. De achterwand blijft verticaal in deze proef. De eerdere GLB-build #75 is met de oude verticale voorwand gebouwd en geldt niet als geometrisch goedgekeurd. Nieuwe build vereist na deze scriptcorrectie. Bron-GLB en app-assets zijn niet gewijzigd.
