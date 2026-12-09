# 5071 · Ikusmena (RA2 / RA6)

Ariketen iturria [5071_02_Ikusmena.pptx](../../../00_Transversal/azterketak/5071_02_Ikusmena.pptx)
da, [2026-12-09ko Moodle snapshot-ekoa](https://github.com/tears-mysthrala/aabd-bigdata/blob/4b1710088797efad4461769091d2a200ba68b80b/00_Transversal/azterketak/5071_02_Ikusmena.pptx).
Ikusi
[koaderno exekutagarria](ikusmena.ipynb) eta [Python script-a](ikusmena.py).
Diapositibek aipatzen dituzten jatorrizko koadernoak ez datoz aurkezpenarekin.

```bash
uv sync --locked --python 3.13
MPLBACKEND=Agg uv run --locked python ikusmena.py --output /tmp/ikusmena-5071
```

`--image` hautazkoa da eta 1.1 atalean norberaren argazkia irakurtzen du.
`--output` aukerak sei PNG gordetzen ditu. Jupyterrako, aukeratu
karpeta honetako `.venv` kernel gisa. China, flower eta digits laginak
scikit-learn paketean daude.

## 1.1 eta 1.2 · Pixelak eta aurreprozesamendua

- `china.jpg` irudiak 427 × 640 pixel ditu, guztira 273.280. RGBk 819.840 balio ditu eta
  gris-eskalak 273.280. Lehen pixela RGB [174, 201, 231], BGR [231, 201,
  174], grisa 196 eta HSV [106, 63, 231] da. Grisa nahikoa da forma edo
  ertza neurtzeko. HSVk kolorearen ñabardura iragaztea errazten du.
- Resize zuzenak erlazioa aldatzen du. Letterbox-ek irudiaren proportzioa
  mantentzen du, eta 224 × 224 kanbasa grisez betetzen du. ImageNeteko
  normalizazioaren ondoren irudiaren batezbestekoak ez dute zertan zero izan.
  Normalizazioaren parametroak erabilitako ereduarenak izan behar dira.
- HE globalak histogramaren kontrastea osorik zabaltzen du eta CLAHEk tokiko
  eremuetan mugatzen du anplifikazioa. Gatza-piperra proba honetan, MAE
  (pixelaren balioan) 6,34 zen sarrera zaratatsuan, eta 6,73 Gaussian,
  1,98 Median eta 6,21 Bilateral aplikatu ostean. Ildo honetan Median izan
  da egokiena. Ondorioa zarata eta irudi zehatz horiei dagokie.

## 1.3 · Augmentation

Sei aldaketa aplikatu dira, flip, 15°-ko rotazioa, distira/kontrastea, zarata gausstarra,
blur eta erdiko crop-a. Koadernoan 5°, 15°, 45°, 90°, 135° eta 180°-ko
rotazioak konparatzen dira. Angelu txikiek lorea ezagutzeko forma mantentzen
dute. Angelu handietan loreak lore izaten jarraitzen du, baina kanbasaren
ertzetako zatiak moztu daitezke. Etiketa-galera bi industria-kasutan:

- Pieza eskuineko eta ezkerreko bertsioetan saltzen bada, flipak aldaera
  alda dezake. Posizio normal/iraulia ere aldatu daiteke muntaketa-ikuskapenean.
- Pieza batean ertzeko koska da akatsa. Crop-ak koska kanpoan uzten badu,
  irudiak akatsik gabekoa dirudi; etiketa zaharrak entrenamendua kutsatzen du.

## 2.4 · Zeregina aukeratu

Aurkezpenak hiru adibide izendatzen ditu eta zortzi kasuak dituen fitxategia
aipatzen du. Lehen hirurak aurkezpeneko adibideak dira. Beste bostak hemen
sortutako kasu didaktikoak dira.

| Kasua eta behar den irteera | Zeregina | Kostua eta zehaztasuna |
|---|---|---|
| Kalitate-kontrola, pieza on/akastuna | Sailkapena | Pieza bakarra eta hondo kontrolatua. Irudi-mailako etiketa nahikoa, kokalekua behar bada detekzioa. |
| Aparkalekuan plaza libreak | Detekzioa | Ibilgailu bakoitza kutxaz kokatu eta plazekin gainjarri. Okupazioaren errorea neurtu, batez ere iluntzean. |
| NANeko eremu idatziak transkribatu | OCR | Txantiloiak murriztu egiten du irakurketa-eremua. Dokumentu fikziozkoekin probatu eta karaktere-/eremu-errorea neurtu. |
| Pieza baten arrakalaren azalera | Segmentazioa | Maskara garestiagoa da, baina mm²-rako muga zehatza behar da, kalibrazioarekin. |
| Paletak zenbatu biltegian | Detekzioa | Objektu bakoitza zenbatu eta kokatu. Oklusioak eta kutxa gainjarriak probatu. |
| Uzta-irudian belar txarra estaltzen duen azalera | Segmentazio semantikoa | Pixel-tasa behar da. Landare bakoitza zenbatu behar balitz, instantziak bereizi. |
| Produktu-kodea kutxa batetik irakurri | OCR | Irteera testua da. Kamera eta argi egonkorrarekin has daiteke, formatu okerrak eskuz zuzendu. |
| Ontzi bakoitza beira edo plastikoa den bereizi | Sailkapena | Ontzi isolatua da sarrera eta etiketa merkea. Nahaste-kasuak bereizita aztertu. |

**Kalitate-kontrola.** Erabili kamera finkoa, argi difusoa eta piezaren
posizio errepikagarria. Bildu lote, material eta akats mota desberdinak. Loteen
arabera banatu entrenamendua eta testa. Akastun bat pasatzearen kostua dela
eta, neurtu akastunen recall-a eta onak baztertzearen tasa.

**Aparkalekua.** Erabili goitiko RGB kamera eta moztu plazetatik kanpoko
eremuak. Etiketatu plazak eta okupazioa egunez, gauez eta euritan.
Ebaluatu okupazioaren precision/recall-a eta plaza bakoitzeko akatsak.
Aldaketak egon daitezke oklusioengatik, kameraren angeluarengatik edo argiagatik.

Formatuen adibidea: 640 × 480 irudian kutxa (160,120)–(320,240).
COCOk `[160,120,160,120]` erabiltzen du (x, y, zabalera, altuera).
Pascal VOC XMLn `xmin=160, ymin=120, xmax=320, ymax=240` litzateke
koordenatu-konbentzio bera hartuta. YOLOk klasearen IDa eta balio
normalizatuak erabiltzen ditu: `0 0.375 0.375 0.25 0.25`.

## 5.2 · PCA + SVM auditoretza

Accuracy orokorra eta taldeko errorea (akatsak / testeko laginak)
ebaluatzen dira. PCA eta SVM train multzoan doitzen dira. Biometria-daturik
gabe pipelinea probatzeko, digits erabili da bi harrapaketa-baldintzatan.
Test bereko 450 laginetan accuracy 0,989 izan da sarrera arruntean,
5/450 errore. Pixel-intentsitatea %35era jaitsita, 82/450 errore agertu dira.
Hori argiztapenari buruzko ariketa metodologikoa da.

LFW auditoria egiteko, testak benetako argazkien eta jatorriari lotutako
talde-etiketa baimenduen beharra du. [scikit-learn-en LFW kargatzaileak](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_lfw_people.html)
identitate-etiketak ematen ditu. Talde demografikoak ezin dira izen edo
irudietatik ondorioztatu. `--authorized-npz` aukerak dagoeneko prestatutako
fitxategi lokal bat irakurtzen du. `X` irudi-bektoreen matrizea da, `y`
identitate-kodeen bektorea eta `groups` jatorri egiaztatuko talde-etiketen
testu-bektorea. Ez da aurpegirik deskargatzen edo aurretik gordetzen.
Konparatu errore-tasak lagin-kopuruak kontuan hartuta. Ondorio sendoetarako,
ziurgabetasuna eta talde arteko ordezkaritza aztertu behar dira.

[Gender Shades](https://proceedings.mlr.press/v81/buolamwini18a) ikerketak
genero-sailkapen komertziala aztertu zuen, eta taldeetako batzuen arteko
alde handiak neurtu zituen. LFWko identitate-sailkapena beste zeregin bat
da. Auditoretzak arrakala bat aurki dezake, baina ezin da ikerketaren
patroi bera agertuko dela aurrez ondorioztatu.

## Eztabaida · Kamerak ikastetxean

- **Matrikulak.** Sarbidea kudeatzeko OCRa izan daiteke. Plaka pertsona
  identifikagarri bati lotzen bazaio, RGPD aplikatu daiteke. Helburu zehatza,
  oinarri juridikoa, informazioa eta atxikipen laburra zehaztu behar dira.
- **EPI.** Segurtasun-ekipamendua detektatzea pertsonak identifikatu gabe
  diseina daiteke. Pertsonen irudiak prozesatu edo sistemak langileen
  errendimendua kontrolatzen badu, erabileraren eta AI Act-eko III.
  eranskinaren azterketa aldatu egiten da. Ez nuke zigorrik automatizatuko.
- **Asistentzia aurpegia erabiliz.** Identifikazio bakarrerako datu
  biometrikoak RGPDaren 9. artikuluaren menpe daude. Beharra eta
  proportzionaltasuna ez daude frogatuta, eta asistentzia modu
  ez-biometrikoan har daiteke. Egoera honetan ez nuke onartuko. AI Act-eko
  5.1(h) artikuluko debeku zehatza espazio publikoetan eta helburu
  polizialerako urrutiko identifikazioari dagokio. Ikastetxeko kasuan
  RGPD eta AI Act-eko 6. artikulua eta III. eranskina aztertu behar dira.

Iturri arauemaileak: [AI Act, 2024/1689](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32024R1689)
eta [RGPD, 2016/679](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679).
