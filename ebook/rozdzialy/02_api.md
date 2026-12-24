# Rozdział drugi. Claude API w praktyce

Wiesz już, jak zachowuje się model. Teraz nauczymy się rozmawiać z nim z poziomu programu. Zbudujemy żądanie i odczytamy odpowiedź. Potem poznamy dwa sposoby na niższy rachunek, a na końcu zajmiemy się błędami.

## Trzy drogi do modelu

Zacznijmy od tego, którędy się łączysz. Pierwsza droga to oficjalna biblioteka, po angielsku SDK. Istnieje między innymi dla Pythona, TypeScriptu, Javy i Go. To domyślny wybór, bo biblioteka sama ponawia nieudane żądania i zgłasza czytelne błędy. Klienta tej biblioteki tworzysz raz i używasz go we wszystkich żądaniach.

Druga droga to żądanie HTTP, które budujesz samodzielnie. Musisz wtedy dodać dwa nagłówki. Pierwszy nagłówek zawiera klucz, a drugi, o nazwie anthropic version, zawiera wersję API.

Trzecia droga to platforma chmurowa: Amazon Bedrock, Google Vertex AI albo Microsoft Foundry. Każda ma własny sposób logowania i własny zapis nazw modeli. Kiedy warto ją wybrać, powiemy w rozdziale dziewiątym.

## Budowa żądania

Niezależnie od drogi żądanie wygląda podobnie. Wymaga trzech rzeczy. Pierwsza rzecz to dokładna nazwa modelu. Druga rzecz to limit długości odpowiedzi, po angielsku max tokens. Trzecia rzecz to lista wiadomości. Zaczyna się od wiadomości użytkownika, a dalej wiadomości użytkownika i modelu się przeplatają.

Do tego możesz dodać prompt systemowy, czyli stałe instrukcje dla modelu. Podajesz go w osobnym polu o nazwie system, a nie jako pierwszą wiadomość na liście. Możesz też dołączyć definicje narzędzi, poziom wysiłku i format odpowiedzi. Możesz nawet podać znaki, po których model ma przerwać pisanie, po angielsku stop sequences. W polu metadata przekazujesz identyfikator użytkownika. Ma to być przypadkowy ciąg znaków, nigdy adres e-mail ani inne dane osobowe.

Najwięcej kłopotów sprawia limit długości, więc zapamiętaj o nim trzy fakty. Pierwszy fakt: limit obejmuje także myślenie. Drugi fakt: po przekroczeniu limitu odpowiedź urywa się w pół zdania. Trzeci fakt: model nie wie o limicie, więc nie skróci odpowiedzi, żeby się zmieścić. Dlatego oczekiwaną długość podajesz w prompcie, a limit zostawiasz jako zabezpieczenie. Nie myl go też z oknem kontekstu, które obejmuje całe żądanie razem z odpowiedzią.

## Obrazy, dokumenty i pliki

W wiadomości możesz przesłać nie tylko tekst. Model czyta też obrazy i dokumenty PDF. W dokumencie widzi zarówno tekst, jak i wygląd stron, więc rozumie wykresy i tabele. Obraz umieszczasz przed pytaniem, którego dotyczy. Gdy obrazów jest kilka, każdy podpisujesz, na przykład słowami obraz pierwszy i obraz drugi. Duże zdjęcia zmniejszasz i przycinasz, bo większy obraz to więcej tokenów.

Jeśli ten sam plik wraca w wielu żądaniach, wgraj go raz przez Files API i podawaj tylko jego identyfikator. Oszczędzasz w ten sposób przesyłanie, ale nie tokeny. Za treść pliku nadal płacisz w każdym żądaniu.

## Co jest w odpowiedzi

Żądanie jest wysłane, więc czas odczytać odpowiedź. Nie jest to pojedynczy tekst, tylko lista bloków różnych typów. Blok może zawierać tekst, myślenie albo prośbę o użycie narzędzia. Kod przechodzi po liście i sprawdza typ każdego bloku. Częsty błąd to założenie, że pierwszy blok jest zawsze tekstem. Przed nim może stać blok myślenia.

Zanim jednak zajrzysz do bloków, sprawdź powód zakończenia, czyli stop reason. Kod dwieście mówi tylko, że serwer obsłużył żądanie. Dopiero powód zakończenia mówi, czy odpowiedź jest kompletna.

Najczęściej spotkasz pięć powodów. Powód end turn to normalny koniec. Powód max tokens oznacza, że odpowiedź została ucięta. Powód tool use oznacza, że model prosi o uruchomienie narzędzia. Powód pause turn oznacza, że długa praca została wstrzymana i trzeba ją wznowić. Powód refusal oznacza odmowę ze względów bezpieczeństwa. Szósty powód, stop sequence, zobaczysz tylko wtedy, gdy ustawisz własne znaki końca.

Dobry kod ma osobną ścieżkę dla każdego powodu. Przy odmowie pokazuje uprzejmy komunikat albo kieruje pytanie do modelu zapasowego.

### Przypadek. Raporty urwane w pół zdania

