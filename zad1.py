#dane
msg = "My eyes are open Stefko"
k = 3

#szyfrowanie Cezara
def cez(s, k):
    abc = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    res = ''
    s = s.upper()
    for ch in s:
        if ch in abc:
            i = (abc.index(ch) + k) % 26
            res += abc[i]
        else:
            res += ch  # spacje i inne znaki
    return res

#deszyfrowanie Cezara
def d_cez(s, k):
    return cez(s, -k)

#analiza czestotliwosci
def freq(txt):
    from collections import Counter
    txt = txt.upper()
    only_let = [c for c in txt if c.isalpha()]
    cnt = Counter(only_let)
    total = sum(cnt.values())
    return {l: cnt[l] / total * 100 for l in cnt}

#czestotliwosc liter w j. angielskim
freq_en = {
    'A': 8.2, 'B': 1.5, 'C': 2.8, 'D': 4.3, 'E': 13.0, 'F': 2.2, 'G': 2.0, 'H': 6.1,
    'I': 7.0, 'J': 0.15, 'K': 0.77, 'L': 4.0, 'M': 2.4, 'N': 6.7, 'O': 7.5, 'P': 1.9,
    'Q': 0.095, 'R': 6.0, 'S': 6.3, 'T': 9.1, 'U': 2.8, 'V': 0.98, 'W': 2.4, 'X': 0.15,
    'Y': 2.0, 'Z': 0.074
}

#atak na szyfr Cezara
def atak_auto(ct):
    print("\nCzestotliwosc liter w szyfrogramie:")
    f = freq(ct)
    for l, p in sorted(f.items()):
        print(f"{l}: {round(p, 2)}%")
    min_err = float('inf')
    best_k = 0
    best_txt = ""
    for i in range(1, 26):
        pt = d_cez(ct, i)
        f2 = freq(pt)
        err = sum((f2.get(l, 0) - freq_en[l])**2 for l in freq_en)
        if err < min_err:
            min_err = err
            best_k = i
            best_txt = pt
    print(f"Najlepszy klucz: {best_k}")
    print("Odszyfrowany tekst:", best_txt)

#szyfrowanie
ct = cez(msg, k)
print("Szyfrogram:", ct)

#deszyfrowanie
pt = d_cez(ct, k)
print("Odszyfrowana wiadomosc:", pt)

#atak automatyczny
atak_auto(ct)
