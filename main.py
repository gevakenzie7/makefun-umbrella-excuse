"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain
make.fun $2/10, cap 280, umbrella's own voice.

Recall (tipe 3 benda bicara, §47 Bed 45,4% / §45 Bank 50,6%):
satu mekanisme fisik payung tunggal, voice literal excuse payung,
korban+konsekuensi terlihat, sting gambar konkret terakhir.
Judge brief menyebut detail kanonis: left in a taxi, borrowed forever,
fear of wind, broken ribs, puddle envy — pilih SATU (borrowed forever).
Dilarang: list tiga hal, mengganti mekanisme di tengah, penutup ringkasan.

Adu varian satu mekanisme (dipinjam "sebentar" -> hilang selamanya):
1. "I didn't vanish; the 6:40 bus took me, because you set me down to
   check if it was still raining."
   -> mekanisme ditinggal, bukan dipinjam; sting lemah.
2. "One gust flipped me inside out in front of 40 people at the station.
   I have 8 ribs and every one of them is still embarrassed."
   -> wind/ribs kanonis, tapi excuse-nya malu, bukan sebab hilang.
3. "You lent me to your coworker 'just to the car' in March. I live in his
   trunk now. I have seen things. Mostly jumper cables."
   -> borrowed forever + konsekuensi terlihat + gambar sting; kandidat kuat.
4. "I left because every time it rained you opened me indoors first, and I
   refuse to be the reason your luck ran out."
   -> takhayul lucu, konsekuensi tidak terlihat.
5. "The wind turned me inside out twice before 9 a.m.; a third time and
   I'd have stayed that way, so I chose the taxi floor."
   -> dua mekanisme (wind+taxi), DITOLAK satu mekanisme.
6. "I didn't disappear in the rain. You traded me for a dry seat and a
   phone call, and the cafe stand has 11 of us now. We don't talk about
   owners."
   -> saksi kolektif bagus, sebab "traded" kabur.
7. "Eight ribs, one broken since February, and you still expected me to
   face a sideways storm. I folded. Literally. It was my only move."
   -> broken rib + wordplay folded; excuse menyerah, kurang korban.
8. "I saw the puddle you were about to drag me through and remembered the
   taxi I could be left in instead. I chose dignity. The taxi chose a new
   owner."
   -> puddle envy+taxi dua mekanisme, penutup menjelaskan.

Pemenang adu: varian 3 diikat ke hujan brief — dipinjam "just to the car"
saat hujan Maret (sebab+jam musim kausal), hidup di bagasi sejak itu
(konsekuensi permanen terlihat), sting gambar konkret terakhir
"jumper cables". Budget berfungsi: joke selesai, berhenti jauh di bawah cap.
"""

ENTRY = (
    "You lent me to your coworker 'just to the car' during the March rain, "
    "and I've lived in his trunk ever since. I have seen things. "
    "Mostly jumper cables."
)

if __name__ == "__main__":
    import os

    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.endswith("jumper cables."), ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY), ENTRY)
