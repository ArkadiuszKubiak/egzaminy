# Rozdział trzeci. Obserwowalność

System działa w produkcji i nikt się nie skarży. Czy to znaczy, że działa dobrze? W tym rozdziale nauczysz się to sprawdzać. Zobaczysz, co zapisywać przy każdym żądaniu, jak śledzić agenta krok po kroku i jak ustawić alarmy, które odzywają się w porę.

## Co zapisywać przy każdym żądaniu

Zaczynamy od pojedynczego żądania, bo z niego powstaje cała reszta. Każda odpowiedź Claude niesie informacje o sobie samej. Pole o nazwie usage mówi, ile zużyto tokenów wejściowych i wyjściowych oraz ile odczytano z bufora, czyli z zapamiętanego wcześniej początku promptu. Obok jest powód zakończenia, znany z rozdziału pierwszego. Jest też identyfikator żądania, dzięki któremu ty albo wsparcie Anthropic znajdziecie to jedno konkretne wywołanie.

Do tego dopisujesz własne dane: czas odpowiedzi, rodzaj błędu, nazwę modelu i numer wersji promptu. Ten ostatni łatwo pominąć. Wyobraź sobie, że we wtorek jakość spadła, a dzień wcześniej ktoś zmienił prompt. Bez numeru wersji nie sprawdzisz, które odpowiedzi powstały jeszcze na starym prompcie, a które już na nowym. Wiele pytań egzaminacyjnych sprowadza się właśnie do tego, którego pola brakuje w logu.

## Które liczby mówią prawdę

Pojedynczy wpis w logu niewiele mówi o całym systemie. Dlatego z zapisanych danych budujesz wskaźniki. Trzy z nich łatwo policzyć źle.

Pierwszy wskaźnik to czas odpowiedzi. Średnia ukrywa najgorsze przypadki. Jeśli dziewięćdziesiąt osób czeka sekundę, a dziesięć osób czeka pół minuty, średnia wynosi niecałe cztery sekundy i wygląda znośnie. Dlatego używasz percentyli. Dziewięćdziesiąty piąty percentyl to czas, w którym mieści się dziewięćdziesiąt pięć procent żądań. W tym przykładzie wynosi pół minuty i od razu widać problem. Osobno mierzysz czas do pierwszego tokenu, bo to on decyduje, czy system wydaje się szybki.

Drugi wskaźnik to koszt. Koszt jednego żądania niewiele mówi, bo tańsze żądanie może wymagać powtórek i ręcznych poprawek. Liczysz koszt ukończonego zadania. Dodajesz wszystko, co wydano, łącznie z nieudanymi próbami, i dzielisz przez liczbę zadań zakończonych sukcesem.

Trzeci wskaźnik to odsetek błędów. Odmowy i ucięte odpowiedzi przychodzą z kodem sukcesu, więc zwykły monitoring serwera ich nie zauważy. Liczysz je osobno, na podstawie powodu zakończenia.

### Przypadek. Jeden panel na święta

Aplikacja do zamawiania jedzenia ma asystenta i jeden wykres: liczbę żądań na minutę. W święta ruch rośnie czterokrotnie. Klienci zgłaszają komunikaty o błędach i odpowiedzi urwane w pół zdania. Alarm o przekroczonym budżecie miesięcznym włącza się dopiero po trzech dniach. Operatorzy nie wiedzą, co psuje odpowiedzi ani co podnosi koszt. Jakie dwa wykresy trzeba dodać?

### Rozwiązanie

Pierwszy wykres dzieli żądania według wyniku. Pokazuje osobno każdy rodzaj błędu i osobno odpowiedzi ucięte przez limit tokenów. Drugi pokazuje zużyte tokeny przeliczone na pieniądze i porównane z budżetem dziennym. Sama liczba żądań mówi, jaki jest ruch, ale nie mówi, czy klienci są obsłużeni ani ile to kosztuje.

## Czy odpowiedzi są dobre

Wszystkie te liczby mówią, czy system działa sprawnie. Nie mówią, czy ma rację, bo szybka i tania odpowiedź też może być błędna. Potrzebujesz więc sygnałów jakości, a masz trzy ich źródła. Możesz regularnie oceniać próbkę prawdziwych rozmów. Możesz patrzeć na użytkowników: czy poprawiają odpowiedzi, czy proszą o człowieka. Możesz wreszcie sprawdzać skutek, na przykład czy zgłoszenie klienta zostało rozwiązane.