Generator raportów rynkowych zapisuje wszystkie raporty jako gotowe. Tymczasem piętnaście procent z nich kończy się w środku zdania. Żądania mają kod dwieście, czyli sukces. Powód zakończenia przy każdym uciętym raporcie to max tokens. Jakie dwie poprawki są potrzebne?

### Rozwiązanie

Pierwsza poprawka to wyższy limit długości. Druga poprawka to sprawdzanie powodu zakończenia. Raport ucięty przez limit jest niekompletny i nie wolno zapisać go jako gotowy.

## Strumieniowanie

Im dłuższa odpowiedź, tym dłużej się na nią czeka. Użytkownik nie musi jednak czekać na całość. Strumieniowanie, po angielsku streaming, wysyła odpowiedź po kawałku, w miarę jak powstaje. Pierwsze słowa widać już po sekundzie lub dwóch, więc aplikacja wydaje się szybka.

Strumieniowanie przydaje się też wtedy, gdy nikt nie patrzy na ekran, a odpowiedź jest bardzo długa. Dane płyną cały czas, więc połączenie nie zostaje zerwane z powodu zbyt długiego czekania. Nie skraca to jednak całkowitego czasu pracy i nie obniża ceny.

Kawałków nie musisz składać samodzielnie, bo biblioteka ma funkcję, która zwraca kompletną wiadomość. Powód zakończenia i zużycie poznasz dopiero pod koniec strumienia. Pamiętaj też, że błąd albo odmowa mogą przyjść w środku strumienia. Użytkownik widzi już wtedy początek odpowiedzi, więc zastępujesz go czytelnym komunikatem.

## Przetwarzanie wsadowe

Strumieniowanie pomaga, gdy ktoś czeka. Gdy nikt nie czeka, lepsze jest przetwarzanie wsadowe. Służy do niego Message Batches API. Wysyłasz jedną paczkę z wieloma żądaniami, a wyniki odbierasz później. Płacisz mniej więcej połowę zwykłej ceny. Wyniki często są gotowe szybko, ale trzeba liczyć się z czekaniem do dwudziestu czterech godzin. Dlatego paczka nie nadaje się do czatu, choć kusi ceną.

Każdemu żądaniu w paczce nadajesz własny identyfikator, po angielsku custom id. O stan paczki pytasz co jakiś czas, aż będzie zakończona. Zakończona nie znaczy, że wszystko się udało. Każdy wynik sprawdzasz osobno, bo może być udany, błędny, anulowany albo przeterminowany.

### Przypadek. Pięćdziesiąt tysięcy zgłoszeń przed ósmą rano

Sklep internetowy co noc streszcza pięćdziesiąt tysięcy zgłoszeń. Zgłoszenia zamykają się o północy, a raport jest potrzebny o ósmej. Skrypt wysyła wszystko równolegle, trafia na limity szybkości i przekracza budżet. Najważniejszy jest koszt. Co zmienić?

### Rozwiązanie

Zgłoszenia trzeba wysłać po północy jako paczkę. Praca jest masowa, nikt nie czeka na pojedynczą odpowiedź, a cena spada o połowę. W prawdziwym projekcie warto mieć też plan na spóźnione wyniki, bo paczka może zająć całą dobę.

### Przypadek. Streszczenia przy złych zgłoszeniach

Inny zespół też wysyła zgłoszenia w paczce. Wyniki zapisał do bazy po kolei: pierwszy wynik do pierwszego wiersza, drugi do drugiego. Teraz jedna trzecia streszczeń opisuje niewłaściwe zgłoszenie. Co się stało?

### Rozwiązanie

Wyniki mogą wrócić w dowolnej kolejności. Identyfikatorem żądania powinien być numer zgłoszenia, a wynik trzeba zapisać w wierszu o tym numerze. Ponowne wysłanie paczki niczego nie naprawi.

## Buforowanie promptu

Paczki obniżają koszt pracy, która może poczekać. Drugi sposób na niższy rachunek działa także na żywo. Wiele żądań zaczyna się tak samo, od tych samych narzędzi, instrukcji i historii rozmowy. Buforowanie promptu, po angielsku prompt caching, zapamiętuje ten powtarzający się początek. Przy następnym żądaniu płacisz za niego około jednej dziesiątej ceny, a na najnowszych modelach jeszcze mniej. Pierwszy zapis do bufora kosztuje za to trochę więcej niż zwykłe wejście.

Bufor działa tylko wtedy, gdy początek żądania jest identyczny co do znaku. Żądanie ma stałą kolejność: najpierw narzędzia, potem prompt systemowy, a na końcu wiadomości. Zmiana w jednym miejscu unieważnia wszystko, co stoi za nią. Dlatego rzeczy stałe umieszczasz na początku, a zmienne na końcu. Typowy błąd to bieżąca godzina w pierwszym zdaniu promptu systemowego. Każde żądanie zaczyna się wtedy inaczej i bufor nigdy się nie przydaje.

Bufor ma też cztery ograniczenia. Pierwsze ograniczenie to czas życia: domyślnie pięć minut, a na życzenie godzina. Drugie ograniczenie to liczba punktów buforowania, najwyżej cztery w jednym żądaniu. Trzecie ograniczenie to minimalna długość. Zbyt krótki początek nie trafi do bufora i nikt cię o tym nie zawiadomi. Czwarte ograniczenie jest takie, że każdy model ma własny bufor.

