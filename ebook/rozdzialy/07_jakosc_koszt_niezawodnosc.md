# Rozdział siódmy. Jakość, koszt i niezawodność

Ten rozdział odpowiada na pytanie: skąd wiadomo, że aplikacja jest gotowa na prawdziwy ruch? Omówimy ewaluacje, śledzenie, obniżanie kosztu i opóźnienia oraz zachowanie podczas awarii. Same ewaluacje, testy i debugowanie to niecałe trzy procent egzaminu, ale optymalizacja modelu i obsługa błędów należą do dużych domen.

## Część pierwsza. Wykład

### Najpierw kryteria sukcesu

Zanim zaczniesz poprawiać prompt, ustal, co znaczy dobrze. Kryterium ma być konkretne i mierzalne. Na przykład co najmniej dziewięćdziesiąt pięć procent poprawnych kategorii na oznaczonym zbiorze. Albo dziewięćdziesiąty percentyl czasu odpowiedzi poniżej trzech sekund. Zdanie odpowiedzi mają być pomocne nie jest kryterium.

### Zbiór testowy

Ewaluacja, w skrócie eval, to zestaw przypadków z określonym sposobem oceny. Zbiór powinien przypominać prawdziwy ruch, a do tego zawierać przypadki brzegowe i próby nadużyć. Część przypadków odkładasz jako held out, czyli zbiór, którego nie używasz podczas poprawek. Dzięki temu widać, czy prompt naprawdę się poprawił, czy tylko dopasował się do znanych przykładów.

Przypadków testowych nie wstawia się do promptu jako przykładów. To zanieczyszczenie ewaluacji i zawyżony wynik.

Lepiej mieć wiele przypadków z oceną automatyczną niż kilka sprawdzonych ręcznie. Mała różnica na małym zbiorze niczego nie dowodzi. Dwa punkty procentowe na pięćdziesięciu przypadkach to jeden przypadek, czyli szum.

### Jak oceniać

Są trzy metody i mają swoją kolejność.

Pierwsza to ocena kodem: dokładne dopasowanie, sprawdzenie schematu, testy jednostkowe. Jest szybka, tania i powtarzalna. Używasz jej wszędzie, gdzie się da.

Druga to model jako sędzia, czyli LLM as judge. Pasuje do odpowiedzi otwartych, na przykład streszczeń. Sędzia potrzebuje jasnej rubryki i powinien najpierw uzasadnić, a potem ocenić. Trzeba go skalibrować, czyli porównać z ocenami ludzi. Sędziowie miewają uprzedzenia: wolą dłuższe odpowiedzi, pierwszą z dwóch pokazanych albo styl własnego modelu.

Trzecia to ocena człowieka. Jest najbardziej wiarygodna, ale wolna i droga. Służy głównie do kalibracji pozostałych.

W przypadku agentów oceniasz przede wszystkim skutek, a nie kolejność kroków. Jeśli rezerwacja jest poprawna i zasady nie zostały złamane, inna droga do celu nie jest błędem.

Rozróżnij też dwie miary przy wielu próbach tego samego zadania. Pass at k oznacza, że udała się przynajmniej jedna próba z k. Pass do potęgi k oznacza, że udały się wszystkie. Gdy klient oczekuje niezawodności za każdym razem, liczy się ta druga.

### Testy regresji

Ewaluację uruchamiasz przy każdej zmianie promptu, modelu, narzędzi i poziomu wysiłku. Wynik porównujesz z baseline, czyli punktem odniesienia. Testy jednostkowe sprawdzają zwykły kod wokół modelu, na przykład parsery, i mogą używać podstawionych odpowiedzi API. Zachowanie modelu sprawdza ewaluacja. Potrzebne są oba rodzaje.

### Śledzenie

Tracing, czyli śledzenie, zapisuje każdy krok: wejście, wyjście, wywołania narzędzi, powód zakończenia, tokeny, czas i identyfikator żądania. Przy agencie to jedyny sposób, żeby zobaczyć, w którym kroku zaczął się błąd.

Podczas debugowania najpierw ustalasz warstwę. Czy zawiodła integracja, na przykład narzędzie zwróciło pusty wynik? Czy model dostał dobre dane i źle odpowiedział? To dwie różne naprawy. Zmiana promptu nie pomoże, gdy wyszukiwarka zwraca zły dokument.

### Obniżanie kosztu

Kolejność ma znaczenie. Najpierw rzeczy, które nie zmieniają jakości. Buforowanie stałego prefiksu. Usunięcie zbędnego kontekstu. Przetwarzanie wsadowe dla pracy niepilnej.

Potem kompromisy, które trzeba sprawdzić ewaluacją. Niższy wysiłek. Tańszy model dla prostych podzadań. Routing, czyli kierowanie łatwych pytań do mniejszego modelu, a trudnych do większego.

Zanim zbudujesz kaskadę kilku modeli, sprawdź mocny model na niższym wysiłku. Bywa równie tani, a system pozostaje prosty i korzysta z jednego bufora.

Równolegli subagenci skracają czas, ale zwiększają liczbę tokenów. To narzędzie do przyspieszania, a nie do oszczędzania.

Koszt przypisujesz do klienta i funkcji. W logu każdego żądania zapisujesz zużycie razem z identyfikatorem klienta. Twarde limity wydatków ustawiasz na poziomie workspace.

### Opóźnienie

Są dwie różne miary. Czas do pierwszego tokenu mówi, jak długo użytkownik patrzy na pusty ekran. Czas całkowity mówi, kiedy odpowiedź jest gotowa. Strumieniowanie poprawia pierwszą, a drugiej nie zmienia. Zadanie w tle, które czeka na całość, nic na nim nie zyska.

