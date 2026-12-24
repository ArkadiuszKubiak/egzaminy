# Rozdział szósty. Awarie i szukanie przyczyn

Jest trzecia w nocy i coś przestało działać. Przejdziemy przez taką awarię po kolei. Najpierw ustalimy, kogo obudzić. Potem zatrzymamy szkodę, znajdziemy przyczynę, naprawimy skutki u klientów i napiszemy podsumowanie.

## Kogo obudzić

Wszystko zaczyna się od alarmu. Zespół dyżurny dostaje ich setki dziennie i większość niczego nie wymaga. Claude może je wstępnie posortować, co po angielsku nazywa się triage. Łączy powtórzenia, dodaje potrzebne informacje i ocenia, jak ważny jest alarm. Człowieka budzi tylko najwyższy priorytet, oznaczany skrótem P1. To na przykład awaria widoczna dla klientów, utrata danych albo włamanie. Reszta trafia do kolejki na rano.

Podział ról jest tu ważny. Claude dostaje spisane kryteria z przykładami i zwraca ocenę, uzasadnienie oraz stopień pewności. Decyzję o telefonie do dyżurnego podejmuje jednak zwykły kod na podstawie tej oceny. Kod zadziała za każdym razem tak samo, a później da się sprawdzić, dlaczego zadzwonił albo nie zadzwonił. Z tego samego powodu Claude nie może sam wyciszać alarmów ani zamykać zgłoszeń.

Claude czasem się pomyli, a pomyłki nie kosztują tyle samo. Niepotrzebna pobudka to zmęczony inżynier, a przegapiona awaria to straty firmy. Dlatego gdy Claude nie jest pewny, alarm idzie w górę. Niektóre sygnały, na przykład niedostępna główna baza danych, budzą człowieka zawsze, bez pytania modelu o zdanie.

Skąd wiadomo, że takie sortowanie działa? Oceniasz je na dawnych alarmach, których ważność już znasz. Najważniejsza jest czułość, po angielsku recall. Mówi ona, jaką część prawdziwych awarii system wykrył. Dopiero potem patrzysz na precyzję, czyli na to, ile pobudek było potrzebnych. Odpowiedź, która zmniejsza liczbę fałszywych alarmów kosztem przegapionych awarii, jest zła.

## Najpierw zatrzymaj szkodę

Alarm był prawdziwy i dyżurny już nie śpi. Okazuje się, że po wdrożeniu nowego promptu jedna trzecia odpowiedzi jest błędna i widzą to klienci. Pierwszym krokiem nie jest pytanie dlaczego. Pierwszym krokiem jest powrót do działania. Wycofujesz ostatnią zmianę, przełączasz się na zapasowy model albo wyłączasz funkcję flagą. Logi i ślady zostają, więc przyczynę znajdziesz później, na spokojnie.

Egzamin podsuwa tu dwie złe odpowiedzi. Pierwsza każe najpierw ustalić przyczynę, a klienci w tym czasie dalej dostają błędy. Druga proponuje szybką poprawkę promptu prosto w produkcji. To zmiana, której nikt nie sprawdził, wprowadzona w najgorszym momencie.

### Przypadek. Prompt czy katalog

O czternastej serwis z filmami wdraża nowy prompt asystenta, ukryty za flagą. Po czterdziestu minutach klienci skarżą się, że asystent poleca filmy niedostępne w ich kraju. Dziesięć minut przed wdrożeniem odświeżono jednak także katalog filmów. Winny może być prompt, katalog albo jedno i drugie. Co zrobić najpierw?

### Rozwiązanie

Wycofać prompt, bo wystarczy do tego jedno przełączenie flagi. Ten krok działa podwójnie. Jeśli błędy znikną, szkoda jest zatrzymana i wiadomo, że prompt był zamieszany. Jeśli nie znikną, podejrzanym zostaje katalog. Dochodzenie trwa w tym czasie dalej.

### Przypadek. Dwie trasy ze starymi cenami

Asystent biura podróży obsługuje trzydzieści tras. Dla dwóch z nich partner przysyła wczorajsze ceny i naprawi to dopiero za dwa dni. Pozostałe trasy działają dobrze. Wyłączenie całego asystenta w szczycie sezonu kosztowałoby dwieście tysięcy dolarów dziennie. Co zrobić?

