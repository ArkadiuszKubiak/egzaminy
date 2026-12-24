# Rozdział pierwszy. Niezawodna integracja z Claude

Zaczynamy od połączenia między twoim systemem a Claude. W tym rozdziale dowiesz się, skąd model ma brać wiedzę, jak bezpiecznie wprowadzać zmiany i co robić, gdy żądania zaczynają się nie udawać.

## Wyszukiwanie w sieci z zaufanych źródeł

Zaczniemy od wiedzy. Model zna tylko to, na czym go wyuczono, ale potrafi też szukać informacji w internecie. Służy do tego narzędzie o angielskiej nazwie web search. Jest to narzędzie serwerowe, czyli działa po stronie Anthropic. Ty tylko dopisujesz je do żądania. Claude sam decyduje, kiedy szukać, a wyniki wracają w tej samej odpowiedzi. Obok niego istnieje narzędzie web fetch, które pobiera całą treść jednej strony. Pobierze ją jednak tylko wtedy, gdy adres tej strony już wcześniej pojawił się w rozmowie.

Claude szuka samodzielnie, więc musisz ustalić, gdzie mu wolno. Wyobraź sobie firmę, której regulator pozwala korzystać wyłącznie z dwóch serwisów. Kusi, żeby dopisać do promptu zdanie: korzystaj tylko z zaufanych stron. To jednak prośba. Narzędzie dalej zwracałoby wyniki z całego internetu. Mechanizmem jest lista dozwolonych domen, po angielsku allowed domains. Serwer odrzuca wtedy wszystkie inne strony, zanim model je zobaczy. Żadna sztuczka w treści strony ani w pytaniu użytkownika tego nie obejdzie. Wystarczy podać domenę główną, bo jej poddomeny są objęte automatycznie.

Istnieje też lista odwrotna, czyli domeny zablokowane. Pasuje ona do sytuacji, w której wolno szukać wszędzie poza kilkoma serwisami. Nie zastąpi listy dozwolonych, bo wszystkich niegodnych zaufania stron nie da się wypisać. Obu list naraz użyć nie można, bo żądanie zostanie odrzucone.

Druga rzecz do ustalenia to koszt. Każde wyszukiwanie jest płatne, a znalezione teksty dodatkowo powiększają prompt. Dlatego ustawiasz limit wyszukiwań w jednym żądaniu, po angielsku max uses. Jeśli pytanie dotyczy kosztu wyszukiwania albo wyszukiwania w pętli, chodzi właśnie o ten limit.

Zostaje pytanie, jak taką odpowiedź sprawdzić. Odpowiedzi oparte na wyszukiwaniu zawierają cytaty z adresem i tytułem strony. Pokazuj je użytkownikom i zapisuj w logach. Dzięki nim audytor może sprawdzić, skąd pochodzi każde twierdzenie.

## Prompt wdrażasz tak samo jak kod

Wiesz już, skąd model bierze wiedzę. Teraz zajmiemy się instrukcjami, które mu dajesz, czyli promptem. Zmiana jednego zdania w prompcie potrafi zmienić zachowanie całego systemu. Dlatego na tym egzaminie zmiana promptu jest wdrożeniem. Prompt leży w repozytorium, ma numer wersji, przechodzi przegląd i można go wycofać. Tak samo traktujesz definicje narzędzi, ustawienia modelu i konfigurację agentów.

Każda taka zmiana przechodzi przez automatyczne testy jakości, które mogą zablokować wdrożenie. Nazywają się ewaluacjami i poświęcimy im cały rozdział czwarty.

Tak samo jak promptu pilnujesz nazwy modelu. Wpisujesz konkretną wersję, a nie nazwę zastępczą, która zawsze wskazuje najnowszy model. Nazwa zastępcza jest wygodna, ale któregoś dnia pokaże na inny model i system zacznie zachowywać się inaczej, choć nikt niczego nie wdrażał. Aktualizacja modelu ma być świadomą decyzją.

Oprócz wersji rozdzielasz też środowiska. Deweloperskie, testowe i produkcyjne dostają osobne klucze i osobne obszary robocze, po angielsku workspaces. Obszar roboczy to wydzielona część konta z własnym zużyciem i własnymi limitami. Dzięki temu eksperyment programisty nie zje limitu produkcji. Klucze trzymasz w magazynie sekretów, nigdy w kodzie.

