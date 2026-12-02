"""Tek Anahtar — Bölüm 1: Selden gelen kız. Kullanım: python3 b1.py <genislik> <cikti.mp4>"""
import sys; sys.path.insert(0, "/home/claude/tek_anahtar")
from kurgu import calistir

SP = {
    "kod": "TA_B1_01", "bas": 2.2, "son_ek": 4.6,
    "bolum_adi": "BÖLÜM 1 · SELDEN GELEN KIZ",
    "bant_yazisi": "  SON DAKİKA  •  Sisli Dere: selde evini kaybeden aile çay kasabasına yerleşti  •  Pazarda başlayan tanışma birkaç ayda düğüne döndü  •  Genç çift kasabanın girişindeki küçük daireye taşındı  •",
    "birazdan": "Bir poşet cips, bir şişe kola ve kapıdaki yabancı…",
    "sira": [("A01", 0), ("A02", .8), ("T01", .9), ("D01", .5), ("T02", .5), ("A03", .9), ("S01", .6), ("E01", .4),
             ("A04", .9), ("D02", .6), ("G01", .9), ("A05", .6)],
    "cekimler": [
        {"img": "32_mekan_sel_gecesi", "t0": 0, "kamera": ((.55, .4, 1.0), (.4, .62, 1.28)), "yagmur": 75},
        {"img": "30_mekan_cay_pazari", "t0": "A02+-0.6", "kamera": ((.5, .45, 1.0), (.55, .55, 1.18))},
        {"img": "30_mekan_cay_pazari", "t0": "T01+-0.7", "kamera": ((.22, .62, 1.55), (.3, .62, 1.7))},
        {"img": "31_mekan_dugun_horon", "t0": "A03+-0.6", "kamera": ((.5, .45, 1.0), (.55, .55, 1.22))},
        {"img": "33_mekan_genclerin_dairesi", "t0": "A04+-0.6", "kamera": ((.45, .5, 1.0), (.66, .5, 1.35))},
        {"img": "20_nesne_ipli_anahtar_boncuk", "t0": "G01+-0.8", "kamera": ((.5, .5, 1.0), (.48, .6, 1.15)),
         "zoom": {"an": "A05+0.25", "hedef": (.48, .63, 2.0)}},
    ],
    "portreler": [{"ad": "tuncay", "t0": "T01", "t1": "T01$"}, {"ad": "derya", "t0": "D01", "t1": "D01$"},
                  {"ad": "tuncay", "t0": "T02", "t1": "T02$"}, {"ad": "saniye", "t0": "S01", "t1": "S01$"},
                  {"ad": "erdal", "t0": "E01", "t1": "E01$"}, {"ad": "derya", "t0": "D02", "t1": "D02$"},
                  {"ad": "gulsum48", "t0": "G01", "t1": "G01$"}],
    "bantlar": [{"ad": "TUNCAY · 27", "alt": "Çay fabrikasında kantar memuru", "t0": "T01", "t1": "T01$+0.3"},
                {"ad": "DERYA · 22", "alt": "Pazarda çay satıyor", "t0": "D01", "t1": "D01$+0.3"},
                {"ad": "SANİYE · 56", "alt": "Kayınvalide", "t0": "S01", "t1": "S01$+0.3"},
                {"ad": "ERDAL · 24", "alt": "Kayınbirader", "t0": "E01", "t1": "E01$+0.3"},
                {"ad": "GÜLSÜM · 48", "alt": "Derya'nın annesi", "t0": "G01", "t1": "G01$+0.3"}],
    "kanitlar": [{"baslik": "KANIT #2", "alt": "İpli anahtar ve mavi boncuk", "t0": "A05+0.6", "t1": "A05$+1"}],
    "fon": [("yagmur", 0, "A02+0.2", -6), ("ruzgar", 0, "A02+0.2", -6), ("dere", 0, "A02+0.2", -3),
            ("kalabalik", "A02+-1", "A03+0.2", -7), ("ruzgar", "A02+-1", "A03+0.2", -18),
            ("kalabalik", "A03+-1", "A04+0.2", -6), ("alkis", "A03+-1", "A04+0.2", -10),
            ("yagmur", "A04+-1", "G01+0.2", -14), ("ugultu", "A04+-1", "G01+0.2", -16),
            ("yagmur", "G01+-1", "SON", -15), ("drone", 0, "SON", -12)],
    "efekt": [("gok", 0.6, -6), ("jenerik", 0.05, -6)],
}
if __name__ == "__main__":
    calistir(SP, int(sys.argv[1]), sys.argv[2])