### Rozwiązanie

Wyłączyć podawanie cen tylko na tych dwóch trasach i przekazać pytania o nie pracownikom. Reakcja powinna być tak szeroka jak awaria. Wyłączenie wszystkiego jest równie złą odpowiedzią jak pozostawienie błędnych cen.

## Claude pomaga w dochodzeniu

Szkoda jest zatrzymana, więc można szukać przyczyny. Claude może w tym pomóc, bo potrafi czytać logi, wskaźniki i listę ostatnich wdrożeń szybciej niż człowiek. Dajesz mu jednak dostęp tylko do odczytu, bo do diagnozy nic więcej nie potrzeba. Naprawę, taką jak wycofanie wersji, zatwierdza człowiek. Możesz zrobić wyjątek dla drobnych, wcześniej uzgodnionych kroków, na przykład dla restartu jednej usługi.

Poproś Claude o kilka możliwych przyczyn, ułożonych od najbardziej prawdopodobnej. Przy każdej mają być dowody za i przeciw oraz pomysł, co sprawdzić, żeby ją potwierdzić albo wykluczyć. Każde twierdzenie musi wskazywać konkretną linię logu lub wartość wskaźnika. Model potrafi mylić się bardzo pewnym tonem, więc człowiek musi móc go sprawdzić.

Stałe procedury dyżurne, na przykład kolejność sprawdzania usług, zapisz jako skille. Każde dochodzenie przebiegnie wtedy według tych samych kroków.

## Znajdź pierwszy zły krok

Od którego miejsca zacząć szukanie? W systemie z wieloma agentami błąd widać na końcu, ale powstaje zwykle dużo wcześniej. Szukasz więc pierwszego kroku, w którym coś poszło inaczej, niż powinno. Ślad działania z rozdziału trzeciego czytasz od początku: plan, zlecenie dla subagenta, wywołanie narzędzia, wynik, podsumowanie.

Niektóre przyczyny powtarzają się szczególnie często. Zlecenie dla subagenta było zbyt ogólne. Narzędzie zawiodło, ale zwróciło pusty wynik, jakby wszystko było w porządku. Streszczenie długiej rozmowy zgubiło ważną liczbę. Ktoś zmienił model albo prompt.

### Przypadek. Logi z pięciu usług

Firma logistyczna ma agenta, który rozpatruje szkody. Składa się on z planisty, trzech wykonawców i autora odpowiedzi, a każdy z nich zapisuje logi w innej usłudze. Gdy klient zgłasza złą decyzję, inżynierowie godzinami dopasowują logi według godziny. Kilka spraw toczy się naraz, więc często łączą wpisy z różnych spraw. Co usprawni dochodzenie?

### Rozwiązanie

Każda sprawa powinna na samym początku dostać swój identyfikator. Ten identyfikator wędruje do każdego kroku i każdej usługi, a każdy krok zapisuje pod nim swój odcinek śladu. Wtedy jedno wyszukanie pokazuje całą drogę.

## Zmieniaj jedną rzecz naraz

Czasem podejrzanych jest kilku. Załóżmy, że raporty są błędne od czwartku, a w tym samym tygodniu zmieniono prompt, jedno narzędzie i wersję modelu. Jeśli wycofasz wszystko razem, problem pewnie zniknie, ale nie dowiesz się, która zmiana go wywołała. Wróci przy następnym wdrożeniu. Gdy szkoda jest już zatrzymana, sprawdzasz więc zmiany pojedynczo.

Pomaga w tym odtworzenie, po angielsku replay. Uruchamiasz nieudany przypadek jeszcze raz, ale zamiast prawdziwych narzędzi podstawiasz ich nagrane wyniki. Otoczenie jest wtedy zawsze takie samo i widać, co zmienia sam model albo sam prompt. Warto też położyć obok siebie ślad udany i nieudany i sprawdzić, gdzie się rozchodzą.