### Przypadek. Prompt uwięziony w dużej aplikacji

Ubezpieczyciel trzyma prompty asystenta wycen wewnątrz dużej aplikacji, którą wdraża raz w miesiącu. Ostatnia zmiana promptu sprawiła, że wyceny stały się zbyt ostrożne. Zespół ją wycofał, ale razem z nią cofnął niezwiązaną poprawkę w rozliczeniach, bo obie zmiany były w jednym wdrożeniu. Do tego regulator chce wiedzieć, jakie instrukcje stały za każdą wyceną. Jaka jedna zmiana rozwiąże oba kłopoty?

### Rozwiązanie

Prompty trzeba wydawać osobno od aplikacji, jako artefakty z numerem wersji, które można wycofać jednym krokiem. Przy każdej wycenie system zapisuje numer wersji promptu. Zespół odzyskuje szybkość, a regulator dostaje dowód.

## Stopniowe wdrażanie

Załóżmy, że nowy prompt ma już numer wersji i przeszedł testy. Nawet taka zmiana może zaskoczyć na prawdziwym ruchu. Dlatego wprowadzasz ją etapami.

Pierwszy etap to ruch cieniowy, po angielsku shadow traffic. Nowa wersja dostaje kopie prawdziwych żądań, ale jej odpowiedzi nikt nie widzi. Możesz spokojnie porównać je ze starą wersją. Drugi etap to wdrożenie kanarkowe, po angielsku canary. Nową wersję dostaje kilka procent użytkowników. Dopiero gdy jakość, czas odpowiedzi, koszt i liczba błędów są w porządku, zwiększasz ten odsetek.

Na każdym etapie potrzebujesz drogi odwrotu. Dlatego zmianę najlepiej ukryć za flagą funkcji, czyli przełącznikiem w konfiguracji. Wtedy powrót do poprzedniej wersji trwa sekundy i nie wymaga nowego wdrożenia. Taki powrót nazywa się po angielsku rollback, a po polsku po prostu wycofaniem.

## Które błędy ponawiać

Dotąd mówiliśmy o zmianach, które wprowadzasz świadomie. Teraz przechodzimy do awarii, na które nie masz wpływu. Gdy żądanie się nie uda, odpowiedź zawiera kod błędu. Od tego kodu zależy, co robisz dalej. Podziel błędy na trzy grupy.

Pierwsza grupa to błędy przejściowe. Kod czterysta dwadzieścia dziewięć oznacza przekroczony limit szybkości. Kod pięćset dwadzieścia dziewięć oznacza, że usługa jest przeciążona. Pozostałe kody od pięciuset w górę to awarie po stronie serwera. Te żądania warto ponowić, bo za chwilę mogą się udać.

Druga grupa to błędy w samym żądaniu, czyli kod czterysta. Na przykład prompt jest za długi. Takie żądanie za każdym razem skończy się tak samo, więc ponawianie nic nie da. Trzeba je poprawić.

Trzecia grupa to kłopoty z kluczem albo uprawnieniami, czyli kody czterysta jeden i czterysta trzy. Tu też nie ponawiasz, tylko zawiadamiasz człowieka.

W pierwszej grupie jest jeden wyjątek i egzamin chętnie o niego pyta. Pokaże go następny przypadek.

### Przypadek. Nocne zadanie i limit wydatków

Firma marketingowa generuje w nocy tysiące tekstów. Jest ostatni dzień miesiąca, dziesięć minut po pierwszej. Każde żądanie zaczyna zwracać błąd czterysta dwadzieścia dziewięć. Program cierpliwie ponawia próby do siódmej rano i ani jedna się nie udaje. Tymczasem zużycie jest dużo niższe niż limity szybkości. Co się stało?

### Rozwiązanie

Podpowiedzią są dwa szczegóły. W odpowiedziach nie było nagłówka retry after, który zwykle mówi, ile sekund odczekać. Natomiast w treści błędu był limit wydatków organizacji. Skończył się więc miesięczny budżet, a on nie odnowi się po kilku minutach. Program powinien rozpoznać ten komunikat, od razu przestać ponawiać, powiadomić właściciela konta i wrócić do pracy dopiero po podniesieniu albo odnowieniu limitu. Dłuższe czekanie i większa liczba prób niczego tu nie zmienią.

