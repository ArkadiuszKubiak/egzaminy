# Rozdział drugi. Claude API w praktyce

Ten rozdział odpowiada na pytanie: jak poprawnie rozmawiać z API? Omówimy budowę żądania i odpowiedzi, strumieniowanie, przetwarzanie wsadowe, buforowanie promptu, odpowiedzi o ustalonej strukturze i obsługę błędów. Same mechanizmy API to prawie siedem procent egzaminu, a przetwarzanie wsadowe było tematem jednego z oficjalnych pytań przykładowych.

## Część pierwsza. Wykład

### Trzy drogi do modelu

Do Claude prowadzą trzy drogi. Pierwsza to oficjalne biblioteki, czyli SDK, między innymi dla Pythona, TypeScriptu, Javy i Go. Druga to bezpośrednie żądanie HTTP do punktu końcowego messages. Trzeba wtedy samodzielnie wysłać nagłówek z kluczem oraz nagłówek anthropic version z wersją API. Trzecia to platformy chmurowe: Amazon Bedrock, Google Vertex AI i Microsoft Foundry. Mają własne klasy klienta, własne uwierzytelnianie i własne formaty identyfikatorów modeli.

SDK jest domyślnym wyborem. Daje typy, automatyczne ponowienia, obsługę strumienia i czytelne wyjątki. Klucz pobiera ze zmiennej środowiskowej. Klucza nigdy nie wpisuje się w kod.

### Żądanie

Wymagane są trzy elementy. Model, czyli dokładny identyfikator. Max tokens, czyli twardy limit długości odpowiedzi. Oraz messages, czyli lista wiadomości, która zaczyna się od wiadomości użytkownika.

Do tego dochodzą elementy opcjonalne. System to prompt systemowy. Podaje się go w osobnym parametrze, a nie jako pierwszą wiadomość na liście. Tools to definicje narzędzi. Output config zawiera poziom wysiłku i format odpowiedzi. Stop sequences to ciągi znaków, na których generowanie ma się zatrzymać. Metadata pozwala przekazać identyfikator użytkownika końcowego, ale nieprzejrzysty, bez adresu e-mail i innych danych osobowych.

O limicie max tokens zapamiętaj trzy rzeczy. Obejmuje także myślenie. Model o nim nie wie, więc nie skróci odpowiedzi, żeby się zmieścić. A jego przekroczenie ucina tekst w pół zdania. Rozsądne wartości to około szesnastu tysięcy bez strumieniowania i około sześćdziesięciu czterech tysięcy ze strumieniowaniem.

### Odpowiedź

Odpowiedź nie jest pojedynczym tekstem. To lista bloków różnych typów: tekst, myślenie, prośba o użycie narzędzia. Kod przechodzi po blokach i sprawdza typ każdego. Założenie, że pierwszy blok jest zawsze tekstem, to częsty błąd, bo przed tekstem może stać blok myślenia.

Pole usage pokazuje zużycie tokenów: wejście, wyjście, zapis do bufora i odczyt z bufora. To podstawa monitorowania kosztu.

Pole stop reason mówi, dlaczego model skończył. End turn oznacza naturalny koniec. Max tokens oznacza ucięcie. Stop sequence oznacza trafienie na zadany ciąg. Tool use oznacza, że model prosi o wykonanie narzędzia. Pause turn oznacza wstrzymanie długiej pracy z narzędziami po stronie serwera, którą trzeba wznowić. Refusal oznacza odmowę. Dobra integracja ma osobną ścieżkę dla każdego z tych przypadków.

### Strumieniowanie

Streaming, czyli strumieniowanie, wysyła odpowiedź kawałkami, w miarę jak powstaje. Technicznie są to zdarzenia wysyłane przez serwer. Najpierw początek wiadomości, potem dla każdego bloku jego początek, kolejne przyrosty i koniec, następnie podsumowanie z powodem zakończenia i zużyciem, a na końcu zamknięcie wiadomości.

Strumieniowanie ma dwa zastosowania. W interfejsie użytkownik od razu widzi pierwsze słowa, więc aplikacja wydaje się szybka. A przy bardzo długich odpowiedziach połączenie nie wygasa z powodu przekroczenia czasu. Strumieniowanie nie skraca całkowitego czasu generowania i nie obniża ceny.

SDK ma gotowe pomocniki, które składają z kawałków kompletną wiadomość. Nie trzeba tego pisać ręcznie. Trzeba za to pamiętać, że błąd albo odmowa mogą przyjść w środku strumienia.

### Przetwarzanie wsadowe

Message Batches API służy do pracy dużej i niepilnej. Wysyłasz jedną paczkę z wieloma żądaniami, a wyniki odbierasz później. Kosztuje to około połowy zwykłej ceny. Wyniki często przychodzą szybciej, ale trzeba liczyć się z oknem do dwudziestu czterech godzin.

