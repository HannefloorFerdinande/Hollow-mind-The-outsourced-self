[← Terug naar hoofdpagina](../README.md)

# Bill of materials
- # Materiaaloverzicht – Volgend prototype

Het volgende prototype, dat we tijdens het komende semester willen bouwen, legt voornamelijk de focus op de interactie tussen de gebruiker en de AI. Om dit prototype te realiseren, hebben we de benodigde materialen opgesplitst in drie categorieën. Deze komen overeen met de drie grote onderdelen die we afzonderlijk zullen ontwikkelen en uiteindelijk tot één geheel zullen combineren.

De drie onderdelen zijn:
1. De interactie tussen de gebruiker en de AI.
2. De AI-bewustmakingstelefoon.
3. De interactieve muur.

---

## 1. Interactie tussen gebruiker en AI

Voor het eerste onderdeel ligt de focus op de directe interactie tussen de gebruiker en het AI-systeem. Hiervoor maken we gebruik van een Raspberry Pi Zero 2 W, een scherm, een toetsenbord en enkele fysieke drukknoppen.

### Benodigde materialen

| Onderdeel | Aantal | Richtprijs |
|:---|:---:|---:|
| Raspberry Pi Zero 2 W | 1 | €20 |
| Voeding 5 V, micro-USB | 1 | €9 |
| MicroSD-kaart 16 of 32 GB | 1 | €8 |
| Mini-HDMI-naar-HDMI-adapter of -kabel | 1 | €5 |
| Micro-USB OTG-adapter (voor het toetsenbord) | 1 | €3 |
| Bedraad USB-toetsenbord AZERTY | 1 | €12 |
| Drukknoppen in drie kleuren | 3 | €5 |
| Jumperdraadjes | 1 set | €4 |
| Pinheader voor GPIO (of Raspberry Pi Zero 2 WH) | 1 | €2 |
| HDMI-scherm 7 inch | 1 | €45 |
| **Totaal** | | **ongeveer €113** |

### Opmerking

Een groot deel van deze materialen hadden we al ter beschikking. Daarnaast maken we gebruik van oudere componenten en schermen die we gratis hebben gekregen. Door bestaande apparatuur opnieuw te gebruiken, kunnen we de totale kosten van het prototype aanzienlijk beperken.

---

## 2. AI-bewustmakingstelefoon

Het tweede onderdeel bestaat uit een AI-bewustmakingstelefoon. Deze telefoon vormt een fysiek interactiepunt waarmee de gebruiker via een telefoonhoorn met de AI kan communiceren.

### A. Telefoon-unit

| Onderdeel | Functie | Aantal | Richtprijs |
|:---|:---|:---:|---:|
| Raspberry Pi 4 of 5, 4 GB | Stuurt hoorn, geluid en scherm aan | 1 | €60–80 |
| Officiële USB-C-voeding (27 W voor Pi 5, 15 W voor Pi 4) | Stroomvoorziening | 1 | €13 |
| MicroSD-kaart 32 GB (snel, A1/A2) | Besturingssysteem | 1 | €10 |
| Behuizing/koeling voor de Pi (of montage in de telefoon) | Bescherming | 1 | €5–10 |

### B. Hoorn en geluid

| Onderdeel | Functie | Aantal | Richtprijs |
|:---|:---|:---:|---:|
| Telefoonhoorn met 3,5 mm jack | Spreken en luisteren | 1 | €12–25 |
| USB-geluidskaart met microfoon- en koptelefoonaansluiting | Audio in en uit via USB | 1 | €9 |
| Kleine luidspreker met versterker (bv. USB-luidspreker of MAX98357A + 3 W/8 Ω) | Rinkeltoon en geluid naar buiten | 1 | €5–15 |

### C. Bediening en behuizing

| Onderdeel | Functie | Aantal | Richtprijs |
|:---|:---|:---:|---:|
| Microschakelaar met hendel (SPDT) | Detecteert of de hoorn op de houder ligt | 1 | €3 |
| Jumperdraden (female-female) en Dupont-connectoren | Verbindingen naar de Pi | 1 set | €5 |
| Retro-telefoon of eigen behuizing | Uiterlijk en montage | 1 | €0–30 |

### D. AI-backend

Voor de verwerking van de spraak en de AI-interactie zijn er twee mogelijke oplossingen.

| Optie | Benodigdheden | Kosten |
|:---|:---|:---|
| **Cloud** | Een API-account voor spraakherkenning, een taalmodel en spraaksynthese. | Enkele centen per gesprek, met een instelbare uitgavenlimiet. |
| **Lokaal** | Een pc of mini-pc op hetzelfde netwerk met minstens 16 GB RAM, een processor met AVX2 (vanaf ongeveer 2014) en bij voorkeur een NVIDIA-GPU met minstens 6 GB VRAM. | Eenmalige investering of gratis bij gebruik van bestaande hardware. |

