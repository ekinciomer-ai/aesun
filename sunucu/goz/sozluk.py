"""Türkçe hedef sözlüğü: kullanıcının yazdığı kelimeyi modelin anlayacağı İngilizce isteme çevirir.

Her kayıt: türkçe anahtar -> (ingilizce istem, tür, coco_sinifi)
  tür  = "nesne"  -> tek tek bulunur ve sayılır (kutu)
         "alan"   -> bölge olarak boyanır, kapladığı yüzde ve ayrı parça sayısı verilir (maske)
  coco = videoda hızlı motorun (RT-DETR) tanıdığı sınıf adları; yoksa yazıyla arayan motor (OWLv2) kullanılır.
Sözlükte olmayan kelime olduğu gibi (İngilizce sayılarak) kullanılır.
"""
import re
import unicodedata

S = {
    # taşıtlar
    "araç": ("vehicle", "nesne", ["car", "truck", "bus", "motorcycle"]),
    "araba": ("car", "nesne", ["car"]),
    "otomobil": ("car", "nesne", ["car"]),
    "kamyon": ("truck", "nesne", ["truck"]),
    "tır": ("truck", "nesne", ["truck"]),
    "otobüs": ("bus", "nesne", ["bus"]),
    "minibüs": ("minibus", "nesne", ["bus", "car"]),
    "motosiklet": ("motorcycle", "nesne", ["motorcycle"]),
    "motor": ("motorcycle", "nesne", ["motorcycle"]),
    "bisiklet": ("bicycle", "nesne", ["bicycle"]),
    "traktör": ("tractor", "nesne", None),
    "iş makinesi": ("excavator", "nesne", None),
    "kepçe": ("excavator", "nesne", None),
    "forklift": ("forklift", "nesne", None),
    "tren": ("train", "nesne", ["train"]),
    "uçak": ("airplane", "nesne", ["airplane"]),
    "tekne": ("boat", "nesne", ["boat"]),
    "plaka": ("license plate", "nesne", None),
    # insanlar
    "insan": ("person", "nesne", ["person"]),
    "kişi": ("person", "nesne", ["person"]),
    "işçi": ("worker", "nesne", ["person"]),
    "baret": ("hard hat", "nesne", None),
    "yelek": ("safety vest", "nesne", None),
    # hayvanlar
    "tavuk": ("chicken", "nesne", ["bird"]),
    "horoz": ("rooster", "nesne", ["bird"]),
    "civciv": ("chick", "nesne", ["bird"]),
    "kuş": ("bird", "nesne", ["bird"]),
    "ördek": ("duck", "nesne", ["bird"]),
    "kaz": ("goose", "nesne", ["bird"]),
    "hindi": ("turkey bird", "nesne", ["bird"]),
    "yumurta": ("egg", "nesne", None),
    "koyun": ("sheep", "nesne", ["sheep"]),
    "kuzu": ("lamb", "nesne", ["sheep"]),
    "keçi": ("goat", "nesne", ["sheep"]),
    "inek": ("cow", "nesne", ["cow"]),
    "dana": ("calf", "nesne", ["cow"]),
    "sığır": ("cattle", "nesne", ["cow"]),
    "at": ("horse", "nesne", ["horse"]),
    "eşek": ("donkey", "nesne", ["horse"]),
    "köpek": ("dog", "nesne", ["dog"]),
    "kedi": ("cat", "nesne", ["cat"]),
    "arı": ("bee", "nesne", None),
    "kovan": ("beehive", "nesne", None),
    "balık": ("fish", "nesne", None),
    "böcek": ("insect", "nesne", None),
    # meyve, sebze, bitki parçaları
    "domates": ("tomato", "nesne", None),
    "kırmızı domates": ("red ripe tomato", "nesne", None),
    "yeşil domates": ("green unripe tomato", "nesne", None),
    "erik": ("plum", "nesne", None),
    "elma": ("apple", "nesne", ["apple"]),
    "armut": ("pear", "nesne", None),
    "kayısı": ("apricot", "nesne", None),
    "şeftali": ("peach", "nesne", None),
    "kiraz": ("cherry", "nesne", None),
    "vişne": ("sour cherry", "nesne", None),
    "üzüm": ("grape cluster", "nesne", None),
    "salkım": ("grape cluster", "nesne", None),
    "portakal": ("orange", "nesne", ["orange"]),
    "mandalina": ("tangerine", "nesne", ["orange"]),
    "limon": ("lemon", "nesne", None),
    "ceviz": ("walnut", "nesne", None),
    "badem": ("almond", "nesne", None),
    "çilek": ("strawberry", "nesne", None),
    "biber": ("pepper", "nesne", None),
    "salatalık": ("cucumber", "nesne", None),
    "hıyar": ("cucumber", "nesne", None),
    "patlıcan": ("eggplant", "nesne", None),
    "kabak": ("zucchini", "nesne", None),
    "karpuz": ("watermelon", "nesne", None),
    "kavun": ("melon", "nesne", None),
    "patates": ("potato", "nesne", None),
    "soğan": ("onion", "nesne", None),
    "lahana": ("cabbage", "nesne", None),
    "marul": ("lettuce", "nesne", None),
    "mısır": ("corn cob", "nesne", None),
    "ayçiçeği": ("sunflower", "nesne", None),
    "çiçek": ("flower", "nesne", None),
    "yaprak": ("leaf", "nesne", None),
    "meyve": ("fruit", "nesne", None),
    "fide": ("seedling", "nesne", None),
    "fidan": ("sapling", "nesne", None),
    "ağaç": ("tree", "nesne", None),
    "bitki": ("plant", "nesne", ["potted plant"]),
    "saksı": ("potted plant", "nesne", ["potted plant"]),
    "balya": ("hay bale", "nesne", None),
    # saha, yapı, enerji
    "güneş paneli": ("solar panel", "nesne", None),
    "panel": ("solar panel", "nesne", None),
    "inverter": ("inverter", "nesne", None),
    "direk": ("utility pole", "nesne", None),
    "kazık": ("metal pile", "nesne", None),
    "trafo": ("transformer", "nesne", None),
    "ev": ("house", "nesne", None),
    "bina": ("building", "nesne", None),
    "çatı": ("roof", "nesne", None),
    "pencere": ("window", "nesne", None),
    "kapı": ("door", "nesne", None),
    "çit": ("fence", "alan", None),
    "palet": ("pallet", "nesne", None),
    "kutu": ("box", "nesne", None),
    "çuval": ("sack", "nesne", None),
    "varil": ("barrel", "nesne", None),
    "boru": ("pipe", "nesne", None),
    "kablo makarası": ("cable reel", "nesne", None),
    "şişe": ("bottle", "nesne", ["bottle"]),
    "telefon": ("cell phone", "nesne", ["cell phone"]),
    "sandalye": ("chair", "nesne", ["chair"]),
    # bölge (alan) hedefleri
    "bulut": ("cloud", "alan", None),
    "bulutlar": ("cloud", "alan", None),
    "gökyüzü": ("sky", "alan", None),
    "gök": ("sky", "alan", None),
    "duman": ("smoke", "alan", None),
    "sis": ("fog", "alan", None),
    "kar": ("snow", "alan", None),
    "su": ("water", "alan", None),
    "göl": ("lake water", "alan", None),
    "çimen": ("grass", "alan", None),
    "çim": ("grass", "alan", None),
    "yeşil alan": ("green vegetation", "alan", None),
    "bitki örtüsü": ("green vegetation", "alan", None),
    "yaprak alanı": ("leaves", "alan", None),
    "yapraklar": ("leaves", "alan", None),
    "orman": ("forest", "alan", None),
    "toprak": ("bare soil", "alan", None),
    "tarla": ("farm field", "alan", None),
    "yol": ("road", "alan", None),
    "asfalt": ("asphalt road", "alan", None),
    "gölge": ("shadow", "alan", None),
    "pas": ("rust", "alan", None),
    "çatlak": ("crack", "alan", None),
    "kir": ("dirt stain", "alan", None),
    "yangın": ("fire", "alan", None),
    "ateş": ("fire", "alan", None),
}

