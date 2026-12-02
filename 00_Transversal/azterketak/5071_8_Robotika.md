8. ATALA

Robotika eta Adimen Artifiziala: Sense-Plan-Act zikloa

# Robotika eta IA

## 08.1 Sarrera: zergatik mugitzen dira 2026ko robotak gizakien antzera?

Imajinatu 2018ko fabrika klasikoa Mercedes-Benz Gasteizen. Robotak zeuden, bai — baina kaxa gorrien atzean, langileengandik bereizita. Robotek mugimendu errepikakorrak egiten zituzten, eskuz programatuta, milimetro batean berdinak segundo guztietan. Argia falta bazitzaien ere ez zuten ezer ikusten.

Hopa zaitez 2026ra. Sartu zara Mercedes-eko muntaketa-lerro berrira. Han lan-eremu komuna ikusten duzu: gizakiak eta robotak elkarrekin. Robotak norantz mugitzen den objektu bat ikusten du, bere trajektoria moldatzen du momentuan bertan, eta gizakia hurbiltzen denean abiadura jaisten du automatikoki. Pertsona bati eskua eskaintzen badio, ez zaitu kolpatuko. Eta gauez, bere kabuz, ikastorduetan ez ditu pertsonak ikusten… eta abiadura osoan lan egiten du.

Gertatu dena ez da magia. Sense-Plan-Act zikloa da, adimen artifizialarekin osatuta.

FUNTSEZKO IDEIA

Roboten "iraultza" 2024-2026an ez da hardware berrian egon — VLA ereduetan dago. Vision-Language-Action ereduek (RT-2, OpenVLA, π₀) LLM teknologia robotetara ekarri dute. Aginduzko hizkuntzaz egiten zaie galdera ("hartu botila gorria") eta erantzuten dute mugimendua eraginez, ez testuz.

1. Irudia: Sense-Plan-Act zikloa — robotika autonomoaren paradigma

### ZER IKASIKO DUZU MODULU HONETAN

OHARRA

Sarrerako ariketa. Hartu 5 minutu eta zerrendatu paperean 8 robot mota zure egunean topatu daitezkeenak: hasieran zaila dirudi, baina iturriak asko dira. Adibideak: aspiradore-robotak (Roomba), drone-ak, kotxeen parking assist, supermerkatuko pick&place automatikoak, telefonoaren keinu-detekzioa… Konparatu zerrenda ondokoarekin. Espero baino askoz robot gehiago bizi dira gure inguruan.

# Kontrol-paradigmak eta arkitektura fisikoa

## 08.2 Sense-Plan-Act zikloa (oinarria)

SPA (Sense-Plan-Act) robotika autonomoaren paradigma fundamentala da. 1969an Shakey roboteko ikertzaileek formalizatu zuten Stanford-en, eta gaur arte mantendu da, adimen artifizialak hura sakontzeari esker.

DEFINIZIOA

Robotika autonomoaren oinarrizko paradigma, hiru fasetan banatua: Sense (sentsoreen bidez datuak bildu), Plan (datuak prozesatu eta erabakia hartu) eta Act (aktuadoreen bidez mundua aldatu). Zikloa segundoko 100-1.000 aldiz exekutatzen da etengabe.

Hiru faseak banaka:

### SENSE (SUMATU)

Datuak biltzen ditu sentsoreen bidez. Hau errealitate fisikoaren digitalizazioa da: ingurune analogikoa (argia, distantziak, indarrak) zenbaki-bihurtu robotaren prozesadoreak ulertzeko.

### PLAN (PLANIFIKATU)

Datuak prozesatu eta erabakia hartzen du. Hau da non adimen artifiziala sartzen den. Erabaki hori izan daiteke:

• "Mugitu eskuinera 30°"

• "Aurrera 50 cm"

• "Pertsona bat dut aurrean — gelditu"

### ACT (ERAGIN)

Mundu fisikoa aldatu. Aktuadoreek seinale elektrikoak fluxu mekaniko bihurtzen dituzte: motorrak biratzen dira, pistoiak luzatzen, gripper-a ixten.

ADIBIDEA

Roomba bati zikloa aplikatuta. Aspirador robotek SPA zikloa segundoko 20 aldiz exekutatzen dute:

1. Sense: distantzia-sentsoreek (infragorria + ultrasoinuak) ingurua eskaneatzen dute. "Ezkerrean horma 12 cm-ra dago".
2. Plan: algoritmoak erabakitzen du: "Eskuinetara biratu 30°, oraindik garbitzeko 4 m² ditut".
3. Act: gurpilen motorrak biratzen dira, robota mugitzen da.
4. Atzera Sense-ra: ingurua aldatu da, errepikatu.

### SPA-REN MUGAK: KONTROLAREN BILAKAERA

SPA klasikoa sekuentziala zen (Sense → osorik prozesatu → Plan → osorik kalkulatu → Act → atzera hasi). Industria errealean motelegia zen ingurune dinamikoetarako. Bilakaera modernoa:

## 08.3 Pertzepzio-sistemak (sentsoreak)

Robotak bi sentsore-mota behar ditu funtzionatzeko:

DEFINIZIOA

Robotaren barneko egoera aztertzen duten sentsoreak (artikulazioen angeluak, bateria, temperatura, motor-karga). Robot batek bere buruari buruz dakiena.

DEFINIZIOA

Inguruko mundua sumatzen duten sentsoreak (objektuak, distantziak, argia, soinua). Robot batek munduari buruz dakiena.

2. Irudia: Sentsoreak — propio- vs exteroceptiboak

### SENTSORE PROPIOCEPTIBOAK

FUNTSEZKO IDEIA

IMU sentsoreek bi eratan neurtzen dute: estatikoa (grabitate eta makurdura) eta dinamikoa (azelerazioa). Zure mugikorrak ere bat dauka — horregatik biratzen da pantailaren orientazioa.

LiDAR (Light Detection and Ranging)

Argi-pultsuak igortzen ditu eta isladaren denbora neurtzen du distantzia kalkulatzeko. Zehaztasun milimetrikoa lor dezake.

3. Irudia: LiDAR motak konparatuta

OHARRA

Iturria: hornitzaileen datu komertzialak, 2026ko maiatza (Benewake, SICK, Velodyne, Robosense, Hesai). Range eta zehaztasun-balioak konfigurazio estandarrekoak dira eta urtez urte aldakorrak — hornitzaile bakoitzaren product brief eguneratuetan egiaztatu behar dira.