Po co mierzyć to stale? Dlatego, że jakość potrafi spadać bardzo powoli, chociaż nikt nie zmienił kodu. Nazywa się to dryfem. Czasem zmieniają się użytkownicy i zaczynają pytać o nowe rzeczy albo w innym języku. Czasem zmienia się źródło wiedzy, na przykład regulamin, do którego asystent się odwołuje. Czasem zmienia się zachowanie modelu po aktualizacji. Stały prompt nie gwarantuje więc stałej jakości.

Dryf wykrywasz, porównując bieżący ruch z okresem, który uznajesz za dobry. Taki punkt odniesienia nazywa się po angielsku baseline. Porównujesz osobno dla każdej grupy, na przykład dla kraju, języka albo rodzaju klienta. Średnia ze wszystkich może wyglądać normalnie, gdy jedna grupa ma poważny kłopot.

### Przypadek. Uprzejmy, ale bezużyteczny

Asystent zwrotów w sklepie internetowym we wtorek przeszedł na nowszy model. W kolejnych dwóch tygodniach spadł odsetek zrealizowanych zwrotów. Okazało się, że asystent coraz częściej odsyła klientów do działu wsparcia, choć mógł załatwić zwrot sam. Tymczasem dostępność, czas i liczba błędów są w normie. Testy zgodności z regulaminem też przechodzą. Jaki pomiar wykryłby to już pierwszego dnia?

### Rozwiązanie

Potrzebny jest codzienny pomiar zachowania. Prosty klasyfikator czyta próbkę prawdziwych odpowiedzi i liczy, jak często asystent odsyła klienta albo odmawia działania. Wynik porównuje z poprzednimi tygodniami. Odpowiedzi asystenta były przecież poprawne i grzeczne, tylko niczego nie załatwiały. Dlatego nie wykryły tego ani wskaźniki techniczne, ani testy poprawności.

## Ślad, czyli historia jednego zadania

Wskaźniki i sygnały jakości pokazują, że coś się psuje. Żeby zobaczyć, w którym miejscu, trzeba zajrzeć do środka. Agent wykonuje wiele kroków, a błąd może powstać w każdym z nich. Jeśli zapisujesz tylko końcową odpowiedź, wiesz, że wynik jest zły, ale nie wiesz dlaczego. Potrzebujesz śladu, po angielsku trace. Ślad obejmuje całe zadanie i składa się z odcinków, po angielsku spans. Jeden odcinek to jedno wywołanie modelu albo jedno użycie narzędzia, razem z wejściem, wyjściem, czasem i liczbą tokenów.

Dzięki śladowi zdanie „agent się pomylił” zamienia się w konkret: w siódmym kroku narzędzie zwróciło pusty wynik. Standardem zapisu śladów jest OpenTelemetry, który obsługuje większość narzędzi do monitorowania. Przebieg sesji agenta zarządzanego obejrzysz też bez dodatkowych narzędzi, w konsoli Anthropic.

Ślady mają jedną wadę: zajmują dużo miejsca. Wszystkich zwykle nie da się przechowywać, bo to kosztuje. Zachowujesz więc próbkę. Pytanie tylko, kiedy podejmujesz decyzję, czy dany ślad zostaje. Jeśli na początku żądania, nie wiesz jeszcze, czy się uda. Jeśli na końcu, wiesz już wszystko i możesz zatrzymać to, co ciekawe. Ten drugi sposób nazywa się po angielsku tail based sampling.

### Przypadek. Burza i garść śladów

Firma przewozowa ma agenta, który przydziela kursy. Na ślady jest stały dzienny budżet. System zachowuje losowy jeden procent śladów i decyduje o tym na starcie każdego żądania. Gdy ruch rośnie, zmniejsza ten odsetek jeszcze bardziej. W czasie burz ruch rośnie pięciokrotnie, a narzędzia często nie odpowiadają na czas. Potem dyżurni znajdują tylko garść śladów z awarii. Scenariusz dodaje, że wszystkie nieudane ślady zmieściłyby się w jednej czwartej budżetu. Co zmienić?

### Rozwiązanie

Decyzję trzeba przenieść na koniec żądania. System zatrzymuje wtedy każdy ślad z błędem, a do porównania dorzuca niewielką losową część udanych. Informacja o jednej czwartej budżetu jest kluczowa, bo potwierdza, że to rozwiązanie jest wykonalne.

## Alarmy, które mają sens

Masz już wskaźniki i ślady, ale ktoś musi jeszcze zauważyć, że dzieje się coś złego. Panel z czterdziestoma wykresami, na który nikt nie patrzy, niczego nie pilnuje. Każdy ważny wskaźnik potrzebuje właściciela, progu i ustalonego działania. Gdy próg zostaje przekroczony, ktoś konkretny wie, że ma wycofać wersję albo zacząć dochodzenie. Na wykresach zaznaczaj też momenty wdrożeń, bo to pierwsze miejsce, w którym szuka się przyczyny.