### Waarom deze materiaalkeuzes?

- **Raspberry Pi:** beschikt over GPIO-pinnen, waardoor de microschakelaar rechtstreeks kan worden aangesloten zonder een extra Arduino of Raspberry Pi Pico.
- **USB-geluidskaart:** bleek in eerdere tests betrouwbaar en vereist weinig bijkomende configuratie.
- **Telefoonhoorn met jack:** is een standaardoplossing. Het ombouwen van een originele telefoonhoorn is mogelijk, maar moeilijker reproduceerbaar.
- **Afzonderlijke AI-backend:** door de backend los te koppelen van de telefoon kan zowel een lokale pc als een cloudoplossing worden gebruikt. De fysieke telefoon blijft in beide gevallen hetzelfde.

### Opmerking

Ook voor dit onderdeel beschikken we al over verschillende benodigde materialen. Door bestaande componenten en apparatuur opnieuw te gebruiken, kunnen we de bijkomende kosten beperken.

---

## 3. Interactieve muur

Het derde onderdeel is de interactieve muur. Deze zal voornamelijk opgebouwd worden uit hergebruikte elektronica, zoals oude printplaten, kabels en toetsenborden, aangevuld met andere materialen zoals ijzer en metaal.

De muur krijgt een technische en industriële uitstraling. De elektronica vormt niet alleen de constructie en aankleding, maar maakt ook deel uit van de totale beleving van het prototype.

### Benodigde materialen

| Onderdeel | Aantal | Richtprijs |
|:---|:---:|---:|
| ESP32-bordje met USB-kabel en lader | 1 | €8 |
| Programmeerbare ledstrip WS2812B, 5 V, 60 leds/m | 5 m | €30 |
| Voeding 5 V, 10 A (gesloten model) | 1 | €18 |
| Draden en connectoren | 1 set | €8 |
| Weerstand (330 Ω) en condensator (1000 µF) | 1 van elk | €2 |
| Aquariumluchtpomp | 1 | €15 |
| Luchtslang en terugslagklep | 1 set | €5 |
| Bruissteen of bellenstrip | 1 | €8 |
| Doorzichtige buis of smalle, waterdichte bak | 1 | €20 |
| Montagemateriaal (tiewraps, lijm, schroeven) | 1 set | €10 |
| Oude elektronica (printplaten, kabels, toetsenborden) | Naar wens | €0 |
| **Totaal deel 3** | | **ongeveer €124** |

### Opmerking

Voor dit onderdeel maken we zoveel mogelijk gebruik van oude elektronica en gerecupereerde materialen. Hierdoor kunnen we de kosten beperken en krijgen onderdelen die anders weggegooid zouden worden een tweede leven.

---

## 4. Algemene opmerking over de kosten

Het is belangrijk om rekening te houden met het feit dat de drie onderdelen niet noodzakelijk als volledig afzonderlijke systemen moeten functioneren. Verschillende componenten kunnen worden samengevoegd en als één geheel worden aangestuurd.

In dit materiaaloverzicht hebben we ervoor gekozen om de onderdelen en hun bijbehorende kosten afzonderlijk te berekenen. In de uiteindelijke realisatie kunnen bepaalde componenten, zoals de sturingscomputers, echter meerdere functies tegelijk uitvoeren.

De vermelde prijzen zijn richtprijzen en vormen dus geen definitieve begroting. Bovendien beschikken we al over een aanzienlijk aantal materialen en kunnen we gebruikmaken van gerecupereerde elektronica. De uiteindelijke kostprijs van het volledige prototype zal daardoor vermoedelijk lager liggen dan de som van alle afzonderlijke richtprijzen.
- ## Materiaalbronnen

Onderstaande links verwijzen naar de onderdelen en materialen die we geselecteerd hebben voor de realisatie van het prototype.

### 1. Microcontrollers