# Arayüzde hazır düğme olarak gösterilecekler
HAZIR = ["araç", "insan", "tavuk", "koyun", "inek", "domates", "erik", "elma", "yaprak",
         "çiçek", "ağaç", "güneş paneli", "bulut", "gökyüzü", "yeşil alan", "su"]

_ALAN_INGILIZCE = {v[0] for v in S.values() if v[1] == "alan"}


def _sade(s: str) -> str:
    s = (s or "").strip().lower().replace("i̇", "i")
    return re.sub(r"\s+", " ", s)


def ascii_tr(s: str) -> str:
    """Görüntü üstüne yazılacak etiketler için Türkçe harfleri sadeleştirir."""
    t = str(s).translate(str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU"))
    return unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode("ascii")


def coz(metin: str):
    """'domates, kırmızı domates; tavuk' -> [{ad, istem, tur, coco}] (en çok 8 hedef)."""
    sonuc, gorulen = [], set()
    for parca in re.split(r"[,;\n/]+| ve ", metin or ""):
        ad = _sade(parca)
        if not ad or ad in gorulen:
            continue
        gorulen.add(ad)
        if ad in S:
            istem, tur, coco = S[ad]
        else:
            # çoğul eki dene: "domatesler" -> "domates"
            kok = re.sub(r"(ler|lar)$", "", ad)
            if kok in S:
                istem, tur, coco = S[kok]
            else:
                istem, tur, coco = ad, ("alan" if ad in _ALAN_INGILIZCE else "nesne"), None
        sonuc.append({"ad": ad, "istem": istem, "tur": tur, "coco": coco})
        if len(sonuc) >= 8:
            break
    return sonuc