## Jak ponawiać, żeby nie zaszkodzić

Wiesz już, które błędy ponawiać. Trzeba jeszcze wiedzieć, jak to robić, bo źle zrobione ponawianie potrafi zamienić drobną awarię w dużą. Pomagają cztery zasady.

Pierwsza zasada brzmi: czekaj coraz dłużej. Jeśli serwer podał czas w nagłówku retry after, trzymaj się go. Jeśli nie podał, podwajaj przerwę po każdej próbie i dodawaj do niej losowy ułamek sekundy. Ten losowy dodatek nazywa się po angielsku jitter. Bez niego wszyscy klienci wracają w tej samej sekundzie i znów przeciążają serwer.

Druga zasada brzmi: ponawiaj tylko w jednym miejscu. Oficjalna biblioteka Anthropic sama ponawia błędy przejściowe, domyślnie dwa razy. Gdy dołożysz do tego ponawianie we własnym kodzie i w kolejce, próby zaczną się mnożyć. Trzy warstwy po trzy próby dają dwadzieścia siedem żądań zamiast jednego.

Trzecia zasada brzmi: licz łączny czas. Żądanie, które przekroczyło limit czasu, też jest ponawiane. Użytkownik może więc czekać tyle, ile wynosi limit czasu pomnożony przez liczbę prób.

Czwarta zasada brzmi: zadbaj o to, żeby powtórka była nieszkodliwa. Wyobraź sobie, że płatność przeszła, ale odpowiedź zginęła po drodze. Program ponawia żądanie i klient płaci drugi raz. Zapobiega temu klucz idempotencji, czyli unikalny numer operacji. Gdy system widzi ten sam numer po raz drugi, nie wykonuje operacji ponownie. Tak zabezpieczasz każde narzędzie, które coś zmienia: obciąża kartę, wysyła wiadomość albo tworzy zamówienie.

## Bezpiecznik

Te cztery zasady wystarczą przy krótkiej awarii. Gdy awaria trwa dłużej, nawet rozsądne ponawianie tylko dokłada ruchu. Wtedy przydaje się bezpiecznik, po angielsku circuit breaker. Gdy błędów jest za dużo, na jakiś czas przestaje wysyłać żądania. System przechodzi w tryb awaryjny. Może podać odpowiedź zapisaną wcześniej, użyć prostszego modelu, odłożyć zadanie do kolejki albo uczciwie poprosić o powrót za chwilę. Potem bezpiecznik przepuszcza kilka próbnych żądań i stopniowo wraca do normalnej pracy.

### Przypadek. Jeden klient wyłącza wszystkich

Platforma podpisów elektronicznych streszcza umowy dla trzystu firm. Wszystkie korzystają ze wspólnej puli ponowień i jednego bezpiecznika. Pewnego dnia jedna z firm zaczyna wgrywać skany po dziewięćset stron. Prompt jest za długi, więc żądania kończą się błędem czterysta. Program mimo to je ponawia, aż wyczerpie wspólną pulę. Bezpiecznik się otwiera i na kwadrans odcina wszystkich trzystu klientów. Scenariusz dodaje, że wcześniej ten bezpiecznik dobrze chronił platformę przy przeciążeniach dostawcy. Jakie dwie zmiany zapobiegną takiej awarii?

### Rozwiązanie

Pierwsza zmiana dotyczy ponawiania. Błąd złego żądania ma kończyć się od razu, a ponawiać wolno tylko błędy przejściowe. Druga zmiana dotyczy zasięgu. Każdy klient dostaje własną pulę ponowień i własny bezpiecznik, a wspólny bezpiecznik reaguje tylko na awarie dostawcy. Zdanie o tym, że bezpiecznik się sprawdzał, nie jest ozdobą. Mówi, że usunięcie go będzie złą odpowiedzią.

## Sukces, który nie jest sukcesem

