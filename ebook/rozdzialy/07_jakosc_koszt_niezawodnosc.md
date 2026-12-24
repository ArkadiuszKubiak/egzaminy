# Rozdział siódmy. Jakość, koszt i niezawodność

Aplikacja działa na twoim komputerze. Skąd jednak wiadomo, że jest gotowa na prawdziwych użytkowników? W tym rozdziale zmierzymy jej jakość, obniżymy koszt, skrócimy czekanie i przygotujemy ją na awarie.

## Najpierw kryterium

Mierzenie zaczyna się od ustalenia, co znaczy dobrze. Zdanie, że odpowiedzi mają być pomocne, niczego nie rozstrzyga. Dobre kryterium jest konkretne. Na przykład: co najmniej dziewięćdziesiąt pięć procent poprawnych kategorii na pięciuset prawdziwych zgłoszeniach. Z takim zdaniem od razu wiadomo, czy można wdrażać.

## Zbiór testowy

Kryterium potrzebuje przykładów, na których je sprawdzisz. Zestaw przypadków razem ze sposobem oceny nazywa się ewaluacją, po angielsku eval. Przypadki powinny przypominać prawdziwy ruch. Dodajesz do nich sytuacje nietypowe i próby nadużyć.

Część przypadków odkładasz na bok i nie zaglądasz do nich podczas poprawek. Po angielsku to zbiór held out. Dopiero on pokazuje, czy prompt naprawdę jest lepszy, czy tylko dopasował się do znanych przykładów.

Zbiór nie może być za mały. Przy pięćdziesięciu przypadkach dwa punkty procentowe to jedna odpowiedź, czyli zwykły szum. Lepiej mieć wiele przypadków ocenianych automatycznie niż garść sprawdzonych ręcznie.

### Przypadek. Skok o siedemnaście punktów

Zespół skopiował dziesięć przypadków testowych do promptu jako przykłady. Trafność skoczyła z siedemdziesięciu ośmiu do dziewięćdziesięciu pięciu procent. Zespół chce ogłosić sukces. Czy słusznie?

### Rozwiązanie

Nie. Model zobaczył część odpowiedzi, więc wynik jest zawyżony. Przykłady w prompcie i przypadki testowe trzeba rozdzielić. Potem należy powtórzyć pomiar na przypadkach, których w prompcie nie ma.

## Kto ocenia odpowiedzi

Masz przypadki, więc potrzebujesz oceny. Pierwszy sposób to ocena kodem, na przykład dokładne porównanie albo zgodność ze schematem. Jest szybka, tania i za każdym razem taka sama, więc używaj jej wszędzie, gdzie się da.

Drugi sposób to model w roli sędziego, po angielsku LLM as judge. Pasuje do odpowiedzi otwartych, takich jak streszczenia. Sędzia potrzebuje spisanych zasad oceny, czyli rubryki, i powinien uzasadnić ocenę, zanim ją wystawi. Pomaga mu też wzorcowa odpowiedź do porównania. Ma jednak słabości. Woli dłuższe teksty, pierwszą z dwóch pokazanych odpowiedzi i styl podobny do własnego. Dlatego każdą parę pokazujesz mu w obu kolejnościach.

Trzeci sposób to ocena człowieka. Jest najbardziej wiarygodna, ale wolna i droga. Dlatego służy głównie do sprawdzania sędziego.

### Przypadek. Sędzia, który lubi wszystko

Sędzia ocenia streszczenia w skali od jednego do pięciu. Od trzech miesięcy średnia wynosi cztery i sześć dziesiątych. Audyt klienta pokazał jednak, że wiele najwyżej ocenionych streszczeń pomija najważniejsze fakty. Co zrobić?

### Rozwiązanie

Dać próbkę streszczeń ludziom i porównać ich oceny z ocenami sędziego. Jeśli się różnią, trzeba poprawić rubrykę. Powinna wprost pytać, czy są w streszczeniu najważniejsze fakty. Podniesienie progu nic nie da, bo skala mierzy nie to, co trzeba.

## Jak oceniać agenta

Agent wymaga innego podejścia, bo do tego samego celu może dojść różnymi drogami. Oceniasz więc skutek, a nie kolejność kroków. Jeśli rezerwacja jest poprawna i żadna zasada nie została złamana, inna droga nie jest błędem. Skutek sprawdzasz w samym systemie. Nie wystarczy, że agent napisze: rezerwacja gotowa.

Agentowi raz się uda, a raz nie, dlatego to samo zadanie powtarzasz kilka razy. Masz wtedy do wyboru dwie miary. Miara pass at k mówi, że udała się przynajmniej jedna próba. Miara pass do potęgi k mówi, że udały się wszystkie. Gdy klient oczekuje, że agent zadziała za każdym razem, liczy się ta druga.

## Pomiar przy każdej zmianie

Ewaluacji nie robi się raz. Uruchamiasz ją po każdej zmianie promptu, modelu, narzędzi i poziomu wysiłku. Zmieniaj jedną rzecz naraz, żeby wiedzieć, co zadziałało. Wynik porównujesz z poprzednią wersją, czyli z punktem odniesienia, po angielsku baseline. Patrz też na wyniki poszczególnych kategorii. Średnia potrafi wzrosnąć, choć jedna ważna kategoria się pogorszyła.

## Śledzenie

