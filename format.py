import json

with open('lab3/L03_community_detection.ipynb', 'r') as f:
    nb = json.load(f)

texts = {
    "EMB7vPm0Iih8": ["Niektóre sieci (jak small-world) mają ewidentnie dużo małych klik, podczas gdy grafy partition/caveman mają duże, wyraźne kliki. To pokazuje spore różnice w ich strukturze – sieci caveman opierają się typowo na klikach, za to grafy losowe są o wiele rzadsze."],
    "Ptm8rLHNI7RK": ["Algorytm Louvain działa o wiele szybciej niż Girvan-Newman i zwykle znajduje partycje z podobnym lub lepszym wynikiem modularity, bo po prostu bezpośrednio optymalizuje ten parametr. Zmiana ziarna (seed) czasem zmienia wyniki, bo to heurystyka zachłanna, która może ugrzęznąć w lokalnym optimum. Ostatecznie i tak Louvain sprawdza się w praktyce dużo lepiej."],
    "TzowpWGsH5FG": ["Można zauważyć, że jak rośnie współczynnik clusteringu (albo struktura robi się gęstsza względem losowych krawędzi), to modularity z reguły też idzie w górę. Z kolei w czystych grafach losowych Erdos-Renyi, modularity spada wraz ze wzrostem p, bo graf robi się w pełni jednorodny i tak naprawdę nie ma w nim ukrytych struktur (community structure)."],
    "zXcOKt9uIOdP": ["Wykrywanie społeczności (community detection) w firmowej sieci komunikacyjnej fajnie obnaża faktyczną strukturę działów i nieformalne silosy. Użycie wag na krawędziach pozwala oddać częstotliwość komunikacji, co daje dużo dokładniejsze klastry niż przy takich zwykłych (binarnych) krawędziach. Ogólnie taka analiza może pomóc w optymalizacji struktury firmy albo łataniu problemów (bottlenecks) z wymianą informacji."]
}

for cell in nb['cells']:
    if 'id' in cell.get('metadata', {}):
        cid = cell['metadata']['id']
        if cid in texts:
            cell['source'] = texts[cid]

with open('lab3/L03_community_detection.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)