ADIBIDEA

AMR-ak Eroski biltegian. Eroski-Bittor Garbiñe biltegiak LiDAR 2D-ekin hornitutako AMR-ak (Autonomous Mobile Robots) erabiltzen ditu paketeak garraiatzeko. 270°-ko eskaneatzea, 20 m-ko irismena, ±30 mm zehaztasuna. Roboten arteko talkak ekiditeko kalitate handikoa baina kostu egokia (~2.000 € sentsoreko) — 3D LiDAR-en behar handirik ez baitago horma artean.

Kamerak (RGB, RGB-D, termikoak)

Pertzepzio-modulurik aberatsena, baina konplexuena:

• RGB: argazki estandarra (3 kanal). Eredu neuronalen sarrerarako oinarrizkoa.

• RGB-D: RGB + sakonera (Microsoft Kinect, Intel RealSense). Pertsona-jarraipenarako klasikoa.

• Estereoa: bi kamerak distantzia kalkulatzen dute triangulazioaren bidez.

• Termikoak: argi-falta egoeretan (gauez, ke tartean) baliagarriak. Adibidea: FLIR A65 (640×512 px, 0.05 °C-ko sentsibilitatea).

Beste sentsore batzuk

### SENSOR-FUSIOA

Sentsore bakar bat ez da inoiz nahikoa: denek dituzte mugak. Sensore-fusioa algoritmoek (Kalman iragazkia da klasikoena) hainbat sentsoreren datuak konbinatzen dituzte akatsak konpentsatzeko.

13. Irudia: Sentsore-fusioa — kamera + LiDAR + IMU bat egiten Kalman iragazkiarekin

ARIKETA 1.1   ·   45 min  taldeka

Egoera. Ikastetxean Arduino-ak eta HC-SR04 ultrasoinu-sentsoreak daude.

Eginkizuna:

1.  Konektatu HC-SR04 sentsorea Arduino-ra.

2.  Idatzi sketch bat distantzia segundoero neurtzen duena (pulseIn() funtzioa erabiliz).

3.  Test: Gerturatu eta urrundu eskua sentsoreari. Idatzi paperean: zer akats detektatu dituzu? (txori-soinuak, gauza biguinak, angeluak).

4.  Kalkulatu zer fidagarritasun-tarte ematen dituen sentsoreak (irakurketa 10 errepikatuetatik akats batekin).

Eztabaidatzeko: Zergatik ezin du sentsore bakar batek robot autonomo bat sostengatu? Zer bigarren sentsore sartuko zenuke fidagarritasuna hobetzeko?

## 08.4 Akzio-sistemak (aktuadoreak eta efektoreak)

Behin erabakia hartuta, mundua aldatu behar du robotak. Hori egiten dute aktuadoreek.

### AKTUADORE-MOTAK

4. Irudia: Aktuadore motak — elektriko vs hidrauliko vs neumatiko

FUNTSEZKO IDEIA

Boston Dynamics-ek 2024an Atlas-en hidraulika utzi zuen eta erabat elektrikora pasatu zen 2026ko produkzio-bertsiorako. Arrazoia: mantentze-erraza, isiltasuna, IA-loop-ekiko zehaztasuna. Hidraulikak indar gehiago du, bai, baina kirurgia robotikoan, cobot-etan eta etxe-erabilerarako elektrikoa izugarri da nagusi.

### EFEKTOREAK (GRIPPERRAK)

Efektorea (end-effector) robotaren besoaren azken puntua da, mundua benetan ukitzen duena. Ataza-mota desberdinetarako efektore-mota desberdinak:

5. Irudia: Efektore-motak (gripper-ak)

ADIBIDEA

Tesla Optimus eta arrautzak. Optimus-en eskuek 11 DoF banakoak dituzte. Aurkezpen batean (2024) arrautza bat behatzekin hartzen ari zen errealtasunez, apurtu gabe. Zaila iruditzen ez zaizu? Robotaren behatzetan indar-sentsoreak daude, eta indarra detektatzen ari da; presioa "zertxobait" handitzea hausturarako mehatxua izango litzateke. Hau da soft robotics eta biomimetikaren integrazioa.

ARIKETA 1.2   ·   30 min  banaka

Egoera. Bost ataza-eskaera dauzkagu mahai gainean.

| Eskaera | Aukeratzeko |
|---------|-------------|
| A | Kotxe-piezak muntaketa-lerroan transferitu (15 kg) |
| B | Egunero ehunka huevo paketatu fabrika batean |
| C | Almazenean kartoizko kaxak palet-era pasatu |
| D | Robot-kirurgian guraizearen punta gidatu |
| E | Itsasoaren hondotik zaborra biltegiratu (botilak, latak…) |

Eginkizuna: Eskaera bakoitzeko efektore-mota aukeratu (paralelo / antropomorfikoa / hutsezkoa / elektro-imana / soft) eta bi esaldietan justifikatu zergatik.

Eztabaidatzeko: Egoera horiek aldakorrak izango balira (adib. piezak forma desberdinekoak), zer eraginarekin egokituko zenuke aukera?

# Sistema-analisia eta kontrol zinematikoa

## 0.5  Mugimenduaren oinarriak: askatasun-graduak eta espazioak

DEFINIZIOA

Robot batek modu independentean egin ditzazken mugimendu kopurua da. 3D-an gorputz zurrun batek gehienez 6 DoF ditu: 3 translazio (X, Y, Z) eta 3 rotazio (roll, pitch, yaw). Robot industrial estandar batek 6 DoF-eko besoa du, edozein puntutan kokatu daiteke edozein orientazioan.

6. Irudia: DoF eta espazioak

KONTUZ

Pose vs kontrol-DoF AGV ez-holonomikoetan.

AGV ez-holonomiko batek (kotxe baten antzera) pose planarra 3 DoF-koa du (X, Y, θ), baina kontrolagailuak ez dira independenteak: ez du albo-mugimendurik ahalbidetzen (ezin da gurpilen norabidea aldatu gabe albotik joan). Hori da ez-holonomia: posean 3 DoF, baina kontrolean 2 input bakarrik (abiadura lineala eta angeluarra). AMR holonomikoek (Mecanum-gurpilekin) hiru kontrol-input independenteak dituzte.