Czas całkowity skracają krótsza odpowiedź, niższy wysiłek, szybszy model, mniej kroków i równoległe narzędzia. Fast mode, czyli tryb szybki, przyspiesza generowanie tym samym modelem za wyższą cenę i jest dostępny tylko na wybranych modelach.

Średnia ukrywa problemy. Patrzysz na wysokie percentyle, bo to tam są najbardziej niezadowoleni użytkownicy.

### Odporność na awarie

Ponowienia już znasz: rosnący odstęp i jitter, czyli losowy rozrzut, żeby wszyscy klienci nie wrócili w tej samej sekundzie. Dochodzą trzy zasady.

Ponawiasz w jednej warstwie. Jeśli brama próbuje trzy razy, usługa trzy razy, a SDK też trzy, jedno żądanie użytkownika może stać się dwudziestoma siedmioma wywołaniami. Podczas awarii to dodatkowo pogarsza sytuację.

Operacje ze skutkiem ubocznym muszą być idempotentne. To znaczy, że powtórzenie tej samej operacji nie wykonuje jej drugi raz. Służy do tego klucz idempotencji, sprawdzany po stronie serwera.

Gdy usługa ciągle zawodzi, circuit breaker, czyli bezpiecznik, na chwilę przestaje ją wywoływać. Aplikacja przechodzi w tryb ograniczony: model zapasowy, zapisana odpowiedź, kolejka albo przekazanie człowiekowi.

Każdą odpowiedź sprawdzasz, zanim jej użyjesz. Powód zakończenia, schemat, reguły biznesowe.

## Część druga. Pułapki

Pierwsza pułapka: wdrożenie na podstawie kilku ręcznie sprawdzonych odpowiedzi.

Druga pułapka: zaufanie do sędziego, którego nikt nie porównał z ludźmi.

Trzecia pułapka: ogłoszenie sukcesu po zmianie w granicach szumu.

Czwarta pułapka: przypadki testowe skopiowane do promptu.

Piąta pułapka: karanie agenta za inną, ale poprawną drogę.

Szósta pułapka: tańszy model jako pierwszy krok, zanim włączono buforowanie.

Siódma pułapka: strumieniowanie dla szybszego zadania w tle.

Ósma pułapka: ponowienia w każdej warstwie.

Dziewiąta pułapka: ponawianie przelewu bez klucza idempotencji.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Sędzia, który lubi wszystko

Sędzia ocenia streszczenia w skali od jednego do pięciu. Od trzech miesięcy średnia wynosi cztery i sześć dziesiątych. Audyt klienta wykazał jednak, że wiele streszczeń z najwyższą oceną pomija kluczowe fakty.

Co zrobić? Zmierzyć zgodność sędziego z ocenami ludzi na reprezentatywnej próbce i poprawić rubrykę, jeśli zgodność jest niska. Rubryka powinna wprost pytać o obecność kluczowych faktów. Podniesienie progu nic nie da, jeśli skala nie mierzy tego, co trzeba.

### Scenariusz drugi. Skok o siedemnaście punktów

Zespół skopiował dziesięć przypadków testowych do promptu jako przykłady. Trafność skoczyła z siedemdziesięciu ośmiu do dziewięćdziesięciu pięciu procent.

Wynik jest nieważny, bo model zobaczył część odpowiedzi. Przykłady i testy trzeba rozdzielić i zmierzyć ponownie na przypadkach, których w prompcie nie ma.

### Scenariusz trzeci. Podwójny zwrot pieniędzy

Narzędzie do zwrotów przekroczyło limit czasu. Agent ponowił wywołanie i klient dostał pieniądze dwa razy. Pierwsza operacja się udała, tylko odpowiedź nie dotarła.

Rozwiązanie: klucz idempotencji dla każdej operacji, sprawdzany w systemie płatności. Drugie wywołanie zwraca wtedy informację, że zwrot już wykonano. Prośba w prompcie, żeby uważać na duplikaty, nie jest zabezpieczeniem.

### Scenariusz czwarty. Kaskada na papierze

Ktoś proponuje kaskadę: najpierw mały model, a przy niskiej pewności duży. Celem jest niższy koszt.

Najpierw trzeba zmierzyć prostszą możliwość, czyli duży model na niższym wysiłku i na tych samych zadaniach. Jeśli spełnia próg jakości i budżet, kaskada jest zbędna.

### Scenariusz piąty. Awaria pomnożona przez dwadzieścia siedem

Podczas awarii liczba wywołań rośnie lawinowo. Brama, usługa i SDK ponawiają niezależnie od siebie.

Próby mnożą się między warstwami. Trzeba zostawić ponowienia w jednej, a w pozostałych je wyłączyć albo mocno ograniczyć. Do tego bezpiecznik i tryb ograniczony.

## Część czwarta. Powtórka

Najpierw mierzalne kryteria, potem zbiór testowy z częścią odłożoną, potem poprawki.

Oceniasz kodem, gdzie się da. Sędzia potrzebuje rubryki i kalibracji. Człowiek jest wzorcem.

Ewaluacja przy każdej zmianie. Mała różnica na małym zbiorze to szum.

Śledzenie pokazuje, czy zawiodła integracja, czy model.

Koszt: najpierw buforowanie, mniejszy kontekst i wsady, potem wysiłek i tańszy model.

Strumieniowanie poprawia czas do pierwszego tokenu, a nie czas całkowity.

Ponowienia w jednej warstwie, z losowym rozrzutem. Skutki uboczne z kluczem idempotencji. Na dłuższą awarię bezpiecznik i tryb ograniczony.
