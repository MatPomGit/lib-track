# Strategia testowania

Testy należy wykonywać na syntetycznych, deterministycznych ścieżkach, a następnie na uprawnionych danych rzeczywistych.

1. Jednoobiektowy ruch liniowy: odchylenie pozycji i prędkości względem ground truth.
2. Dwa przecinające się obiekty: stabilność ID i liczba przełączeń tożsamości.
3. Zanik, zasłonięcie i ponowne pojawienie się: cykl `active/lost/terminated`.
4. Niejednorodny `delta_t`, opóźnione obserwacje i odwrócona chronologia.
5. Projekcja 2D/3D z jawną kalibracją, brak kalibracji i rozbieżne frame_id.
6. IoU, IDF1, MOTA i HOTA obliczane na opisanych fixture, bez fikcyjnych wyników.
7. Dwa niezależne, niesynchronizowane zegary: brak mapowania `clock_domain` musi skutkować `TIMEBASE_MISMATCH` bez kojarzenia; poprawne mapowanie o określonej tolerancji dopuszcza skojarzenie, zaś nieaktualne lub zbyt niepewne mapowanie je blokuje.
8. Brak `measurement_covariance` i `TrackState.covariance`: brak musi pozostać nieznany, nie być zamieniany na zero; filtr wymagający kowariancji odrzuca pomiar, a niekowariancyjny może go obsłużyć zgodnie z kontraktem. Zweryfikować jednostki i macierz niedodatnio półokreśloną.
9. Integracja z `alf-light-tracking` lub innym konsumentem ROS2 dopiero po osobnym preflight i uzgodnieniu kontraktu.

Raport: exact SHA, wersje pakietów i backendu, plik fixture, definicja metryki, wynik `PASS/FAIL/NOT_RUN` i ograniczenia. Trwały runner nie wykonuje niezaufanych PR.

Pierwszy zaimplementowany moduł `TrackObservation` ma testy jednostkowe tworzenia niemutowalnych obserwacji, walidacji identyfikatorów, skończoności czasu i geometrii, granic confidence, niedozwolonych typów i kształtów oraz bardzo dużych liczb całkowitych. Testy te nie sprawdzają kojarzenia klatek ani wyników śledzenia. Wynik testów jest ważny wyłącznie dla SHA wskazanego w danym przebiegu CI.

Kontrole aktualnego kodu źródłowego i szkieletu:

```bash
python scripts/validate_repository.py --phase scaffold
python scripts/validate_documentation.py
python scripts/validate_pages.py
python -m unittest discover -s tests -v
```

## Bazowy tracker 0.2.0

`tests/test_tracker.py` zawiera syntetyczne przypadki: ruch liniowy z nieregularnym czasem, dwa rozdzielone obiekty, zanik i powrót, terminacja, bramka włącznie, remisy i niezależność kolejności, asocjacja jeden-do-jednego, skrzyżowanie z oczekiwanym przełączeniem ID, atomowe odrzucanie niepoprawnego wejścia, skrajne współrzędne i puste klatki. To testy kontraktu i ograniczeń, nie metryki benchmarku. Wynik należy odczytać z CI dla exact SHA; walidacja sprzętu i integracja z odbiorcą pozostają NOT_RUN. Build i clean-install podlegają kontroli w CI dla exact SHA.

## Weryfikacja pakietu

CI buduje sdist i wheel z sdist, instaluje wheel bez indeksu i zależności w nowym venv, wykonuje pip check oraz uruchamia scripts/verify_package.py w trybie izolowanym poza drzewem źródeł. Sprawdza wersję i licencję, zawartość archiwów, brak zależności runtime, import wszystkich symboli kontraktu, syntetyczny smoke test i SHA-256 obu archiwów. Pliki są tymczasowe, bez publikacji. Wynik należy odczytać z joba dla exact SHA.