### ESPAZIO ARTIKULARRA VS CARTESIARRA

Bi modu daude robot baten posizioa adierazteko:

Espazio artikularra: angelu bakoitza modu zuzenean.

Besoak: (θ1, θ2, θ3, θ4, θ5, θ6) = (30°, 45°, -20°, 0°, 90°, 0°)

Espazio cartesiarra: efektorearen kokapena hiru dimentsiotan.

Efektorea: (X, Y, Z, roll, pitch, yaw) = (0.5m, 0.3m, 0.8m, 0°, 90°, 0°)

FUNTSEZKO IDEIA

Bi modu hauek baliokideak dira matematikoki, baina planifikazio-aldetik desberdinak: ikasleentzat espazio kartesiarrean errazagoa da pentsatzea ("hartu botila, X puntutan dagoena"); robot-motoreentzat espazio artikularra behar dute ("biratu junturak θ1=30°, θ2=45°…").

## 08.6 Modelatze zinematikoa: zuzena vs alderantzizkoa

Bi espazioen artean salto egiteko, zinematika matematikoak erabiltzen dira. Bi norabide:

7. Irudia: Zinematika zuzena vs alderantzizkoa

DEFINIZIOA

Angeluetatik posiziora: artikulazio bakoitzaren angeluak ezagutuz, efektorearen kokapena (X, Y, Z) eta orientazioa kalkulatzen ditu. Matematikoki erraza (matrize biderketa) eta soluzio bakar bat beti.

DEFINIZIOA

Posiziotik angeluetara: helburu-puntua eman eta artikulazio-angeluak kalkulatu. Matematikoki zailagoa: askotan soluzio anitz ditu (gauza bera goitik edo behetik etorri); batzuetan soluziorik gabe (puntua robotaren irismenetik kanpo).

### ZINEMATIKA ZUZENA ADIBIDEA

INPUT:  (θ1, θ2, θ3) = (30°, 45°, -20°)
OUTPUT: (X, Y, Z) = (0.42, 0.55, 0.80)

Erraza matematikoki: matriz biderketak bakarrik. Soluzio bakar bat beti.

### ZINEMATIKA ALDERANTZIZKOA ADIBIDEA

INPUT:  (X, Y, Z) = (0.5, 0.3, 0.8)
OUTPUT: (θ1, θ2, θ3) = ???

Zailagoa: askotan soluzio anitz ditu (ikusi zure besoa: gauza bera lortu dezakezu goitik edo behetik etorrita). Batzuetan soluziorik gabe (puntua robotaren irismenetik kanpo dago).

ADIBIDEA

Zure besoa zinematika alderantzizkoa eginez. Hartu zerbait mahai gainetik. Ez ezazu pentsatu "biratu sorbalda 30° eta ukondoa 45°" — hori zinematika zuzena izango litzateke. Pentsatu: "gauza HORI hartu nahi dut". Zure garunak automatikoki zinematika alderantzizkoa kalkulatu du, soluzio bat aukeratu, eta motor-aginduak bidali. Robotek hori algoritmoekin egin behar dute (Newton-Raphson iteratiboa, gradiente-jaitsiera…).

### ZINEMATIKA DIFERENTZIALA (MUGITZEN ARI DEN ROBOTAREN ABIADURA)

Besoaren abiadura (eta ez bakarrik posizioa) ere kalkulatu daiteke. Bertan matrize Jacobiarra sartzen da. Hori da PID kontrol-loopetan oinarrizkoa.

### TRAJEKTORIA-INTERPOLAZIOA

Robotaren besoa A puntutik B puntura mugitzeko, bide bat sortu behar da. Tresnak:

• Lerro zuzena espazio kartesiarrean (linear path): begiratzen erraza, baina ez beti egingarria.

• Trajektoria leuna espazio artikularrean (joint trajectory): junturak "leunago" mugitzen dira, baina bidea ez da lerro zuzen bat espazioan.

• Spline-bidezkoak: kurba-leunak abiadura eta azelerazioa mugatuekin.

KONTUZ

Trajektoria zuzen geometrikoa ≠ trajektoria zuzena artikulatuki.

Robot batek A-tik B-ra lerro zuzen bat marrazteko espazio kartesiarrean, juntura bakoitza kurba ez-lineala egin beharko du. Hor algoritmoaren karga konputazionala handitzen da.

### SINGULARITATEAK

Singularitatea = robotak konfigurazio jakin batean askatasun-gradu bat galtzen duenean. Adibide tipikoak:

• Besoa luzatuta osorik: ez du muga "luzatzeko" gehiago.

• Hiru juntura lerrokatuta: rotazio bat anbiguoa bilakatzen da (zein juntura ari da biratzen?).

Singularitate batek abiadura infinitua eskatu dezake teorikoki, edo robota trabatu. Algoritmoek detektatu eta inguratu behar dituzte.

# Programazio-teknikak: klasikoa vs Adimen Artifiziala

Robotaren "burmuina" programatzeko bi paradigma nagusi daude, eta gaur egun biak elkartzen dira sistema hibridoetan.

### SISTEMAK ERREGELETAN OINARRITUTA

Lehen robotak (eta industria askotan oraindik) erregela esplizituak programatzen zituzten:

1. Mugitu posizio_1-era
2. Itxi gripper-a
3. Mugitu posizio_2-ra
4. Ireki gripper-a
5. Itzuli posizio_inicial-era
6. ITZULI 1.era

Ondo funtzionatzen du ingurune kontrolatuetan: lerro-muntaketa, puntu-soldadura. Baina erabat kraskatzen da ingurune dinamikoetan.

### MAKINA-EGOERA FINITUAK (FSM — FINITE STATE MACHINE)

Konplikazio txikiago bat: egoera-zerrenda egin eta egoera-arteko trantsizio-arauak finkatu.

EGOERA: ZAIN
  Sentsoreak: pakete bat detektatzen badu →
EGOERA: HARTU
  Itxi gripper-a, jaso →
EGOERA: GARRAIATU
  Mugitu helmugara →
EGOERA: ASKATU
  Ireki gripper-a → ZAIN

### PID KONTROLAGAILUA

PID = Proportzionala + Integrala + Derbatiboa. 60 urte baino gehiagoko algoritmoa eta oraindik nagusi robotika industrialean.

