# Community Detection: szybkie streszczenie teorii

## 1) Co to jest community w grafie

Community (spolecznosc) to grupa wierzcholkow, ktore sa silniej polaczone miedzy soba niz z reszta sieci.

Intuicja:
- wewnatrz community: duzo krawedzi,
- miedzy community: mniej krawedzi.

## 2) Modularity (jakosc podzialu)

Najczesciej uzywana miara jakosci partycji to modularity:

$$
Q = \frac{1}{2m} \sum_{i,j} \left(A_{ij} - \frac{k_i k_j}{2m}\right) \delta(c_i, c_j)
$$

Gdzie:
- $A_{ij}$: macierz sasiedztwa,
- $k_i, k_j$: stopnie wierzcholkow,
- $m$: liczba krawedzi,
- $\delta(c_i, c_j)=1$ gdy $i,j$ sa w tej samej community.

Interpretacja:
- wyzsze $Q$ zwykle oznacza bardziej "naturalny" podzial,
- $Q$ blisko 0 sugeruje brak wyraznej struktury community.

## 3) Girvan-Newman (metoda dzielaca)

Pomysl:
1. Licz betweenness krawedzi.
2. Usun krawedz o najwyzszym betweenness.
3. Powtarzaj i obserwuj, jak graf dzieli sie na skladowe.

Zalety:
- dobra do analizy malej/ sredniej skali,
- daje hierarchie podzialow.

Wady:
- wolna obliczeniowo na wiekszych grafach,
- trzeba wybrac punkt stopu (liczbe community).

## 4) Louvain (metoda optymalizacyjna)

Pomysl:
1. Kazdy wezel startuje w osobnej community.
2. Lokalne przenoszenie wezlow miedzy community zwiekszajace modularity.
3. Agregacja community do "super-wezlow" i powtorzenie.

Zalety:
- bardzo szybka,
- zwykle daje dobre modularity,
- dobrze skaluje sie na duze sieci.

Wady:
- heurystyka (wynik moze zalezec od `seed`),
- moze wpasc w lokalne optimum.

## 5) Kliki a community

Klika to podgraf pelny (kazdy z kazdym).

Uwagi praktyczne:
- wiele malych klik nie zawsze znaczy silne, globalne community,
- duze kliki czesto wskazuja bardzo gesta lokalna strukture,
- community i kliki to powiazane, ale nie to samo pojecie.

## 6) Wagi krawedzi i typ grafu

W sieciach komunikacji waga moze oznaczac np. czestotliwosc kontaktu.

Dlaczego to wazne:
- graf binarny traci informacje o "sile" relacji,
- graf wazony czesto daje bardziej realistyczne community,
- czasem trzeba zdecydowac: graf skierowany vs nieskierowany (zalezy od metody).

## 7) Ograniczenia i dobre praktyki

- Nie oceniac podzialu tylko jednym wskaznikiem.
- Laczyc metryki ilosciowe (modularity, liczba community) z inspekcja wizualna.
- Sprawdzac stabilnosc wynikow (rozne `seed`, rozne algorytmy).
- Uwazac na resolution limit modularity (mozliwe pomijanie malych community).

## 8) Zastosowania biznesowe (krotko)

- identyfikacja silosow komunikacyjnych,
- wykrywanie waskich gardei przeplywu informacji,
- wsparcie reorganizacji zespolow,
- monitorowanie zmian struktury wspolpracy w czasie.