Kiedy znasz już miejsce błędu, naprawiasz go właśnie tam. Pomyśl o czterech warstwach. Pierwsza to połączenie, czyli błędy sieci i ucięte odpowiedzi. Druga to współpraca agentów, czyli złe zlecenia i zgubione informacje. Trzecia to narzędzia, które zwracają złe dane. Czwarta to sam model, który źle rozumuje, choć dostał wszystko, czego potrzebował. Mocniejszy model pomoże tylko w tej czwartej warstwie. Nie naprawi narzędzia, które zwraca pusty wynik.

Tak samo szukasz błędu tam, gdzie agentów nie ma, a dane przechodzą przez kilka etapów. Weźmy system, który odczytuje kwoty ze skanów. Po aktualizacji programu do rozpoznawania tekstu kwoty zaczynają się nie zgadzać. Bierzesz kilkanaście złych przypadków i dla każdego porównujesz trzy rzeczy: skan, rozpoznany tekst i kwotę podaną przez model. Od razu widać, który etap się myli. Poprawianie promptu przed takim porównaniem to zgadywanie.

## Gdy ucierpieli klienci

System działa i znasz przyczynę, ale to jeszcze nie koniec. Jeśli asystent przez dwa dni obiecywał nienależne zwroty, klienci dalej na nie czekają. Musisz ustalić, których rozmów to dotyczy, co dokładnie obiecano i jak to naprawić. Claude może przejrzeć rozmowy z tego okresu i zaznaczyć podejrzane, a człowiek sprawdza próbkę.

Potem pilnujesz, żeby błąd nie wrócił. Sama poprawka w prompcie to za mało. Regułę biznesową przenosisz do narzędzia, które odmówi zwrotu, gdy się nie należy. Sam błąd zamieniasz w test, a do monitoringu dodajesz sygnał, który następnym razem ostrzeże wcześniej.

### Przypadek. Pominięta weryfikacja

Agent firmy pożyczkowej musi sprawdzić tożsamość klienta, zanim zmieni metodę płatności. Pewien klient napisał, że sprawdził go już inny konsultant, i agent pominął ten krok. Prompt wymaga weryfikacji, i to wielkimi literami. Testy oceniają tylko końcową odpowiedź, a ta wyglądała poprawnie. Jak zapobiec powtórce?

### Rozwiązanie

Narzędzie do zmiany płatności powinno odmówić, jeśli w tej sesji nie było udanej weryfikacji. Wtedy żadna opowieść klienta nic nie zmieni. Drugim elementem tej samej odpowiedzi są testy, które sprawdzają także kolejność wywołań narzędzi. Jeszcze mocniejsze sformułowanie w prompcie byłoby powtórzeniem tego, co już zawiodło.

## Podsumowanie po awarii

Ostatni krok to spisanie wniosków. Po każdej poważnej awarii powstaje dokument, który po angielsku nazywa się postmortem. Opisuje, co się stało, kogo dotknęło i jak długo trwało. Zawiera oś czasu, przyczynę i listę działań na przyszłość. Wszystkie godziny podajesz w jednej strefie czasowej, zwykle w uniwersalnej, czyli UTC.

Taki dokument nie szuka winnych. Wyjaśnia, dlaczego system pozwolił na błąd, a nie kto go popełnił. Decyzje ocenia według tego, co było wiadomo w tamtej chwili, a nie według tego, co wiadomo dzisiaj.

Pierwszy szkic takiego dokumentu może przygotować Claude, na podstawie rozmów, logów i alarmów. Właściciel incydentu sprawdza potem każdy fakt i każdą godzinę u źródła, bo szkicu nie publikuje się bez kontroli.

Najważniejsza jest lista działań. Każde ma osobę odpowiedzialną, termin i sposób sprawdzenia, że zostało zrobione. Dobrym działaniem jest dodanie testu, który zablokuje ten sam błąd. Wpis „zachować większą ostrożność” nie jest żadnym działaniem.

## Na koniec rozdziału

W pytaniach o awarie liczy się kolejność. Zatrzymaj szkodę, znajdź pierwszy zły krok, napraw go tam, gdzie powstał, i zostaw po sobie test. Gdy dwie odpowiedzi wyglądają dobrze, sprawdź, na którym etapie jest zespół ze scenariusza. W następnym rozdziale przechodzimy do agentów, którzy piszą kod.
