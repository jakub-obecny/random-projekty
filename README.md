<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:238636,100:1f6feb&height=200&section=header&text=random-projekty&fontSize=56&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Python%20%E2%80%A2%20C%20%E2%80%A2%20Arduino%20%E2%80%A2%20ESP32%20%E2%80%A2%20a%20v%C4%9Bci%2C%20kter%C3%A9%20m%C4%9B%20zrovna%20napadly&descSize=16&descAlignY=62" alt="random-projekty banner" />

<a href="https://github.com/jakub-obecny/random-projekty"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1200&color=2EA043&center=true&vCenter=true&width=700&lines=Prost%C4%9B+moje+random+projekty+%F0%9F%9A%80;Hra+%C5%BEivota%2C+Mandelbrot%2C+prvo%C4%8D%C3%ADsla+a+Tetris;ESP32+sketche+a+webov%C3%A9+hodiny+pro+Brno;Ru%C4%8Dn%C4%9B+ps%C3%A1no+vs.+psan%C3%A9+pomoc%C3%AD+AI" alt="Typing SVG" /></a>

<br/>

![Last commit](https://img.shields.io/github/last-commit/jakub-obecny/random-projekty?style=for-the-badge&logo=git&logoColor=white&color=238636)
![Repo size](https://img.shields.io/github/repo-size/jakub-obecny/random-projekty?style=for-the-badge&logo=github&color=1f6feb)
![Top language](https://img.shields.io/github/languages/top/jakub-obecny/random-projekty?style=for-the-badge&logo=python&logoColor=white&color=3776AB)
![Stars](https://img.shields.io/github/stars/jakub-obecny/random-projekty?style=for-the-badge&logo=starship&color=e3b341)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white)
![Arduino](https://img.shields.io/badge/Arduino-00979D?style=flat-square&logo=arduino&logoColor=white)
![ESP32](https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white)
![Raspberry Pi Pico](https://img.shields.io/badge/Raspberry%20Pi%20Pico-A22846?style=flat-square&logo=raspberrypi&logoColor=white)
![MicroPython](https://img.shields.io/badge/MicroPython-2B2728?style=flat-square&logo=micropython&logoColor=white)
![GNU Make](https://img.shields.io/badge/GNU%20Make-A42E2B?style=flat-square&logo=gnu&logoColor=white)
![Made with Claude](https://img.shields.io/badge/Part%20made%20with-Claude-D97757?style=flat-square&logo=anthropic&logoColor=white)

**[📂 Struktura](#-struktura-repozitáře) · [✍️ Ručně psané](#️-ručně-psané-kody_psane_rucne) · [🤖 Psané s AI](#-psané-pomocí-ai-kody_psane_pomoci_ai) · [🚀 Spuštění](#-rychlý-start) · [🔗 Odkazy](#-cool-odkazy) · [❓ FAQ](#-faq)**

</div>

---

## 📖 Obsah

- [🎯 O co tu jde](#-o-co-tu-jde)
- [⚠️ Důležité varování](#️-důležité-varování)
- [📂 Struktura repozitáře](#-struktura-repozitáře)
- [🧭 Ručně vs. AI](#-ručně-vs-ai)
- [✍️ Ručně psané](#️-ručně-psané-kody_psane_rucne)
- [🤖 Psané pomocí AI](#-psané-pomocí-ai-kody_psane_pomoci_ai)
- [🛠️ Použité technologie](#️-použité-technologie)
- [🚀 Rychlý start](#-rychlý-start)
- [🧪 Ukázky](#-ukázky)
- [🔗 Cool odkazy](#-cool-odkazy)
- [🧩 Moje další repozitáře](#-moje-další-repozitáře)
- [❓ FAQ](#-faq)
- [🤝 Zpětná vazba](#-zpětná-vazba)

---

## 🎯 O co tu jde

Tohle je moje **sbírka náhodných projektů**. Nic tu nemá jednotné téma ani pevný plán, je to prostě místo, kam házím věci, které mě zrovna bavily: experimenty s obřími čísly, fraktály, hry, převodníky a sketche pro ESP32.

> 💡 Repozitář je zároveň takový deník toho, jak se učím. Část kódu jsem napsal sám a část jsem nechal napsat AI, a obojí je tu **upřímně označené**.

---

## ⚠️ Důležité varování

> [!WARNING]
> **Arduino kód jsem testoval pouze na desce *Arduino Nano ESP32*.** Na jiných deskách nezaručuji, že bude fungovat.

> [!CAUTION]
> Skripty `o.py`, `o_V2.py` a `o_pico_compress.py` **záměrně plní úložiště** souborem `vysledky.txt`. Na Raspberry Pi Pico nebo na malém disku je spouštěj s rozmyslem.

---

## 📂 Struktura repozitáře

```text
random-projekty/
├── 📄 README.md
├── ✍️ kody_psane_rucne/
│   ├── Arduino/
│   │   ├── internet_monitor/
│   │   └── time-Brno-web/
│   └── Python/
│       ├── kalkulacka-(pc).py
│       └── pro RPI PICO nebo PC/
│           ├── o.py
│           ├── o_V2.py
│           └── algoritmus(komprese souboru)/
└── 🤖 kody_psane_pomoci_AI/
    ├── Arduino/
    │   └── poznamky-web1/
    ├── Python/
    │   ├── tetris.py
    │   ├── tetris(ai).py
    │   ├── dino.py
    │   ├── requirements.txt
    │   └── algoritmus(komprese souboru)-v2/
    ├── converter/
    ├── game_of_life/
    ├── mandelbrot_(BMP)/
    ├── mandelbrot_(JPG)/
    └── primes/
```

```mermaid
flowchart TD
    R([random-projekty]) --> H[✍️ Psané ručně]
    R --> A[🤖 Psané pomocí AI]

    H --> HA[Arduino]
    H --> HP[Python]
    HA --> HA1[internet_monitor]
    HA --> HA2[time-Brno-web]
    HP --> HP1[kalkulacka-pc]
    HP --> HP2[o.py / o_V2.py]
    HP --> HP3[komprese souboru]

    A --> AA[Arduino]
    A --> AP[Python]
    A --> AC[C projekty]
    AA --> AA1[poznamky-web1]
    AP --> AP1[tetris]
    AP --> AP2[komprese v2]
    AP --> AP3[DINO hra]
    AC --> AC1[converter]
    AC --> AC2[game_of_life]
    AC --> AC3[mandelbrot BMP/JPG]
    AC --> AC4[primes]
```

---

## 🧭 Ručně vs. AI

| | ✍️ `kody_psane_rucne/` | 🤖 `kody_psane_pomoci_AI/` |
|---|---|---|
| **Kdo psal kód** | já (alespoň většinu) | AI, většinou Claude |
| **Role AI** | maximálně dopilování | napsala celé |
| **Komentáře v kódu** | psané pomocí AI | psané pomocí AI |
| **Jazyky** | Python, Arduino (C++) | Python, C, Arduino (C++) |
| **Cíl** | naučit se to a vyzkoušet | rychle získat funkční prototyp |

## 🤖 Automatické Makefiley

Nové C a C++ projekty mohou získat Makefile automaticky:

```bash
python3 tools/update_makefiles.py
```

Generátor doplní chybějící Makefiley, aktualizuje jen předdefinované startovací šablony a vlastní Makefiley nechá beze změny. C/C++ projekty sestaví varianty podle přítomných zdrojů a knihoven.

### 🐍 Nativní Python buildy

Pro desktopové Python aplikace lze lokálně spustit:

```bash
cd kody_psane_pomoci_AI/Python
python -m pip install Nuitka==4.4.4
make check
make build
```

`make build` používá Nuitka a vytváří samostatné spustitelné soubory pro aktuální systém a procesor. Makefile je také v `kody_psane_rucne/Python`. Záměrně jsou zahrnuté jen dvě Tetris hry a PC kalkulačka; skripty pro Raspberry Pi Pico, dlouhotrvající trénink AI a programy generující či dekomprimující velmi velké soubory se do binárek nezahrnují.

Workflow **Build all native projects** se spustí automaticky po každém pushnutém commitu a lze jej spustit i ručně v GitHub Actions. Na runneru doplní chybějící Makefiley, sestaví C/C++ projekty a vytvoří Python artefakty pro Linux x86_64, Linux ARM64 a Windows x86_64. Windows ARM64 není v této konfiguraci podporován. Arduino projekty zůstávají mimo tento workflow.

---

## ✍️ Ručně psané (`kody_psane_rucne/`)

### 🔌 Arduino (ESP32)

<details>
<summary><b>📡 internet_monitor</b> – monitorování internetového připojení</summary>

<br/>

Sketch pro ESP32, který sleduje stav internetového připojení.

- 📁 Složka: `kody_psane_rucne/Arduino/internet_monitor/`
- 📄 Soubor: `internet_monitor.ino`
- 🎛️ Testováno na: Arduino Nano ESP32

</details>

<details>
<summary><b>🕒 time-Brno-web</b> – webové hodiny s časem pro Brno</summary>

<br/>

ESP32 sketch, který zobrazuje čas pro Brno na webové stránce.

- 📁 Složka: `kody_psane_rucne/Arduino/time-Brno-web/`
- 🎛️ Testováno na: Arduino Nano ESP32

</details>

### 🐍 Python

<details>
<summary><b>🧮 kalkulacka-(pc).py</b> – kalkulačka pro PC</summary>

<br/>

Jednoduchá kalkulačka psaná v Pythonu pro počítač.

- 📄 Soubor: `kody_psane_rucne/Python/kalkulacka-(pc).py`

</details>

<details>
<summary><b>🔢 o.py a o_V2.py</b> – generátor obřích čísel</summary>

<br/>

Experiment, který počítá gigantická čísla a zapisuje je řádek po řádku do `vysledky.txt`. Skript sleduje volné místo na úložišti. Ve verzi `o_V2.py` se po poklesu pod 50 % volného místa zastaví a soubor přejmenuje na `.zip`.

- 📁 Složka: `kody_psane_rucne/Python/pro RPI PICO nebo PC/`
- 🐍 Funguje na Raspberry Pi Pico (MicroPython) i na PC

> [!CAUTION]
> Skript postupně zaplňuje úložiště. Nespouštěj ho na zařízení, kde by ti to vadilo.

</details>

<details>
<summary><b>🗜️ Vlastní kompresní algoritmus</b> – delta komprese výsledků</summary>

<br/>

Místo ukládání celého obřího souboru se uloží jen **výchozí hodnota, přírůstek a konstanta**. Z nich se dá celý soubor zpětně dopočítat.

| Soubor | Co dělá |
|---|---|
| `o_pico_compress.py` | generuje čísla a po zaplnění úložiště vytvoří komprimovaný soubor s metadaty |
| `decompress_pc.py` | na PC z metadat soubor znovu zrekonstruuje |

- 📁 Složka: `kody_psane_rucne/Python/pro RPI PICO nebo PC/algoritmus(komprese souboru)/`

```mermaid
sequenceDiagram
    participant Pico as 🟣 RPi Pico
    participant File as 📄 vysledky.txt
    participant PC as 💻 PC
    Pico->>File: zapisuje čísla
    Pico->>Pico: málo místa → komprese
    Pico-->>PC: vysledky_compressed.dat
    PC->>PC: decompress_pc.py
    PC-->>PC: rekonstruovaný soubor
```

</details>

---

## 🤖 Psané pomocí AI (`kody_psane_pomoci_AI/`)

### 🔌 Arduino (ESP32)

<details>
<summary><b>📝 poznamky-web1</b> – webové poznámky</summary>

<br/>

ESP32 sketch pro webové poznámky.

- 📁 Složka: `kody_psane_pomoci_AI/Arduino/poznamky-web1/`

</details>

### 🐍 Python

<details>
<summary><b>🧱 Tetris</b> – dvě verze</summary>

<br/>

| Soubor | Poznámka |
|---|---|
| `tetris.py` | první verze |
| `tetris(ai).py` | rozšířenější verze |

- 📁 Složka: `kody_psane_pomoci_AI/Python/`

</details>

<details>
<summary><b>🦖 DINO</b> – hra pro terminál</summary>

<br/>

Jednoduchá nekonečná hra podobná offline dinosauru. Hlavní menu nabízí start, návod a ukončení; hra zvyšuje skóre a rychlost a generuje kaktusy i ptáky.

- 📄 Soubor: `kody_psane_pomoci_AI/Python/dino.py`
- 📦 Závislost: `blessed`
- 🎮 Ovládání: `SPACE` nebo `↑` skok, `↓` skrčení pod ptáky, `P` pauza, `M` hlavní menu, `R` restart po nárazu, `Q` ukončení

</details>

<details>
<summary><b>🗜️ Komprese souboru v2</b> – vylepšený algoritmus</summary>

<br/>

Vylepšená verze ručně psaného kompresního algoritmu.

- 📄 `o_pico_compress_v2.py`
- 📄 `decompress_v2.py`
- 📁 Složka: `kody_psane_pomoci_AI/Python/algoritmus(komprese souboru)-v2/`

</details>

### ⚙️ C

<details>
<summary><b>🔄 converter</b> – převodník BIN / HEX / DEC / ASCII</summary>

<br/>

Konzolový převodník mezi čtyřmi soustavami a ASCII textem.

- ✅ Podporuje vstup i výstup v **BIN, HEX, DEC a ASCII**
- ✅ Odděluje čísla mezerami, čárkami i podtržítky
- ✅ Hlásí chyby při špatném vstupu
- ✅ Výsledek umí uložit do souboru

```text
==============================
      BASE CONVERTER
==============================

1 BIN
2 HEX
3 DEC
4 ASCII
```

</details>

<details>
<summary><b>🧬 game_of_life</b> – Conwayova Hra života</summary>

<br/>

Hra života přímo v terminálu. Svět má 40×15 buněk, každý vygenerovaný svět proběhne 25 generací a po stisku **ENTER** se vytvoří nový.

- 📄 `main.c`, `game_of_life.c`
- 🪟 Přiložen hotový `game_of_life.exe`

</details>

<details>
<summary><b>🌀 mandelbrot (BMP a JPG)</b> – fraktály</summary>

<br/>

Dva generátory Mandelbrotovy množiny. Jeden ukládá obrázek do **BMP**, druhý do **JPG**.

| Složka | Soubor |
|---|---|
| `mandelbrot_(BMP)/` | `mandelbrot_BMP.c` |
| `mandelbrot_(JPG)/` | `mandelbrot_jpeg.c` |

- 🪟 V obou složkách je přiložený `mandelbrot.exe`

</details>

<details>
<summary><b>🔍 primes</b> – prvočísla pomocí Miller-Rabinova testu</summary>

<br/>

Vypíše všechna prvočísla do 10 000. Místo hrubé síly používá pravděpodobnostní **Miller-Rabinův test** se základy 2, 7 a 61, který je pro 32bitová čísla deterministický.

- 📄 `main.c`

</details>

---

## 🛠️ Použité technologie

| Oblast | Technologie |
|---|---|
| 🐍 Skriptování | Python 3, MicroPython |
| ⚙️ Systémové programování | C, GNU Make |
| 🔌 Mikrokontroléry | Arduino Nano ESP32, Raspberry Pi Pico |
| 🖼️ Grafika | BMP, JPG (generované z C) |
| 🌐 Webová část | ESP32 jako webový server |
| 🤖 Pomocník | Claude (Anthropic) |

---

## 🚀 Rychlý start

```bash
# 1) Stáhni repozitář
git clone https://github.com/jakub-obecny/random-projekty.git
cd random-projekty
```

### 🐍 Python

```bash
cd kody_psane_pomoci_AI/Python
python -m pip install -r requirements.txt
python dino.py

# nebo
python tetris.py
```

### ⚙️ C projekty

```bash
cd kody_psane_pomoci_AI/primes
make
./main          # na Windows: main.exe
```

Stejně to funguje pro `converter`, `game_of_life` i oba `mandelbrot` projekty. V některých složkách najdeš i hotový `.exe` pro Windows.

### 🔌 Arduino / ESP32

1. Nainstaluj [Arduino IDE](https://www.arduino.cc/en/software)
2. Otevři příslušný `.ino` soubor
3. V nabídce *Nástroje → Deska* vyber **Arduino Nano ESP32**
4. Pokud sketch používá Wi-Fi, doplň vlastní název sítě a heslo
5. Nahraj a sleduj sériový monitor

> [!NOTE]
> Nikdy necommituj své skutečné Wi-Fi heslo do veřejného repozitáře.

### 🟣 Raspberry Pi Pico (MicroPython)

1. Nahraj [MicroPython](https://micropython.org/download/rp2-pico/) do Pica
2. Zkopíruj skript z `pro RPI PICO nebo PC/` do zařízení
3. Spusť ho přes Thonny nebo jiný editor

---

## 🧪 Ukázky

```text
$ ./primes
2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, ...
```

```text
=== C GAME OF LIFE ===
World #1 | Generation 1/25
```

<div align="center">

<img width="320" alt="Obrázek z repozitáře" src="https://github.com/user-attachments/assets/cfd52b93-e803-4087-8edf-7625dc4609db" />

</div>

---

## 🔗 Cool odkazy

### 📚 Nástroje a dokumentace

| | Odkaz | K čemu |
|---|---|---|
| 🛠️ | [Arduino IDE](https://www.arduino.cc/en/software) | psaní a nahrávání sketchů |
| 🐍 | [Python.org](https://www.python.org/) | oficiální stránky Pythonu |
| 🟣 | [MicroPython](https://micropython.org/) | Python pro mikrokontroléry |
| 🍓 | [Raspberry Pi Pico](https://www.raspberrypi.com/products/raspberry-pi-pico/) | deska, na které to běží |
| 📟 | [PicoMite](https://geoffg.net/picomite.html) | BASIC pro Pico od Geoffa Grahama |
| ⚙️ | [GNU Make](https://www.gnu.org/software/make/) | build nástroj pro C projekty |
| 🤖 | [Claude](https://claude.ai) | AI, která pomáhala s kódem |

### 🧠 Zajímavé čtení k tématům v repozitáři

| | Téma | Odkaz |
|---|---|---|
| 🧬 | Hra života | [Wikipedie](https://cs.wikipedia.org/wiki/Hra_%C5%BEivota) |
| 🌀 | Mandelbrotova množina | [Wikipedie](https://cs.wikipedia.org/wiki/Mandelbrotova_mno%C5%BEina) |
| 🔍 | Miller-Rabinův test prvočíselnosti | [Wikipedia (EN)](https://en.wikipedia.org/wiki/Miller%E2%80%93Rabin_primality_test) |
| 🗜️ | Delta kódování | [Wikipedia (EN)](https://en.wikipedia.org/wiki/Delta_encoding) |
| 🧱 | Tetris | [Wikipedie](https://cs.wikipedia.org/wiki/Tetris) |

### 🎨 Použité služby pro vzhled README

- [Shields.io](https://shields.io/) – odznaky
- [Capsule Render](https://github.com/kyechan99/capsule-render) – animovaná hlavička
- [Readme Typing SVG](https://github.com/DenverCoder1/readme-typing-svg) – psací text
- [Mermaid](https://mermaid.js.org/) – diagramy přímo v Markdownu

---

## 🧩 Moje další repozitáře

| Repozitář | Popis |
|---|---|
| [🔌 arduino-projekty](https://github.com/jakub-obecny/arduino-projekty) | ESP32 sketche, mimo jiné webové hodiny, internet monitor a webové poznámky |
| [🟣 PicoMite-programy](https://github.com/jakub-obecny/PicoMite-programy) | programy v BASICu pro PicoMite |
| [🐍 snake-game](https://github.com/jakub-obecny/snake-game) | Snake pro micro:bit v MakeCode |
| [🌡️ temp-sensor-microbit](https://github.com/jakub-obecny/temp-sensor-microbit) | teploměr pro micro:bit v MakeCode |

---

## ❓ FAQ

<details>
<summary><b>Proč se repozitář jmenuje „random“?</b></summary>

<br/>

Protože tu není žádný společný plán. Co mě zrovna zaujme, to sem přistane.

</details>

<details>
<summary><b>Proč je kód rozdělený na „ručně“ a „AI“?</b></summary>

<br/>

Chci být upřímný v tom, co jsem napsal sám a co ne. Ruční složka je můj vlastní kód, AI složka je kód, který napsal AI asistent.

</details>

<details>
<summary><b>Funguje Arduino kód na jiné desce než Nano ESP32?</b></summary>

<br/>

Možná ano, ale netestoval jsem to. Piny a knihovny se mezi deskami liší, takže počítej s úpravami.

</details>

<details>
<summary><b>Na Windows mi nejde <code>make</code>. Co teď?</b></summary>

<br/>

V některých složkách najdeš hotový `.exe`. Jinak si nainstaluj MinGW nebo použij WSL.

</details>

<details>
<summary><b>Může se mi zaplnit disk?</b></summary>

<br/>

U skriptů `o.py`, `o_V2.py` a `o_pico_compress.py` ano, to je jejich účel. Hlídej si volné místo.

</details>

---

## 🤝 Zpětná vazba

Našel jsi chybu, máš nápad nebo se chceš na něco zeptat?

- 🐛 Otevři [issue](https://github.com/jakub-obecny/random-projekty/issues)
- ⭐ Pokud se ti něco líbí, dej repozitáři hvězdičku

<div align="center">

<br/>

**Vyrobeno s ☕, zvědavostí a trochou pomoci od AI**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1f6feb,50:238636,100:0d1117&height=120&section=footer" alt="footer" />

</div>
