# motion

Predykcja stanu i filtrowanie trajektorii.

Predykcja ruchu jest oddzielona od obserwacji. Filtr musi podawać zastosowany model dynamiki, procesową i pomiarową macierz kowariancji, krok czasu i warunki inicjalizacji. Przeskok czasu, odwrócona chronologia i osobliwe macierze skutkują jawnym błędem lub statusem degradacji.

Model CV (`constant_velocity.py`) ekstrapoluje pozycję z dwóch pomiarów w tej samej domenie czasu i ramce. Nie estymuje kowariancji; przy problemie numerycznym wraca do ostatniego pomiaru. Filtry probabilistyczne pozostają planowane.

**Status: EXPERIMENTAL / TESTS_NOT_VERIFIED.** [Planowany kontrakt](../../../docs/contracts.md) i [walidacja](../../../docs/testing.md).