Próg można ustawić źle na dwa sposoby. Zbyt czuły alarm budzi ludzi przy każdym krótkim skoku, więc zaczynają go ignorować. Z kolei alarm patrzący tylko na ostatnie minuty nie zauważy pogorszenia, które trwa tygodniami.

### Przypadek. Alarm, który krzyczy za często i milczy, gdy trzeba

Firmowa wyszukiwarka ma jasny cel: dziewięćdziesiąt dziewięć i pół procenta żądań w ciągu dwudziestu ośmiu dni ma się udać w czasie do sześciu sekund. Pozostałe pół procenta to budżet błędów, czyli liczba potknięć, na którą firma się godzi. Jedyny alarm budzi dyżurnego, gdy w dowolnych pięciu minutach najwolniejsze żądania przekroczą sześć sekund. Włącza się kilka razy w tygodniu bez powodu. Za to w zeszłym miesiącu system psuł się powoli przez dwa tygodnie, zużył siedemdziesiąt procent budżetu błędów i alarm milczał. Jak go poprawić?

### Rozwiązanie

Alarm powinien mierzyć to samo, co cel, czyli tempo, w jakim znika budżet błędów. Po angielsku nazywa się to burn rate. Sprawdzasz je jednocześnie w krótkim i w długim okresie. Gdy budżet znika szybko, alarm budzi dyżurnego. Gdy znika powoli, ale stale, powstaje zwykłe zgłoszenie do załatwienia w ciągu dnia.

## Prywatność w logach

Dotąd mówiliśmy o tym, co zapisywać. Teraz powiemy, czego zapisywać nie wolno. Rozmowy z asystentem zawierają nazwiska, adresy i numery kont. Zanim cokolwiek zapiszesz, zamaskuj takie dane. Ogranicz też dostęp do logów i ustal, kiedy mają zostać usunięte. Zapisywanie wszystkiego na wszelki wypadek to zła odpowiedź, bo tworzy ryzyko i koszt, a i tak nie zastąpi numerów wersji.

Osobny przypadek to firmy, które mają z Anthropic umowę o zerowym przechowywaniu danych, po angielsku zero data retention. Anthropic nie trzyma wtedy treści rozmów. Jeśli firma potrzebuje jej do szukania błędów, musi zapisywać wybrane rozmowy sama, u siebie, bez danych osobowych i na określony czas.

## Kto wydaje pieniądze

Z tych samych danych dowiesz się jeszcze jednego: na co idą pieniądze. Rachunek za cały miesiąc mówi, ile wydano, ale nie mówi, kto wydał. Dlatego pierwszy krok to podział. Każdy zespół, produkt i środowisko dostaje osobny obszar roboczy albo osobny klucz. Raporty zużycia pokazują wtedy koszty każdego z nich.

Drugi krok to limity. Ustawiasz je dla obszaru roboczego, a we własnej aplikacji także dla pojedynczego użytkownika. Prośba do agenta, żeby nie wydawał za dużo, limitem nie jest.

Trzeci krok to alarmy, które reagują tego samego dnia. Zwracaj uwagę na nagły wzrost liczby kroków na zadanie, bo tak wygląda agent, który wpadł w pętlę. Drugi typowy sygnał to nagły spadek odczytów z bufora. Kto czeka na fakturę, dowiaduje się o problemie miesiąc za późno.

## Co widać w Claude Code

Do tej pory mierzyliśmy systemy, które budujesz. Można też mierzyć narzędzie, którym je budujesz. Claude Code potrafi wysyłać własne dane o pracy programistów: liczbę sesji, koszt, zmiany w kodzie oraz to, które działania agenta zaakceptowano, a które odrzucono. Treści promptów domyślnie nie wysyła. Pojedyncza osoba sprawdzi koszt własnej sesji poleceniem cost.

W dużej firmie nie prosisz trzystu osób, żeby włączyły to u siebie, bo część zapomni. Robisz to raz, przez ustawienia zarządzane, po angielsku managed settings. To konfiguracja, którą firma narzuca wszystkim i której użytkownik nie może zmienić. Będzie bardzo ważna w rozdziale o bezpieczeństwie.

## Na koniec rozdziału

Dobry monitoring odpowiada na trzy pytania: co się zmieniło, dla kogo i od której wersji. Jeśli twoje dane na nie odpowiadają, większość zagadek rozwiążesz w kilka minut. Każda znaleziona w ten sposób porażka jest też gotowym materiałem na test, a o testach jest następny rozdział.