Do tej pory mówiliśmy o żądaniach, które się nie udały. Niektóre żądania tylko wyglądają na udane. Kod dwieście oznacza, że serwer przyjął i obsłużył żądanie. Nie oznacza, że masz użyteczną odpowiedź. Każda odpowiedź zawiera pole z powodem zakończenia, po angielsku stop reason. Sprawdzasz je, zanim zaczniesz czytać treść.

Są trzy powody, które łatwo przeoczyć. Pierwszy powód to odmowa, po angielsku refusal. Model nie chciał odpowiedzieć, ale z punktu widzenia sieci wszystko się udało. Na taki przypadek możesz włączyć mechanizm o nazwie fallbacks, który w ramach tego samego wywołania przekaże żądanie innemu modelowi. Drugi powód to ucięcie, gdy odpowiedź dobiła do limitu tokenów i urwała się w połowie. Trzeci powód to wstrzymana tura, po angielsku pause turn. Oznacza, że długie wyszukiwanie zatrzymało się w trakcie. Trzeba wtedy odesłać całą rozmowę, żeby Claude mógł dokończyć.

Podobnie zachowuje się wyszukiwanie w sieci, od którego zaczęliśmy ten rozdział. Gdy się nie uda, nie zgłasza wyjątku. W miejscu listy wyników pojawia się opis błędu, na przykład o wyczerpanym limicie wyszukiwań. Kod musi więc sprawdzić, czy dostał listę, czy błąd.

## Odpowiedź w ustalonym formacie

Odpowiedź może być też kompletna, a mimo to bezużyteczna. Dzieje się tak, gdy czyta ją nie człowiek, tylko program, który oczekuje danych w formacie JSON. Możesz poprosić o ten format w prompcie i dodać kilka przykładów. To wystarczy prawie zawsze, ale prawie to za mało. Przy tysiącach żądań nawet dwa procent zepsutych odpowiedzi oznacza ciągłe ręczne poprawki i płatne powtórki.

Mechanizmem są tu ustrukturyzowane odpowiedzi, po angielsku structured outputs. Podajesz schemat, czyli opis wymaganych pól, a API pilnuje, żeby odpowiedź do niego pasowała. Schemat gwarantuje jednak kształt, a nie prawdę. Kwota będzie liczbą, ale może być błędną liczbą, więc ważne dane nadal sprawdzasz.

## Limity szybkości i praca, która może poczekać

Wróćmy do błędu czterysta dwadzieścia dziewięć, czyli do limitów szybkości. Ponawianie pomaga, gdy już w nie trafisz. Lepiej tak ułożyć pracę, żeby trafiać w nie rzadko. Limity dotyczą całej organizacji i liczą się osobno dla każdego modelu. Osobno liczą się też żądania, tokeny wejściowe i tokeny wyjściowe na minutę. Gdy różne zadania korzystają z jednej puli, zaczynają sobie przeszkadzać. Możesz wtedy dać im osobne obszary robocze z własnymi limitami.

Najpierw jednak zapytaj, czy wszystko musi dziać się natychmiast. Dla pracy, która może poczekać, istnieje przetwarzanie wsadowe, po angielsku Message Batches. Wysyłasz całą paczkę żądań naraz, a wyniki odbierasz później, najdalej po dwudziestu czterech godzinach. Kosztuje to o połowę mniej i korzysta z osobnych limitów, więc nie zabiera miejsca ruchowi na żywo.

Trzeba tylko pamiętać, że wyniki takiej paczki wracają w dowolnej kolejności. Nadajesz więc każdemu żądaniu własny identyfikator, po angielsku custom id, i po nim dopasowujesz odpowiedź. Jeśli część żądań się nie uda, ponawiasz tylko te, a nie całą paczkę.

### Przypadek. Trzy zadania w jednym obszarze roboczym

Sklep internetowy ma trzy rodzaje ruchu w jednym obszarze roboczym. Pierwszy to asystent, który rozmawia z kupującymi. Drugi to uzupełnianie opisów w katalogu, a jego wyniki są potrzebne w ciągu trzydziestu sześciu godzin. Trzeci to kontrola oszustw przy kasie, która musi odpowiedzieć w trzydzieści sekund. Podczas wyprzedaży asystent zaczyna dostawać błędy limitu szybkości. Okazuje się, że katalog zużywa połowę tokenów, a kontrole oszustw przychodzą krótkimi falami i zabierają prawie całą resztę. Jakie dwie zmiany pomogą?