8. Irudia: PID kontrol-loop diagrama

Funtzionamendu-eredua:

ADIBIDEA

PID drone batean. Drone-ak PID-en lau begizta ditu paraleloan: roll, pitch, yaw eta altuera. Helburua 0° makurdura mantentzea bada, IMU-k 5° makurdura detektatu eta:

- P: motorrari "txikitu indarra %30, errorea handia da" esatea.
- I: 5 segundotan beti 2°-ko desbideraketa baldin badu, "txikitu pixka bat gehiago etorkizunean".
- D: drone-a azkar itzultzen ari bada zerora, "moteldu, ez gainditu zerora".

PID-en mugak

Sistema linealak suposatzen ditu. Errealitatean:

• Lurraren marruskadura ez da uniformea.

• Besoak deformatu egiten dira karga handiarekin.

• Klima-aldaketak parametroak aldatzen ditu.

Ondorioz, kalibrazio etengabea ohikoa eta beharrezkoa da. Hor sartzen da adimen artifiziala.

## 01.7  IA-bidezko programazioa

DEFINIZIOA

Robotak ez du erregelarik jasotzen — bere ekintzen emaitza baizik. Sariak eta zigorrak jasotzen ditu eta proba eta erroretik ikasten du, politika-ereduaren parametroak eguneratuz iterazio bakoitzean.

Nola funtzionatzen du:

1.  Egoera $s$ — robotak ingurua eta bere burua ikusten du.

2.  Akzioa $a$ — eredu neuronalak ekintza bat aukeratzen du.

3.  Sari $r$ — emaitza onarekin sari positiboa, txarra bada negatiboa.

4.  Politika eguneratu — sari gehiago ekartzen dituen ekintzak hobetsi.

Adibideak:

KONTUZ

RL ezin da hardware errealean gehienetan entrenatu.

Robotari milaka miloi proba behar dituen RL-ak. Robot fisiko hori egin nahi izanez gero, apurtu egingo litzateke lehen 1.000 saiakeren ondoren. Soluzioa: simulazioan entrenatu (atal "Biki digitalak" ikus), gero errealera transferitu (Sim-to-Real).

### VLA EREDUAK (VISION-LANGUAGE-ACTION)

DEFINIZIOA

Ikusmena + Lengoaia + Akzioa ereduak: ChatGPT-ren teknologia robotetara eramaten duten eredu fundazionalak. Hizkuntz-agindu bat eta kamera-irudi bat sarrera gisa hartu eta akzio-token sekuentzia bat sortzen dute zuzenean (move_arm, rotate_wrist, close_gripper). RT-2, OpenVLA eta π₀ dira erreferentziak.

Bilakaerarik handiena 2023-2026an: LLM teknologia robotetara ekartzea.

9. Irudia: VLA ereduak — bistalia + lengoaia + akzioa

RT-2 (Google DeepMind, 2023) izan zen lehenengoa: Vision-Language Model bat (LLM ikusmenarekin) bere irteerak akzio-token gisa eman zitzakeena:

Sarrera:
  - Kamera-irudia: sukaldea ikusten da
  - Hizkuntz-agindu: "Hartu mahaian dagoen botila"
  - Robot-egoera: besoa erdipuntuan

Irteera:
  [move_arm 0.3 0.5 0.8]
  [rotate_wrist 45]
  [close_gripper 0.7]

Eredu honek trillaka tokeneko Internet-corpus batean ikasi du, eta benetako munduaren ezagutza dauka. Adibideak:

ADIBIDEA

RT-2-ren orokortzea. Esan diozu robot bati: "Platanoaren azala basurara bota." Eredua inoiz ez da entrenatu platano azalen kasu zehatz horretan, baina dakizki:

- Platano azala jan ondoren = zaborra
- Zaborra = basura-ontzira
- Ontzia = sukaldeko ertzean (bere training-aren testuinguruan tipikoa)

Eta uztartzen ditu: ingurua eskaneatu, platano azala detektatu, basura-ontzia identifikatu, beso-trajektoria sortu eta eragin. Inoiz ez du eszena hori ikusi entrenamenduan.

Eredu fundazionalen 2026ko egoera

OpenVLA kasua oso interesgarria da: 8 aldiz txikiagoa RT-2 baino, baina 29 ataza-ebaluaziotan %16,5 hobea izan da. Open-source izateak komunitateak berregokitzea utzi du.

## 01.8  Nabigazioa: SLAM eta path planning

DEFINIZIOA

Robotak aldi berean ingurua mapeatzen du eta bere posizioa estimatzen du mapa horretan. Roomba batek hori egiten du; Tesla Autopilot-ek ere bai. Algoritmo nagusiak: EKF-SLAM, Particle Filter, Graph-SLAM (g2o, GTSAM), Visual SLAM (ORB-SLAM) eta LiDAR-SLAM.

10. Irudia: SLAM bidezko mapaketa

Algoritmo nagusiak:

### PATH PLANNING (BIDE-PLANIFIKAZIOA)

Ingurune mapatua dagoenean, bi puntu eman eta bidea kalkulatu:

# Garapen- eta simulazio-tresnak

## 01.9  ROS (Robot Operating System) middleware-a

DEFINIZIOA

Sistema eragile bat EZ DA (izenak nahasten du). Middleware bat da: hardwarea eta softwarea konektatzeko abstrakzio-geruza. Industria-estandarra robotika ikerketan eta hedapen profesionalean. Bertsio nagusia gaur 2026an: ROS2 (Humble, Iron, Jazzy banaketak), DDS protokoloan oinarritua.

11. Irudia: ROS arkitektura + Gazebo simulazioa

### ROS-EN KONTZEPTU NAGUSIAK

### ROS1 VS ROS2

FUNTSEZKO IDEIA

ROS2-aren onura nagusia sistema banatua da. Robot baten nodo desberdinak makina desberdinetan exekutatu daitezke. Adibidez: ikusmen-prozesamendu astuna PC-an, motor-kontrola robot-barneko Raspberry Pi-an. Komunikazio-protokoloak (DDS) hori automatikoki kudeatzen du.

### ADIBIDE PRAKTIKOA: NODO BAT PUBLIKATZEN

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HelloPublisher(Node):
    def __init__(self):
        super().__init__('hello_publisher')
        self.publisher = self.create_publisher(String, 'greetings', 10)
        self.timer = self.create_timer(1.0, self.publish_message)
    
    def publish_message(self):
        msg = String()
        msg.data = 'Kaixo, robotika klase!'
        self.publisher.publish(msg)