Każde żądanie w paczce ma własny identyfikator, pole custom id. Wyniki przychodzą w dowolnej kolejności, więc łączysz je z danymi po tym identyfikatorze, nigdy po pozycji. Status całej paczki sprawdzasz, aż będzie zakończony. To, że paczka się zakończyła, nie oznacza, że wszystko się udało. Każdy wynik z osobna może być udany, błędny, anulowany albo wygasły.

Zasada wyboru jest prosta. Jeśli ktoś czeka na odpowiedź, wysyłasz zwykłe żądanie, zwykle ze strumieniowaniem. Jeśli nikt nie czeka, a liczy się koszt, wybierasz przetwarzanie wsadowe.

### Buforowanie promptu

Prompt caching, czyli buforowanie promptu, pozwala nie płacić pełnej ceny za ten sam początek żądania. Działa na dopasowaniu prefiksu. Żądanie układa się w stałej kolejności: najpierw narzędzia, potem prompt systemowy, potem wiadomości. Jeśli początek jest identyczny co do bajtu, model odczytuje go z bufora.

Odczyt z bufora kosztuje około jednej dziesiątej ceny wejścia, a na najnowszych modelach nawet mniej. Zapis kosztuje trochę więcej niż zwykłe wejście. Bufor żyje domyślnie pięć minut, a na życzenie godzinę. W jednym żądaniu można ustawić najwyżej cztery punkty buforowania. Prefiks musi też mieć minimalną długość, zależną od modelu. Krótszy po cichu się nie zbuforuje, bez żadnego błędu.

Najważniejsza zasada projektowa: rzeczy stałe na początek, zmienne na koniec. Znacznik czasu w pierwszym zdaniu promptu systemowego unieważnia cały bufor za nim. Tak samo działa zmienna kolejność narzędzi. A bufor jednego modelu nie służy innemu modelowi.

Działanie bufora sprawdzasz w polu usage. Jeśli odczyt z bufora jest zerowy przy powtarzających się żądaniach, coś po cichu zmienia prefiks albo jest on za krótki. Pamiętaj też, że zwykłe pole tokenów wejściowych nie obejmuje tokenów z bufora. Żeby policzyć całe wejście, trzeba dodać zapis i odczyt.

### Odpowiedzi o ustalonej strukturze

Structured outputs to mechanizm, który gwarantuje odpowiedź zgodną ze schematem JSON. Podajesz schemat w konfiguracji wyjścia albo używasz w SDK metody parse razem z klasą danych. To lepsze niż prośba odpowiedz w formacie JSON i lepsze niż wycinanie danych wyrażeniem regularnym.

Gwarancja dotyczy kształtu, a nie prawdy. Kwota może być poprawną liczbą i jednocześnie złą kwotą. Dlatego nadal sprawdzasz reguły biznesowe. A jeśli odpowiedź została ucięta albo model odmówił, struktura może być niekompletna, więc znów najpierw patrzysz na powód zakończenia.

Zapamiętaj jeszcze dwa ograniczenia. Prefill, czyli rozpoczynanie odpowiedzi za model, w obecnych modelach zwraca błąd czterysta. A funkcja Citations, czyli cytowanie źródeł, nie łączy się ze structured outputs w jednym żądaniu.

### Obrazy, dokumenty i pliki

Model przyjmuje obrazy i dokumenty PDF. Obraz można przesłać w treści żądania albo wskazać adresem. Umieszcza się go przed tekstem, którego dotyczy. Przy kilku obrazach każdy podpisujesz, na przykład obraz pierwszy, obraz drugi. Większy obraz oznacza więcej tokenów. W dokumencie PDF model widzi zarówno tekst, jak i wygląd stron.

Jeśli ten sam plik wraca w wielu żądaniach, wgrywasz go raz przez Files API i używasz identyfikatora. Oszczędza to przesyłanie, ale nie tokeny. Koszt powtarzanych tokenów obniża dopiero buforowanie.

### Błędy i ponowienia

Błędy dzielą się na dwie grupy: te, które trzeba naprawić, i te, które można ponowić.

Do naprawy są: czterysta, czyli złe żądanie. Czterysta jeden, czyli zły klucz. Czterysta trzy, czyli brak uprawnień. Czterysta cztery, czyli nie ma takiego modelu albo adresu. Ponowienie takiego samego żądania da ten sam błąd.

Do ponowienia są: czterysta dwadzieścia dziewięć, czyli przekroczony limit szybkości, oraz błędy serwera, w tym pięćset i pięćset dwadzieścia dziewięć, czyli przeciążenie. Ponawiasz z rosnącym odstępem i losowym rozrzutem. Przy czterysta dwadzieścia dziewięć respektujesz nagłówek retry after, który mówi, ile poczekać.

SDK robi to samo za ciebie. Domyślnie ponawia dwa razy, czyli łącznie są trzy próby. Przekroczenie czasu też jest ponawiane, więc całkowity czas może sięgnąć trzykrotności ustawionego limitu, a nawet trochę więcej.