### Rozwiązanie

Katalog może czekać, więc przechodzi na przetwarzanie wsadowe. Kontrole oszustw czekać długo nie mogą, ale ich fale są krótkie. Dostają własny obszar roboczy z limitem, a nadmiar trafia do kolejki, która opróżnia się w kilka sekund. Asystent odzyskuje swoją przepustowość i nie trzeba było niczego dokupować.

## Odpowiedzi oparte na dokumentach

Umiesz już wysłać żądanie i bezpiecznie odebrać odpowiedź. Teraz zadbamy o to, żeby była prawdziwa. Na początku rozdziału źródłem wiedzy był internet, ale częściej są nim dokumenty firmy. Dajesz je modelowi i prosisz, żeby odpowiadał tylko na ich podstawie, a gdy czegoś w nich nie ma, powiedział to wprost. Nazywa się to ugruntowaniem, po angielsku grounding. Możesz też włączyć cytowania, po angielsku citations. Odpowiedź wskazuje wtedy konkretne miejsca w dokumencie, na których się opiera. Cytowań nie połączysz z ustrukturyzowanymi odpowiedziami, bo takie żądanie kończy się błędem.

Kilka dokumentów zmieści się w prompcie. Gdy jest ich dużo, system najpierw wyszukuje pasujące fragmenty, a potem przekazuje je modelowi. Ten układ nazywa się w skrócie RAG. Jeśli odpowiada źle, winne jest najczęściej wyszukiwanie, a nie model. Zacznij więc od pytania, czy właściwy fragment w ogóle znalazł się wśród zwróconych wyników. Miara, która na nie odpowiada, nazywa się recall at k. Mówi, jak często właściwy fragment trafia do pierwszych wyników. Dopiero gdy fragment tam był, a odpowiedź i tak jest zła, poprawiasz prompt albo model.

A jeśli winne jest wyszukiwanie, możesz je ulepszyć na kilka sposobów. Możesz połączyć szukanie po znaczeniu z szukaniem po słowach kluczowych. Możesz dodać do każdego fragmentu krótki opis, skąd pochodzi. Możesz też drugi raz posortować wyniki dokładniejszą metodą, co po angielsku nazywa się reranking.

Pamiętaj też, że starzeje się indeks, czyli spis przeszukiwanych fragmentów. Po zmianie dokumentów trzeba go przebudować. Jeśli fakty zmieniają się co kilka dni, lepsze bywa wyszukiwanie na żywo ograniczone do zaufanych domen.

## Przejście na nowy model

Na koniec została zmiana, która dotyka wszystkiego naraz, czyli wymiana modelu. Nowy model jest zwykle lepszy w ogólnych testach, ale to nie znaczy, że będzie lepszy w twoim zadaniu. Dlatego migracja ma stałą kolejność.

Zaczynasz od przeczytania listy zmian, bo część starych ustawień mogła przestać działać. Na nowszych modelach nie można na przykład zacząć odpowiedzi za model, co po angielsku nazywało się prefill. Nie można też ustawić temperatury ani zmusić modelu do użycia konkretnego narzędzia. Takie żądania kończą się błędem.

Potem przeliczasz tokeny za pomocą funkcji count tokens, bo nowy model może inaczej dzielić ten sam tekst, a od tego zależą koszty i limity. Następnie na nowo dobierasz poziom wysiłku, czyli ustawienie, które omówimy w rozdziale ósmym. Na końcu uruchamiasz pełne ewaluacje i wdrażasz model etapami, jak każdą inną zmianę. Stary model trzymasz w gotowości, żeby dało się do niego wrócić.

Nie odkładaj tej migracji w nieskończoność. Stare modele są wyłączane w ogłoszonym terminie, a po nim żądania po prostu przestają działać.

## Na koniec rozdziału

Jeśli z tego rozdziału zostanie ci jedno pytanie, niech brzmi tak: czy ten błąd minie sam? Jeśli minie, ponawiasz, ale z umiarem i w jednym miejscu. Jeśli nie minie, zatrzymujesz się i naprawiasz przyczynę. W następnym rozdziale dajemy modelowi narzędzia i pozwalamy mu działać samodzielnie.