rclpy.init()
node = HelloPublisher()
rclpy.spin(node)

## 01.10  Biki digitalak: Gazebo eta Webots

Biki digitala = robot fisikoaren simulazio bertikal osoa ordenagailuan. Bi onura nagusi:

1.  Hardware-arriskurik gabe probatu — robotak ezin du erori, kaltea egin, ez bere burua kaltetu.

2.  1.000 aldiz azkarrago entrenamendua exekutatu daiteke (RL-arentzat ezinbestekoa).

### TRESNAK

### SIM-TO-REAL TRANSFERENTZIA

Erronka nagusia: simulazioan ondo dabilen eredua mundu errealean ez beti.

Arrazoiak:

• Marruskadura edo lurraren gainazalaren forma ez dira simulazioan zehazki errepresentatzen.

• Sentsoreen zarata (LiDAR, kamera).

• Aktuadoreen erantzun-denbora erreala desberdina da.

Soluzioak:

ADIBIDEA

ANYmal kuadrupedoa. ETH Zurich-eko ANYmal kuadrupedoak (4 oin-robotak, bere arrebagandik etorri zen Boston Dynamics-en Spot) RL-an entrenatzen dira NVIDIA Isaac Sim-en. 24 ordutan, 4.000 robot paraleloan simulatzen dira. Horrek, mundu errealean, 9 urteko esperientzia bat ematen die robotei. Gero hori errealera transferituta, lurzoru eskorga, irristagarri eta ezegonkoretan ibiltzeko gai dira.

# Diseinua eta hedapena ingurune errealetan

OHARRA

Sakontzeko: etika eta araudia modulua. Atal hau robot fisikoaren segurtasunean zentratzen da (ISO 10218, ISO/TS 15066, kontaktu-indar mugak — robot-espezifikoa). Robot bati buruzko beste arrisku-mota garrantzitsuak (eraso adversarialak ikusmen-sentsoreetara, VLA prompt injection-a, datu pribatuen bilketa kameretatik) etika_araudia/ moduluan landuko dituzu:

- segurtasuna/ — adversarial attacks, data poisoning, prompt injection (VLA-etara aplikatua)
- marko_legala/ — robot-zaintzen GDPR-eskakizunak
- bestelakoak/ — lan-mundua eta ordezkatze-arazoak

## 01.11  Bideragarritasun teknikoa eta arkitektura-aukeraketa

Robot bat enpresan jartzeko, bideragarritasun-azterketa da lehen pausoa.

### ERABAKI-IRIZPIDEAK

### AURREKONTUAREN BANAKETA TIPIKOA

KONTUZ

Integrazioa beti garestiagoa estimatutakoa baino.

Industria-arrunta da hardware-aurrekontua bikoiztea integrazioan. Cobot bat 30.000 € kosta liteke; baina ikastolak osorik integratzeko, sentsore osagarriak, segurtasun-hesi eta entrenamendu-orduekin, 70.000-100.000 € izan daiteke proiektu osoan.

## 01.12  Cobotak eta Giza-Robot Interakzioa (HRI)

DEFINIZIOA

Robotak fisikoki gizakiekin lan egiteko diseinatua, hesi gabe. Bereizgarriak: indar-mugatzaileak juntura bakoitzean (pertsona ukitzen badu berehala gelditzen da), ertzak biribilduak kalterik ez egiteko, abiadura mugatua (gehienetan <1 m/s) eta estaldura biguna zenbait eredutan. ISO/TS 15066 araudiak gobernatzen ditu.

Eredu nagusiak 2026an:

### GIZA-ROBOT INTERAKZIOA (HRI)

HRI disziplina osoa da: robotek pertsonekin nola interaktzen duten.

Modalitate nagusiak:

## 01.13  Segurtasun-marko eta araudiak

Robotek, beti, segurtasun-arauak bete behar dituzte. Cobot-ek bereziki, gizakiekin lan egiten dutelako.

12. Irudia: Atlas vs Optimus + Cobot zona segurua

### ARAU NAGUSIAK

### LAN-ZONAK COBOT BATEAN

ISO/TS 15066 arabera, cobot batek lau modu izan ditzake gizakiekin lan egiteko:

1.  Safety-rated monitored stop: pertsona inguruan badago, robota gelditzen da.

2.  Hand guiding: pertsonak eskuz gidatzen du robota.

3.  Speed and separation monitoring: robotek abiadura mugatzen du distantzia-arabera.

4.  Power and force limiting: kontaktu-egoeran ere kalterik ez (gehienetan erabilia).

### KONTAKTU-INDAR MUGAK

ISO/TS 15066-k gorputz-zati bakoitzeko indar-mugak ezartzen ditu:

FUNTSEZKO IDEIA

Burua oso sentibera da: 28 N-ko muga 3 kilogramoko karga edukiz baliokidea da gutxi gorabehera. Cobot bat ez da diseinatu behar buruan kontaktua izateko — kontaktu hori ez dago aurreikusita arrisku-azterketan, ezta abiadura txikiagoarekin ere; ISO/TS 15066-k diseinu-arau gisa ezartzen du, ez garantia absolutu gisa.

ADIBIDEA

Tesla Autopilot eta auto-elektrikoaren segurtasuna. 2018-2024 urteen artean, Tesla-ren Autopilot-en istripuek pizten zuten zalantzazko arautegi-esparrua. Hardware-aldetik (sentsoreak, brake-sistemak) ondo zegoen, baina erabakiak hartzen zituen software-a zeharkatu egin zen UE eta AEBetako fiskal-bulegoek. 2024an EBko "AI Act"-ek auto autonomoak arrisku altuko sistematzat sailkatu zituen. Auditoretza-mota berriak agertu ziren. Robotetan ere bide bera dator.

# Laburpena eta gako-kontzeptuak

## 01.14  Modulu honetan ikasi duzuna

## 01.15  15 gako-kontzeptu buruz ikasteko

1.  Sense-Plan-Act: robotika autonomoaren paradigma fundamentala.

2.  Propiozeptiboa vs exteroceptiboa: barneko egoera vs inguruneko sentsoreak.