W kodzie łapiesz konkretne typy wyjątków, od najbardziej szczegółowego do ogólnego. Gdy ogólny stoi pierwszy, szczegółowe nigdy się nie uruchomią. Do zgłoszeń błędów zapisujesz identyfikator żądania.

## Część druga. Pułapki

Pierwsza pułapka: przetwarzanie wsadowe do czatu, bo jest o połowę tańsze. Użytkownik nie będzie czekał wielu godzin.

Druga pułapka: tysiące równoległych żądań na żywo do pracy, na którą nikt nie czeka.

Trzecia pułapka: łączenie wyników paczki po kolejności.

Czwarta pułapka: ponawianie błędu czterysta albo natychmiastowe ponawianie bez przerwy.

Piąta pułapka: rotowanie kluczy API, żeby ominąć limit. Limity dotyczą organizacji, więc kolejny klucz nic nie daje.

Szósta pułapka: status dwieście uznany za sukces bez sprawdzenia powodu zakończenia.

Siódma pułapka: data albo identyfikator żądania na początku promptu systemowego.

Ósma pułapka: strumieniowanie jako sposób na tańsze albo szybsze zadanie w tle.

Dziewiąta pułapka: poprawny JSON uznany za poprawne dane.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Pięćdziesiąt tysięcy zgłoszeń przed ósmą rano

Sklep internetowy co noc streszcza pięćdziesiąt tysięcy zgłoszeń. Raport jest potrzebny o ósmej, a zgłoszenia zamykają się o północy. Skrypt wysyła wszystko równolegle, trafia na limity i przekracza budżet.

Najtańsze właściwe rozwiązanie to Message Batches API uruchomione po północy. Praca jest masowa, nikt nie czeka na pojedynczą odpowiedź i liczy się koszt. W prawdziwym projekcie warto jeszcze śledzić status i mieć plan na spóźnione wyniki, bo okno przetwarzania może sięgnąć doby.

### Scenariusz drugi. Streszczenia przy złych zgłoszeniach

Po zakończeniu nocnej paczki wyniki zapisano do bazy po kolei: pierwszy wynik do pierwszego wiersza i tak dalej. Jedna trzecia streszczeń opisywała inne zgłoszenie.

Przyczyna: wyniki mogą wrócić w dowolnej kolejności. Rozwiązanie: identyfikator zgłoszenia jako custom id i łączenie po nim. Ponowne wysłanie paczki niczego nie naprawi.

### Scenariusz trzeci. Raporty urwane w pół zdania

Generator raportów rynkowych zapisuje wszystkie raporty jako gotowe, ale piętnaście procent z nich kończy się w środku zdania. Status to dwieście, limit odpowiedzi to około czterech tysięcy tokenów, a powód zakończenia przy każdym uciętym raporcie to max tokens.

Potrzebne są dwie poprawki. Pierwsza: podnieść limit i przy dużej wartości włączyć strumieniowanie. Druga: traktować ten powód zakończenia jako wynik niekompletny, którego nie wolno zapisać jako gotowy.

### Scenariusz czwarty. Kampania i błąd czterysta dwadzieścia dziewięć

Podczas kampanii ruch aplikacji biletowej wzrósł trzykrotnie i osiem procent wywołań dostaje błąd limitu. Własna nakładka ponawia je natychmiast w ciasnej pętli, więc jest coraz gorzej.

Właściwa odpowiedź: odczekać tyle, ile mówi nagłówek retry after, ponawiać z rosnącym odstępem, a ruch wygładzić, na przykład kolejką dla żądań niepilnych.

### Scenariusz piąty. Bufor, który miesza w statystykach

Panel kosztów sumuje tokeny wejściowe. Po włączeniu buforowania wolumen wejścia spadł na wykresie o dziewięćdziesiąt procent, ale rachunek nie spadł w tym samym stopniu.

Panel nie widzi tokenów z bufora. Trzeba dodać zapis i odczyt, każdy po jego stawce. Dopiero wtedy wykres opisuje rzeczywistość.

## Część czwarta. Powtórka

Żądanie wymaga modelu, limitu odpowiedzi i wiadomości. Prompt systemowy to osobny parametr.

Odpowiedź to lista bloków. Najpierw sprawdzasz powód zakończenia, potem typ bloku.

Strumieniowanie do czatu i długich odpowiedzi. Przetwarzanie wsadowe do pracy niepilnej, za pół ceny, z łączeniem po custom id.

Bufor działa na identycznym prefiksie: narzędzia, system, wiadomości. Stałe na początek, zmienne na koniec.

Structured outputs zamiast prośby o JSON i zamiast prefill. Gwarantują kształt, a nie prawdę.

Błąd czterysta naprawiasz. Czterysta dwadzieścia dziewięć i błędy serwera ponawiasz z odstępem. SDK robi domyślnie dwa ponowienia.