Czy bufor działa, pokazuje pole usage, czyli zużycie, które wraca w każdej odpowiedzi. Osobno podaje ono tokeny wejściowe, wyjściowe, zapisane do bufora i odczytane z bufora. Jeśli przy powtarzających się żądaniach odczyt wynosi zero, coś zmienia początek żądania albo jest on za krótki.

### Przypadek. Bufor, który miesza w statystykach

Firma włączyła buforowanie. Na wykresie w panelu kosztów liczba tokenów wejściowych spadła o dziewięćdziesiąt procent. Rachunek też spadł, ale dużo mniej. Czego nie widzi panel?

### Rozwiązanie

Panel sumuje tylko zwykłe tokeny wejściowe, a to pole nie obejmuje tokenów z bufora. Trzeba dodać tokeny zapisane i odczytane, każde po swojej cenie. Dopiero wtedy wykres pokaże prawdziwy koszt.

## Odpowiedzi o ustalonej strukturze

Umiesz już wysyłać żądania tanio. Teraz zadbajmy o to, żeby odpowiedź pasowała do twojego programu. Program często oczekuje danych w ściśle określonym formacie JSON. Prośba w prompcie zwykle działa, ale czasem zawiedzie. Pewność daje mechanizm o angielskiej nazwie structured outputs. Podajesz schemat, czyli opis wymaganych pól, a model odpowiada zgodnie z nim.

Schemat gwarantuje kształt, ale nie prawdę. Kwota może być poprawnie zapisaną liczbą i jednocześnie złą kwotą. Dlatego reguły biznesowe nadal sprawdza twój kod. Ucięta odpowiedź albo odmowa też może nie pasować do schematu, więc powód zakończenia sprawdzasz jak zawsze.

Na egzaminie uważaj na dwie rzeczy. Dawniej wymuszało się format, zaczynając odpowiedź za model, co po angielsku nazywa się prefill. Nowe modele odrzucają takie żądanie. Schematu nie da się też połączyć w jednym żądaniu z cytowaniem źródeł.

## Błędy i ponawianie

Do tej pory zakładaliśmy, że żądanie dochodzi do skutku. Czasem jednak zamiast odpowiedzi dostajesz kod błędu. Od tego kodu zależy, czy warto próbować jeszcze raz.

Pierwsza grupa to błędy, które trzeba naprawić. Kod czterysta oznacza źle zbudowane żądanie. Kod czterysta jeden to zły klucz, a czterysta trzy to brak uprawnień. Kod czterysta cztery oznacza, że nie ma takiego modelu albo adresu. To samo żądanie wysłane drugi raz skończy się tak samo.

Druga grupa to błędy przejściowe, które można ponowić. Kod czterysta dwadzieścia dziewięć oznacza przekroczony limit szybkości, czyli za dużo żądań albo tokenów na minutę. Kody od pięciuset w górę to kłopoty po stronie serwera, na przykład pięćset dwadzieścia dziewięć, czyli przeciążenie.

Przed każdą następną próbą czekasz trochę dłużej. Do czasu czekania dodajesz losowy rozrzut, po angielsku jitter, żeby wszystkie programy nie wróciły w tej samej sekundzie. Przy limicie szybkości serwer sam podaje, ile poczekać. Ta informacja jest w nagłówku retry after.

Biblioteka robi to wszystko za ciebie. Domyślnie ponawia dwa razy, czyli razem są trzy próby. Tak samo traktuje przekroczenie czasu oczekiwania. Jeśli ustawisz ten czas na dziesięć sekund, użytkownik może czekać ponad trzydzieści.

Jeśli obsługujesz błędy we własnym kodzie, zacznij od najbardziej szczegółowych, a ogólny zostaw na koniec. Gdy ogólny stoi pierwszy, przechwyci wszystko i szczegółowe nigdy się nie uruchomią.

### Przypadek. Kampania i błąd czterysta dwadzieścia dziewięć

Podczas kampanii ruch w aplikacji biletowej wzrósł trzykrotnie. Osiem procent wywołań dostaje błąd limitu. Program ponawia je natychmiast, bez żadnej przerwy, i jest coraz gorzej. Ktoś proponuje dodatkowe klucze API, żeby obejść limit. Jak to naprawić?

### Rozwiązanie

Program ma odczekać tyle, ile podaje nagłówek retry after, i przy kolejnych próbach czekać coraz dłużej. Ruch trzeba też wygładzić, na przykład kolejką dla żądań, które nie są pilne. Dodatkowe klucze nic nie dadzą, bo limity dotyczą całej organizacji i konkretnego modelu.

## Na koniec rozdziału

Po każdym żądaniu zadaj dwa pytania w tej samej kolejności. Czy żądanie się udało, a jeśli nie, to czy błąd minie sam? Jeśli się udało, czy odpowiedź jest kompletna? Dopiero potem czytaj treść. W następnym rozdziale zajmiemy się tym, co do żądania wpisać, czyli promptem.