3.  LiDAR: argi-pultsuekin distantziak neurtzen dituen sentsorea.

4.  IMU: azelerazioa eta abiadura angeluarra neurtzen duen unitate inertziala.

5.  DoF: askatasun-graduak — robot batek modu independentean mugitu daitezkeen ardatzak.

6.  Zinematika zuzena vs alderantzizkoa: angeluetatik posiziora vs posiziotik angeluetara.

7.  Singularitatea: askatasun-gradua galtzen den konfigurazioa.

8.  PID: kontrol-algoritmo klasikoa (Proportzionala + Integrala + Derivatiboa).

9.  Reinforcement Learning: probaketa-erroretik ikasten duen IA-paradigma.

10.  VLA: Vision-Language-Action eredua (RT-2, OpenVLA, π₀).

11.  SLAM: aldi berean mapatzeko eta lokalizatzeko algoritmoa.

12.  Path planning: bide-planifikazio bi puntuen artean.

13.  ROS: robotika-middleware estandarra (Robot Operating System).

14.  Biki digitala: robotaren simulazio osoa (Gazebo, Webots, Isaac Sim).

15.  Cobot: gizakiekin batera lan egiteko diseinatutako robot kolaboratiboa.

# Glosarioa

# Erreferentziak

## 03.16  Iturri akademikoak

1.  Brooks, R. A. (1986). A robust layered control system for a mobile robot. IEEE J. Robotics & Automation.

2.  Thrun, S., Burgard, W., Fox, D. (2005). Probabilistic Robotics. MIT Press.

3.  Siciliano, B., Khatib, O. (eds.) (2016). Springer Handbook of Robotics, 2nd ed.

4.  Brohan, A., et al. (2023). RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control. Google DeepMind. arXiv:2307.15818

5.  Kim, M. J., et al. (2024). OpenVLA: An Open-Source Vision-Language-Action Model. Stanford. https://openvla.github.io

6.  Black, K., et al. (2024). π₀: A Vision-Language-Action Flow Model for General Robot Control. Physical Intelligence.

7.  Fox, D., Burgard, W., Thrun, S. (1997). The Dynamic Window Approach to Collision Avoidance. IEEE Robotics & Automation Magazine.

## 03.17  Tresnak eta industria

1.  ROS Documentation. https://docs.ros.org

2.  Gazebo Simulator. https://gazebosim.org

3.  Webots. https://cyberbotics.com

4.  NVIDIA Isaac Sim. https://developer.nvidia.com/isaac-sim

5.  Ultralytics YOLO. https://docs.ultralytics.com

6.  Hugging Face — Robotics models. https://huggingface.co/lerobot

## 03.18  Arautegia

1.  ISO 10218-1:2011. Robots and robotic devices — Safety requirements for industrial robots.

2.  ISO/TS 15066:2016. Robots and robotic devices — Collaborative robots.

3.  ISO 13849-1:2015. Safety of machinery — Safety-related parts of control systems.

4.  Reglamento (UE) 2024/1689 — EU AI Act (robotika kategorian).

## 03.19  Ekosistema profesionala 2026an

1.  Boston Dynamics Atlas (Production 2026). https://bostondynamics.com/atlas/

2.  Tesla Optimus Gen 2.5/3. https://www.tesla.com/optimus

3.  Figure AI Helix. https://figure.ai

4.  Universal Robots UR5e/UR10e. https://www.universal-robots.com

5.  International Federation of Robotics. Top 5 Global Robotics Trends 2026. ifr.org

| EGILEA |  |

| ZENTROA | Laneki — FP Euskadi |

| EDIZIOA | v1.0 |

| IKASTAROA | 2026 — 2027 |

| Atala | Galdera nagusia | Zer egingo duzu |

| 1. Arkitektura | Zer osagai fisiko ditu robot batek? | Sentsoreak eta aktuadoreak identifikatu |

| 2. Zinematika | Nola mugitzen da robot bat? | DoF kalkulatu eta zinematika ulertu |

| 3. Programazioa | Nola erabakitzen du robot batek? | PID vs RL vs VLA aukeraketa |

| 4. Tresnak | Non garatzen da kodea kostu txikienarekin? | ROS eta Gazebo erabili |

| 5. Hedapena | Nola jartzen da seguru langileekin? | Cobot zona-segurua diseinatu |

| Garaia | Eboluzioa | Adibidea |

| 1969-1990 | SPA klasikoa, sekuentziala | Shakey, robotak fabriketan kaxa gorrien atzean |

| 1990-2010 | Subsumption (Brooks) — geruza paraleloak | Roomba, intsektu-robotak |

| 2010-2020 | MPC (Model Predictive Control) — etorkizuna iragartzen | Auto autonomoak, drone-estabilizazioa |

| 2020-2026 | VLA ereduak — IA fundazionala SPA-ren barruan | RT-2, OpenVLA, Tesla Optimus |

| Sentsorea | Zer neurtzen du | Erabilera |

| Encoder | Artikulazio-angelua (zenbat biratu da) | Beso-juntura bakoitzean |

| IMU (Inertial Measurement Unit) | Azelerazioa eta abiadura angeluarra | Robot mugikorretan, drone-etan |

| Temperatura-sentsoreak | Motor-egoera | Babes termikoa |

| Korronte-sentsoreak | Motor-karga | Gehiegizko indarra detektatzeko |

| LiDAR mota | Rangea | Zehaztasuna | Kostua | Adibidea |

| 1D | 12-180 m | ±10 cm | <100 € | TF03 (Benewake) |

| 2D | 20-50 m | ±30 mm | 500-3.000 € | SICK LMS151 |

| 3D 360° | 60-150 m | ±15 mm | 5.000-30.000 € | Velodyne, Robosense |

| 3D frontala | 75 m | ±5 cm | 800-2.500 € | E1R, M1 Plus |

| Sentsorea | Erabilera | Mugak |

| Ultrasoinuak | Hurbileko distantziak (1-5 m) | Haizearekin akatsak, abiadura txikia |

| Infragorri (IR) | Hurbiltasun-detekzioa, beso-junturak | Albedo-arekiko sentibera |

| Indar/momentu sentsoreak | Eskularruan, junturatan | Kalibrazio konplexua |

| Familia | Funtsa | Indarra | Abiadura | Zehaztasuna | Erabilera tipikoa |