Ewaluacja mówi, że coś jest źle. Śledzenie, po angielsku tracing, mówi, gdzie. Zapisujesz każdy krok: co weszło, co wyszło, jakich narzędzi użyto, powód zakończenia, tokeny i czas. Dołączasz też identyfikator żądania, bo zapyta o niego pomoc techniczna.

Gdy szukasz przyczyny błędu, ustal najpierw, która część zawiodła. Może wyszukiwarka zwróciła zły dokument, a może model dostał dobry dokument i źle odpowiedział. To dwie różne naprawy. Zmiana promptu nie pomoże, gdy zawodzi wyszukiwarka.

## Obniżanie kosztu

Jakość już mierzysz, więc możesz bezpiecznie obniżać koszt. Zacznij od zmian, które nie pogarszają odpowiedzi. Są to buforowanie promptu, usunięcie zbędnego kontekstu i przetwarzanie wsadowe. Dopiero potem sięgaj po zmiany, które trzeba sprawdzić ewaluacją. Są to niższy poziom wysiłku, tańszy model i kierowanie łatwych pytań do mniejszego modelu.

Żeby wiedzieć, kto ile kosztuje, przy każdym żądaniu zapisuj zużycie razem z identyfikatorem klienta. Twardy limit wydatków ustawiasz dla obszaru roboczego, po angielsku workspace. To wydzielona część konta, na przykład osobna dla testów i osobna dla produkcji.

### Przypadek. Kaskada na papierze

Zespół chce obniżyć koszt i proponuje kaskadę. Każde pytanie trafia najpierw do małego modelu, a gdy ten nie jest pewny odpowiedzi, do dużego. Co warto sprawdzić, zanim ktoś ją zbuduje?

### Rozwiązanie

Prostszą możliwość, czyli sam duży model na niższym poziomie wysiłku. Jeśli osiąga wymaganą jakość i mieści się w budżecie, kaskada jest zbędna. Jeden model korzysta też z jednego bufora promptu, a dwa modele nie mogą go dzielić.

## Skracanie czekania

Po koszcie czas na szybkość. Mierzysz ją dwiema miarami. Czas do pierwszego tokenu mówi, jak długo użytkownik patrzy na pusty ekran. Czas całkowity mówi, kiedy odpowiedź jest gotowa. Strumieniowanie poprawia tylko pierwszą miarę. Zadanie w tle, które czeka na całość, nic na nim nie zyska.

Czas całkowity skracają krótsze odpowiedzi, niższy wysiłek, szybszy model, mniej kroków i narzędzia wywoływane równolegle. Niektóre modele mają też tryb szybki, po angielsku fast mode. Ten sam model pisze wtedy szybciej, ale za wyższą cenę.

Nie patrz na średnią, bo ukrywa najgorsze przypadki. Lepszy jest dziewięćdziesiąty percentyl. To czas, w którym mieści się dziewięć na dziesięć żądań. Jeśli jest wysoki, co dziesiąty użytkownik czeka za długo.

## Odporność na awarie

Nawet szybka i tania aplikacja czasem trafi na awarię. O ponawianiu z rosnącą przerwą wiesz już z drugiego rozdziału. Są jednak sytuacje, w których samo ponawianie szkodzi.

Pierwsza sytuacja to działanie ze skutkiem, takie jak przelew. Musi być idempotentne, czyli takie, że powtórzenie nie wykona go drugi raz.

Druga sytuacja to długa awaria. Pomaga wtedy bezpiecznik, po angielsku circuit breaker. Po serii błędów przestaje na chwilę wysyłać żądania. Aplikacja przechodzi w tryb ograniczony. Może użyć sprawdzonego modelu zapasowego, odłożyć sprawę do kolejki albo przekazać ją człowiekowi.

### Przypadek. Podwójny zwrot pieniędzy

Agent wywołał narzędzie do zwrotów, ale nie doczekał się odpowiedzi. Ponowił więc próbę i klient dostał pieniądze dwa razy. Pierwszy zwrot się udał, tylko odpowiedź nie dotarła. Jak temu zapobiec?

### Rozwiązanie

Każda operacja powinna mieć unikalny numer, czyli klucz idempotencji, który sprawdza system płatności. Drugie wywołanie z tym samym numerem zwraca wtedy informację, że zwrot już wykonano. Prośba w prompcie, żeby uważać na duplikaty, nie jest zabezpieczeniem.

### Przypadek. Awaria pomnożona przez dwadzieścia siedem

Podczas awarii liczba wywołań rośnie lawinowo. Bramka na wejściu próbuje trzy razy. Usługa za nią też próbuje trzy razy, a w niej biblioteka robi to samo. Jedno kliknięcie użytkownika zamienia się w dwadzieścia siedem wywołań. Co zmienić?

### Rozwiązanie

Próby mnożą się między warstwami, więc ponawiać powinna tylko jedna. W pozostałych ponawianie trzeba wyłączyć albo mocno ograniczyć. Na dłuższą awarię przyda się bezpiecznik.

## Na koniec rozdziału

Zanim cokolwiek poprawisz, zmierz, jak jest teraz. Bez punktu odniesienia nie wiesz, czy zmiana pomogła, nawet jeśli wygląda na oczywistą. Twoja aplikacja jest już sprawdzona, tańsza i odporna na awarie. W następnym rozdziale zobaczymy, czy jest odporna także na ludzi, którzy chcą jej zaszkodzić.