- [Raspberry Pi 4 Model B – 2 GB](https://www.raspberrystore.nl/PrestaShop/en/raspberry-pi-v4/227-raspberry-pi-4-model-b-2gb-5056561800332.html)
- [ESP32 Dev Kit](https://www.waveshare.com/esp32-dev-kit-wroxx.htm?sku=35526)

### 2. Componenten

- [USB-C-voedingsadapter – 5 V, 4 A](https://www.tinytronics.nl/nl/power/voedingen/5v/sunshine-usb-c-voedingsadapter-5v-4a-zwart)
- [Voedingsadapter met DC-jack – 5 V, 4 A](https://www.tinytronics.nl/nl/power/voedingen/5v/sunshine-voedingsadapter-met-dc-jack-5.5-2.1mm-5v-4a)
- [7-inch LCD-scherm met touchscreen – 1024 × 600 pixels](https://www.tinytronics.nl/nl/displays/tft/7-inch-lcd-display-1024*600-pixels-met-touchscreen-raspberry-pi-compatible)

*Opmerking: het LCD-scherm is enkel nodig wanneer er nog geen geschikt scherm beschikbaar is.*

### 3. Decoratie en overige materialen

- [Decoratieve onderdelen – AliExpress](https://www.aliexpress.us/item/3256806044235175.html?gatewayAdapt=deu2usa4itemAdapt)
- [AIR 100-beluchtingspomp met luchtslang en bruissteen – Brico](https://www.brico.be/nl/tuin-terras-buitenleven/vijvers/vijverfilters-vijverpompen/vijverpompen/air-100-beluchtingspomp-1x-luchtslang-10m-1x-bruissteen-incl-reserve-membraan-3w-100-l-h/2491460)
- [Luchtpompaccessoires – Heevis](https://www.heevis.nl/collections/luchtpomp-toebehoren-accessoires)
- [Aanvullende benodigdheden – Amazon](https://www.amazon.com/)


- # Prototypeontwikkeling en testwaves

Het finale prototype is het resultaat van verschillende opeenvolgende prototypewaves. Tijdens deze waves hebben we verschillende vormen van interactie onderzocht en getest. De prototypes werden voornamelijk opgebouwd uit eenvoudige en gemakkelijk beschikbare materialen, zoals karton, bestaande elektronica en schermen.

Het doel was niet om onmiddellijk een afgewerkt product te ontwikkelen, maar om de interactie met de gebruiker te onderzoeken, verschillende ideeën uit te proberen en mogelijke problemen vroegtijdig te ontdekken.

## Screen-based interactie

De eerste prototypewave focuste op een eenvoudige screen-based interactie. Een teamlid ontwikkelde hiervoor een eerste versie in PowerPoint. Hiermee konden we de basisstructuur van de interactie en de manier waarop gebruikers door het systeem navigeren onderzoeken.

In een volgende stap werd deze eenvoudige interactie omgezet naar Python. Hierdoor konden we de vragen randomiseren en kregen gebruikers de mogelijkheid om zelf antwoorden in te typen via een terminal.

Na het beantwoorden van de vragen kreeg de gebruiker drie mogelijkheden:

- Geen AI gebruiken.
- Een beperkte hoeveelheid AI gebruiken.
- Volledig gebruikmaken van AI.

De gebruiker moest deze keuze zelf invoeren via de computer, aangezien de interactie op dat moment nog volledig via een Python-script verliep.

Deze eerste wave liet ons toe om de basisinteractie te testen en te onderzoeken hoe gebruikers omgaan met verschillende niveaus van AI-gebruik.

## De interactieve muur

Naast de digitale interactie experimenteerden we met een fysieke installatie die de gebruiker tijdens het proces moest begeleiden.

Hiervoor maakten we een eenvoudige eerste versie van de muur met onder andere een lavalamp, verlichting en bewegend water. Hoewel deze uitvoering nog niet overeenkwam met het uiteindelijke concept, had ze wel een belangrijke functie binnen de testopstelling.

De installatie moest de gebruiker gedurende de interactie visueel blijven prikkelen en een gevoel geven van het verloop en de duur van het experiment. Op die manier probeerden we de betrokkenheid van de gebruiker te behouden.

Deze test hielp ons nadenken over de rol van de fysieke omgeving en de manier waarop de installatie de digitale interactie kan ondersteunen.

## AI-telefoon en Wizard-of-Oz-interactie

In de volgende prototypewave verschoof de focus naar een meer natuurlijke interactie tussen de gebruiker en de AI.

We gebruikten hiervoor een roze USB-C-telefoonhoorn, aangesloten op een computer. De AI-interactie werd aangestuurd via een taalmodel waaraan we een specifieke prompt meegaven.

### Opzet van de AI-interactie

De gebruiker had eerder een keuze gemaakt tussen geen AI, een beperkt gebruik van AI of volledig AI-gebruik. Op basis daarvan moest de AI een kort, confronterend gesprek voeren over de mogelijke gevolgen van AI-gebruik.

De AI kreeg de opdracht om de gebruiker bewust te maken van drie belangrijke thema's:

- De klimaatimpact van AI.
- De veiligheidsrisico's van AI.
- Het cognitief uitbesteden van denkwerk aan AI.

De conversatie moest op een natuurlijke en interactieve manier verlopen. De AI moest inspelen op de antwoorden van de gebruiker, zonder dat het gesprek aanvoelde als een vooraf vastgelegd script.

Het streefdoel was een gesprek van maximaal drie minuten. Wanneer de AI vond dat de boodschap voldoende was overgebracht, moest ze het gesprek beëindigen met een telefoontoon: *'tuuuuut'*.

### Technische uitvoering

Voor deze test gebruikten we een AI-chatbot met een voorleesfunctie. De gebruiker kon op twee manieren reageren:

- Antwoorden typen via de computer.
- De ingebouwde spraakfunctie gebruiken om mondeling te reageren.

Hierdoor konden we de ervaring van een telefoongesprek simuleren zonder al een volledig werkende spraakinterface te moeten ontwikkelen.

### Prompt

De volgende instructie werd aan de AI meegegeven:

Wizard of oz praat scenario met AI
Prompt ; Een bezoeker heeft net een keuze gemaakt Ai of geen AI of een beetje AI . Jouw job is om de mensen erop te wijzen wat de gevaren valkuilen en problematieken zijn bij AI . Je moet dit op een geengageerde , intressante maar toch confronterende manier doen . Mensen moeten weglopen van deze conversatie met het gevoel dat ze zullen reflecteren over hen eigen AI gebruik en eens zullen bewuster omgaan met deze nieuwe krachtige technologie. Verder mag je niet over de mensen praten en moet je reageren op wat zij zeggen zodat het lijkt voor hen alsof ze een echte conversatie hebben. De mensen moeten het gevoel krijgen dat je actief bezig bent met de conversatie en dat ze niet gestuurd worden. Toch heb jij de bovenhand en moet je je doel bereiken . Mensen moeten bewust weglopen met meer kennis over de klimaat impact, de veiligheidsrisicos en het cognitief uitbesteden van je denkwerk.  Moest je deze conversatie kunnen leiden en zorgen dat deze niet langer dan 3 minuten duurt zou dit optimaal zijn. Je mag niet prekerig of uit de hoogte overkomen je moet mensen ervan overtuigen dat je standpunt correct is. Als je vind dat je het doel bereikt hebt geef je tuuuuuuuuuuuuut weer. Dit simboliseert een oude telefoon die afgehaakt wordt.
uitvoering ; deze prompt wordt in een AI gestoken die een voorlees functie heeft , je kan typen om te antwoorden of je kan de speecht functie gebruiken van de AI zelf om terug te praten
gesprek eindigt wanneer de AI stop met reageren.

### Observaties en ontdekkingen

Tijdens deze test ontdekten we een belangrijk aandachtspunt: een AI-model heeft niet vanzelf een betrouwbaar tijdsbesef.

Hoewel we in de prompt aangaven dat het gesprek maximaal drie minuten mocht duren, konden we er niet op vertrouwen dat de AI dit tijdslimiet zelfstandig zou respecteren.

Daarom moest een menselijke observator de tijd bewaken en het gesprek indien nodig handmatig beëindigen.

Dit bracht een nieuw technisch vraagstuk naar voren voor het finale prototype: hoe kunnen we een gesprek automatisch binnen een vooraf bepaalde tijd laten eindigen?

Een mogelijke oplossing is om de gespreksduur niet uitsluitend door de AI te laten bepalen, maar ook technisch te begrenzen. Dit kan bijvoorbeeld door het aantal woorden, het aantal uitwisselingen of een afzonderlijke timer te gebruiken.

Deze wave maakte duidelijk dat een natuurlijke AI-conversatie mogelijk is, maar dat de controle over de gespreksduur en het beëindigen van de interactie afzonderlijk moeten worden uitgewerkt.We zullen moeten rekeing houden met het gebrek aan tijsbesef van de AI. 

---

## Conclusie van de prototypewaves

De opeenvolgende tests hebben ons geholpen om de verschillende onderdelen van het finale concept te definiëren. De screen-based interactie vormde de basis voor de eerste gebruikerskeuzes, de fysieke muur onderzocht hoe de omgeving de ervaring kan ondersteunen en de AI-telefoon introduceerde een meer persoonlijke en natuurlijke interactie.

De inzichten uit deze verschillende waves worden samengebracht in het finale prototype, waarin de digitale interactie, de AI-telefoon en de fysieke installatie één samenhangende ervaring vormen.

[← Design Requirements](design_requirements.md) · [Kritische Reflectie →](reflectie.md)   