| Elektrikoa | Servomotor + encoder | Ertaina | Altua | Mikrometrikoa | Cobotak, kirurgia, humanoideak |

| Hidraulikoa | Olio-presio (>10.000 psi) | ITZELA | Ertaina | Ertaina | Makineria astuna, prentsak, salbamendua |

| Neumatikoa | Aire konprimitua (80-100 psi) | Ertaina | Oso altua | Eskasa | Pick-and-place, ontziratze |

| Efektore mota | Funtsa | Erabilera | Adibidea |

| Paralelo bi-hatza | Bi behatz lerro paraleloetan | Kaxak, pieza erregularrak | Industria klasikoa |

| Antropomorfikoa | Bost behatz, 11+ DoF eskuko | Forma irregularrak, fragilitateak | Tesla Optimus, Shadow Hand |

| Hutsezkoa (vacuum) | Aire-presio negatiboa | Kartoiak, paperak | Amazon biltegiak |

| Elektro-imana | Magnetismo aktibatua | Pieza metalikoak | Automozioa |

| Soft (silikona) | Aire-mailaren handitzea | Frutak, arrautzak | Soft robotics |

| Robot mota | DoF | Adibidea | Mugak |

| Beso industriala | 6 (edo 7) | KUKA KR6, ABB IRB | Lan-eremu finkoa |

| AMR holonomikoa | 3 (X, Y, θ) | Mecanum-gurpilak | Mantenimendu konplikatua |

| AGV ez-holonomikoa | 3 pose, kontrol murriztua | Auto klasikoak | Ezin alboz mugitu — kotxe baten antzera |

| Drone (cuadricóptero) | 4 | DJI, Parrot | Energia mugatua |

| Humanoidea | 30-56 (hornitzaileen datu publikoak, 2026ko maiatza) | Atlas, Optimus | Konplexutasun handia |

| Atal | Zer egiten du | Errore-formularen interpretazioa |

| P (Proportzionala) | Errorearen unean erantzun zuzena | "Zenbatekoa da errorea orain?" |

| I (Integrala) | Errore pilatua zuzendu | "Iraganean zenbat errore izan ditugu?" |

| D (Derivatiboa) | Aldaketak moteldu, oszilazioak ekidin | "Etorkizunean errorea zer norabidetan doa?" |

| Aplikazioa | RL-aren onura |

| Roomba bidaia-optimizazioa | Garbitze-eraginkortasun handiagoa |

| Robot azpi-uretako 6-DoF kontrola | PID-ek ezin dute turbulentzia tratatu |

| Quadrupedoen oin-jartzea (ANYmal) | Lurzoru irregularretan ibili |

| Optimus eskuetako feinmekanika | Lerro hutsak ezinezkoa eskuz programatzea |

| Eredua | Garatzailea | Parametro | Berezitasuna |

| RT-2 | Google DeepMind | 55B | Lehenengoa, hodeiean exekutatzen da |

| OpenVLA | Komunitatea (Stanford) | 7B | Open source, lokalean (NVIDIA Jetson Orin-ean) |

| π₀ (Pi-zero) | Physical Intelligence | ~3B | Trajektoriak denbora jarraituan, 50 Hz |

| Helix | Figure AI | (zehaztu gabe) | Humanoide-espezializatua |

| Algoritmoa | Funtsa | Erabilera |

| EKF-SLAM | Kalman iragazki hedatua | Zaharra, mugatua dimentsioan |

| Particle filter (FastSLAM) | Ehunka, "partikula", egoera posible daude modu probabilistikoan | Ingurune handiagoetan |

| Graph-SLAM (g2o, GTSAM) | Grafo bat egiten da, ondoren optimizatu | 2026ko estandarra |

| Visual SLAM (ORB-SLAM) | Kamera bakarrarekin | Drone-etan, telefonoetan |

| LiDAR-SLAM | LiDAR | Auto autonomoetan |

| Algoritmoa | Funtsa | Adibidea |

| A* (A izar) | Heuristika-bidezko bilaketa optimoa | GPS-aren oinarria |

| Dijkstra | Bide motza, baina motelagoa | Sare-grafoetan |

| RRT (Rapidly-exploring Random Tree) | Zorizko esplorazioa | Espazio handi konplexuetan |

| DWA (Dynamic Window Approach) | Lokala, oztopoak ekiditeko | Roomba-aren bahekoa |

| Kontzeptua | Definizioa | Adibidea |

| Nodo (node) | Programa independente bat zeregin zehatz batekin | /camera_node, /motor_controller |

| Mezua (message) | Datuak nodoek partekatzen dituztenak | sensor_msgs/Image, geometry_msgs/Twist |

| Topiko (topic) | Komunikazio-kanal bat (publisher-subscriber eredua) | /scan, /cmd_vel, /odom |

| Zerbitzua (service) | Galdera-erantzuna komunikazioa | add_two_ints |

| Akzioa (action) | Denboran luzea den ataza | move_to_goal |

| Paketea (package) | Funtzionalitate-multzo bat (instalatzen den unitatea) | slam_toolbox, nav2 |

| Bertsioa | Egoera 2026an |

| ROS1 (Noetic) | Zaharkitua, soportea amaitu da 2025ean |

| ROS2 (Humble, Iron, Jazzy) | Estandar berria — DDS (Data Distribution Service) erabiltzen du |

| Tresna | Filosofia | Egoera 2026ean |

| Gazebo (Ignition) | ROS-arekin estuki integratuta, fisika errealista (ODE, Bullet) | ROS2-aren egitezko estandarra (de facto) |

| Webots | Independentea, GUI atsegina, ikastolentzat aproposa | Open source (Cyberbotics) |

| NVIDIA Isaac Sim | GPU-zentrikoa, errealismo grafiko handia, IA-entrenamendurako | Industria-estandar berria 2025+ |

| PyBullet | Pythonentzat, sinpleagoa, RL-erako | Akademikoa |

| MuJoCo | Google DeepMind, oso azkarra | RL ikerketan nagusi |

| Estrategia | Funtsa |

| Domain randomization | Simulazioan parametroak ausaz aldatu, eredua sendotzeko |

| Sim+real fine-tuning | Sim-en oinarriz entrenatu, gero errealean azken polish-a egin |

| Digital twin live | Simulazioa eta erreala paraleloan exekutatu, datuak partekatuz |

| Irizpidea | Galderak |

| Atazaren naturaltasuna | Errepikakorra ala aldakorra? Egunean zenbat aldiz egiten da? |

| Inguruneko egitura | Ingurune kontrolatuan ala ez? Argia, lurra, oztopoak |

| Karga zinematikoa | Zer pisu? Zer abiadura? Zer zehaztasun? |

| Pertsonen presentzia | Lan-eremu komuna? Zenbat denbora? |

| Aurrekontua | CapEx (eros-kostua) + OpEx (mantentze + integrazioa) |

| ROI (Return on Investment) | Zenbat denboran amortizatzen da? |

| Atal | %-a aurrekontu osotik |

| Hardware (robota, sentsoreak) | 30-40% |

| Integrazioa (kableatua, ezarpena) | 20-30% |

| Software (programazio, lizentziak) | 15-25% |

| Segurtasuna (zelda, hesi argi-koltinak) | 10-15% |

| Mantentzea (urteko) | 5-10% |

| Marka / Modeloa | Karga | Erabilera tipikoa |

| Universal Robots UR5e/UR10e | 5/10 kg | Industria orokorra, ikastolak |

| ABB GoFa CRB 15000 | 5-10 kg | Muntaketa zehatza |

| Fanuc CRX | 5-25 kg | Automobilgintza |

| KUKA LBR iiwa | 7-14 kg | Sentsibilitate-aplikazioak |

| Franka Emika Panda | 3 kg | Ikerketa, hezkuntza |

| Interakzio mota | Adibidea |

| Manualki gidatua | Cobot-aren besoa eskuz mugitu programazio-pose-etarako |

| Hizkuntz-aginduak | "Eskuinetara biratu" (VLA-ekin posible) |

| Keinuekin | Eskuekin keinuak egin, robotak kameraz interpretatu |

| Pantaila ukigarria | Tablet bidez aginduak |

| Pieza-ekarpena | Pertsonak pieza eskaintzen dio robotari, robotak hartzen du |

| Araua | Edukia | Ezaugarria |

| ISO 10218-1/2 | Robot industrialen segurtasun-eskakizun orokorrak | Industria-mailako oinarria |

| ISO/TS 15066 | Cobot-ekiko biomekanika eta kontaktu-mugak | Bereziki lan kolaboratibo seguruan |

| ISO 13849 | Sistema kontroleko segurtasun-arkitektura | Robotaren erabakiak nola hartzen diren |

| EN ISO 12100 | Arrisku-azterketa metodoa | Diseinu-fasean aplikatzen da |

| IEC 60204 | Makinaria elektriko-segurtasuna | Kableatuari aplikatua |

| Gorputz-zati | Indarra max (transitory) | Indarra max (kuasi-estatikoa) |

| Burua | 90 N | 28 N |

| Lepoa | 150 N | 100 N |

| Bularraldea | 230 N | 140 N |

| Eskuak | 280 N | 140 N |

| Atala | Galdera nagusia | Erantzun laburra |

| 1. Arkitektura | Zer osagai fisiko ditu robot batek? | Sentsoreak (propio + extero) + aktuadoreak + efektoreak |

| 2. Zinematika | Nola mugitzen da robot bat? | DoF + espazio cartesiarra/artikularra + zinematika zuzena/alderantzizkoa |

| 3. Programazioa | Nola erabakitzen du robot batek? | PID (klasikoa) + RL/VLA (IA) + SLAM/path planning |

| 4. Tresnak | Non garatzen da kostu txikienarekin? | ROS2 + Gazebo/Webots biki digitalak |

| 5. Hedapena | Nola jartzen da seguru langileekin? | ISO 10218 + ISO/TS 15066 + cobot lan-zonak |

| Terminoa | Definizioa |

| Aktuadorea | Seinale elektrikoa mugimendu mekaniko bihurtzen duen gailua. |

| AGV | Automated Guided Vehicle. Bide aurrez markatuetan ibiltzen den robot mugikorra. |

| AMR | Autonomous Mobile Robot. Bere bidea aukeratzen duen robot mugikorra. |

| Cobot | Collaborative Robot. Pertsonekin batera lan egiteko diseinatua. |

| DoF | Degrees of Freedom. Askatasun-graduak. |

| Efectorea | Robotaren brazoaren amaierako tresna (gripper, soldagailu…). |

| Encoder | Artikulazio-angelua neurtzen duen sentsorea. |

| Exteroceptiboa | Inguruneko datuak biltzen dituen sentsorea. |

| FSM | Finite State Machine. Egoera-finiteen makina. |

| Gripper | Heltzeko efectorea. |

| HRI | Human-Robot Interaction. Giza-robot interakzioa. |

| IMU | Inertial Measurement Unit. Azelerazioa + biraketa angelarra. |

| ISO 10218 | Robot industrialen segurtasun-araua. |

| ISO/TS 15066 | Cobot-en biomekanika eta kontaktu-mugak araua. |

| Kalman iragazkia | Sentsore-fusiorako algoritmo probabilistikoa. |

| LiDAR | Light Detection and Ranging. Laser-pultsuekin distantziak neurtzen ditu. |

| MPC | Model Predictive Control. Etorkizuneko-egoera iragartzen duen kontrola. |

| Path planning | Bide-planifikazio bi puntuen artean. |

| PID | Proportional-Integral-Derivative. Kontrol-algoritmo klasikoa. |

| Propioceptiboa | Robotaren bere egoera neurtzen duen sentsorea. |

| Reinforcement Learning | Sariak/zigorrak bidez ikasten duen algoritmoa. |

| ROS | Robot Operating System. Robotika-middlewarea. |

| RT-2 | Google DeepMind-en VLA eredu nagusia (2023). |

| Sense-Plan-Act | Robotika autonomoaren oinarrizko paradigma. |

| Sim-to-Real | Simulaziotik mundu errealera transferitzea. |

| Singularitatea | Robotaren konfigurazioa askatasun-gradu galtzen duenean. |

| SLAM | Simultaneous Localization and Mapping. |

| VLA | Vision-Language-Action. Bistalia + lengoaia + akzioa eredu fundazionala. |

| Zinematika alderantzizkoa | Helburuko posiziotik artikulazio-angeluak kalkulatzea. |

| Zinematika zuzena | Artikulazio-angeluetatik efektorearen posizioa kalkulatzea. |
