# Rozdział pierwszy. Jak działa model i jak go wybrać

Zaczynamy od samego modelu. W tym rozdziale dowiesz się, jak model czyta tekst, dlaczego nie pamięta rozmowy i skąd biorą się jego pomyłki. Potem wybierzemy model do zadania i ustalimy, ile ma się nad nim zastanawiać.

## Tokeny

Najpierw zobaczmy, jak model widzi tekst. Nie czyta liter ani słów, tylko tokeny, czyli krótkie kawałki tekstu. Po angielsku jeden token to średnio trzy lub cztery znaki. Polski tekst dzieli się na drobniejsze kawałki, więc zużywa więcej tokenów. Tak samo jest z kodem i z danymi w formacie JSON, w którym programy wymieniają się informacjami.

W tokenach liczy się prawie wszystko: cena, limity szybkości i w dużej mierze czas odpowiedzi. Dlatego dobrze jest policzyć je przed wysłaniem żądania. Nie dziel w tym celu liczby znaków przez cztery i nie używaj narzędzia innego dostawcy, bo każdy model dzieli tekst inaczej. Służy do tego osobna funkcja API o nazwie count tokens. API to interfejs, przez który twój program rozmawia z modelem. Podajesz tej funkcji nazwę modelu i całe żądanie, razem z instrukcjami, narzędziami i obrazami. W odpowiedzi dostajesz liczbę tokenów wejściowych.

### Przypadek. Budżet, który nie wytrzymał polskiego

Polska firma handlowa planuje asystenta do pisania opisów produktów. Ktoś policzył słowa w dwustu angielskich przykładach i założył jeden token na słowo. W pilotażu siedemdziesiąt procent ruchu było po polsku, a żądania zawierały dane produktów w formacie JSON. Wydatki okazały się o sześćdziesiąt procent wyższe, chociaż cennik i liczba żądań zgadzały się z planem. Skąd ta różnica?

### Rozwiązanie

Płaci się za tokeny, a nie za słowa. Polski tekst i JSON potrzebują ich więcej niż angielskie przykłady, na których oparto budżet. Trzeba go policzyć jeszcze raz na prawdziwych żądaniach. Błędne odpowiedzi mówią o stałej opłacie za każde żądanie albo o opłacie za samo wyjście. Żadna z nich nie jest prawdziwa.

## Okno kontekstu

Tokeny mają nie tylko cenę, ale też górną granicę. Model ma pamięć roboczą, która nazywa się oknem kontekstu, po angielsku context window. W jednym żądaniu musi się w niej zmieścić wszystko: instrukcje, opisy narzędzi, historia rozmowy, dokumenty i obrazy. Mieszczą się w niej także odpowiedź modelu i jego myślenie. Obecne modele mają okno o wielkości miliona tokenów.

To dużo, ale nie jest to zaproszenie, żeby wysyłać wszystko. Każdy dodatkowy token kosztuje i wydłuża odpowiedź. Zbędna treść szkodzi też jakości, bo odciąga uwagę modelu od tego, co ważne. To zjawisko nazywa się po angielsku context rot, czyli psucie się kontekstu.

### Przypadek. Cała baza wiedzy w każdym pytaniu

Zespół ubezpieczeniowy chciał, żeby asystent niczego nie przeoczył. Do każdego pytania dołączał więc całą bazę wiedzy, czyli pięćset tysięcy tokenów. Robił to nawet wtedy, gdy klient pytał o jedną kwotę. Koszt wzrósł pięciokrotnie, a czas odpowiedzi trzykrotnie. Trafność spadła z dziewięćdziesięciu dwóch do osiemdziesięciu pięciu procent. Co trzeba zmienić?

### Rozwiązanie

Asystent powinien najpierw znaleźć właściwy fragment polisy i wysłać modelowi tylko ten fragment. Większe okno ani mocniejszy model nie pomogą, bo przyczyną jest nadmiar treści.

## Model nie pamięta rozmowy

Okno kontekstu dotyczy jednego żądania. Co dzieje się między żądaniami? Nic, bo API jest bezstanowe. To znaczy, że model nie pamięta poprzedniego żądania. Wrażenie rozmowy bierze się stąd, że twoja aplikacja za każdym razem odsyła całą dotychczasową historię.

Wynikają z tego dwie rzeczy. Pierwsza rzecz dotyczy błędów. Jeśli asystent zapomina, co użytkownik napisał minutę wcześniej, najpewniej aplikacja nie odesłała historii. Druga rzecz dotyczy kosztu. Każda kolejna tura wysyła ponownie wszystko, co było przed nią, więc długa rozmowa staje się coraz droższa. W następnym rozdziale poznasz sposób, który mocno obniża ten koszt.

## Dlaczego odpowiedzi się różnią

Brak pamięci to jedna niespodzianka. Druga niespodzianka jest taka, że to samo żądanie wysłane dwa razy może dać dwie różne odpowiedzi. Model tworzy tekst token po tokenie i za każdym razem wybiera spośród wielu możliwych. Nie projektuj więc systemu, który wymaga odpowiedzi identycznej co do znaku. W testach sprawdzaj własności wyniku, na przykład czy kategoria jest właściwa i czy są wszystkie potrzebne pola.

Dawniej losowością sterowały parametry o nazwach temperature, top p i top k. W obecnych modelach ich nie ma, a żądanie, które je zawiera, kończy się błędem. Odpowiedź, która każe ustawić temperaturę na zero, żeby wyniki były powtarzalne, jest więc na egzaminie błędna. Teraz zachowanie modelu kształtujesz jasnymi instrukcjami i poziomem wysiłku, o którym za chwilę.

## Halucynacje

Zmienność łatwo zauważyć. Groźniejsza jest halucynacja, czyli zdanie płynne, pewne i nieprawdziwe. Pewny ton odpowiedzi nie dowodzi, że jest ona poprawna.

Halucynacje ograniczasz na trzy sposoby. Pierwszy sposób to dokumenty. Dajesz modelowi źródło i każesz odpowiadać na jego podstawie. Drugi sposób to zgoda na niewiedzę. Piszesz wprost, że gdy w źródle nie ma odpowiedzi, model ma to powiedzieć albo przekazać sprawę człowiekowi. Trzeci sposób to cytaty. Służy do nich funkcja o nazwie Citations, która łączy zdania odpowiedzi z miejscem w dokumencie. Dzięki niej łatwo sprawdzisz, skąd pochodzi każda informacja.

## Cztery modele

Wiesz już, czego spodziewać się po każdym modelu. Teraz zobaczmy, czym się między sobą różnią. Modele Claude tworzą cztery poziomy. Haiku jest najszybszy i najtańszy, więc nadaje się do prostych zadań w dużej liczbie, na przykład do sortowania zgłoszeń. Sonnet łączy szybkość z jakością i pasuje do codziennej pracy z kodem. Opus radzi sobie ze złożoną pracą. Fable jest najmocniejszy i najdroższy, przeznaczony do najtrudniejszych, długich zadań.

Cen nie musisz znać na pamięć, ale zapamiętaj proporcje. Opus kosztuje dwa razy więcej niż Sonnet, a Fable dwa razy więcej niż Opus. Haiku jest wielokrotnie tańszy od pozostałych. W każdym modelu token wyjściowy, czyli napisany przez model, jest pięć razy droższy od wejściowego.

## Jak wybrać model

Skoro ceny tak się różnią, kusi, żeby zacząć od najtańszego. To błąd, bo nie wiesz wtedy, ile jakości tracisz. Zacznij od mocnego modelu i sprawdź, czy zadanie w ogóle da się dobrze wykonać. Zmierz jakość na zestawie testowym i ustal, jaki wynik jest wystarczający. Dopiero potem sprawdzaj, czy tańszy model też go osiąga. Zostaje najtańszy, który zdaje ten test.

Liczy się też czas. Czat na stronie sklepu musi odpowiadać szybko, a nocna analiza umów może trwać dłużej, byle była dokładna.

Rozmiaru okna i najdłuższej możliwej odpowiedzi nie wpisuj w kodzie na sztywno. Te liczby różnią się między modelami, a podaje je na bieżąco Models API.

### Przypadek. Tańszy model, który nie był tańszy

Zespół porównuje dwa modele w asystencie do raportów wydatków. Pierwszy model kosztuje o połowę mniej za żądanie, ale potrzebuje średnio trzy razy więcej kroków. Dwa razy częściej ponawia próby i poprawnie kończy osiemdziesiąt dwa procent zadań. Drugi model poprawnie kończy dziewięćdziesiąt pięć procent. Dział finansów uważa, że pierwszy jest tańszy. Czy ma rację?

### Rozwiązanie

Nie ma. Trzy razy więcej kroków za pół ceny to już półtora raza drożej. Do tego dochodzą ponowienia i obsługa nieudanych zadań. Porównywać trzeba koszt jednego zadania zakończonego sukcesem, a nie koszt jednego żądania.

## Myślenie i poziom wysiłku

Wybór modelu to nie koniec, bo ten sam model może odpowiedzieć od razu albo najpierw rozważyć problem. To drugie nazywa się myśleniem, po angielsku extended thinking. Pomaga w matematyce, planowaniu i trudnym kodzie. Przy pytaniu o godziny otwarcia sklepu tylko wydłuża czekanie. W obecnych modelach myślenie jest adaptacyjne, po angielsku adaptive, czyli Claude sam decyduje, ile go potrzeba. Dawniej programista ustawiał stały budżet tokenów na myślenie, po angielsku budget tokens. Nowe modele odrzucają takie żądanie. Treści myślenia domyślnie nie widać, ale możesz poprosić o jej streszczenie.

Twoim pokrętłem jest poziom wysiłku, po angielsku effort. Ma pięć stopni, od niskiego do maksymalnego. Niski stopień daje szybszą i tańszą odpowiedź, więc pasuje do klasyfikacji i prostego czatu. Wysoki stopień oznacza dokładniejszą pracę, więcej tokenów i dłuższy czas, więc pasuje do trudnego kodu. W najnowszych modelach Opus domyślny jest stopień średni, a myślenia nie da się wyłączyć. Jeśli zadanie wymaga innego stopnia, ustaw go jawnie.

Nie kopiuj tego ustawienia z jednej aplikacji do drugiej. Program do przeglądu kodu i asystent odpowiadający na częste pytania potrzebują różnych stopni. Właściwy znajdziesz pomiarem.

### Przypadek. Ukryte myślenie i ten sam rachunek

W asystencie badawczym większość rachunku to tokeny wyjściowe. Zespół chciał oszczędzić, więc ukrył treść myślenia w odpowiedziach. Po miesiącu rachunek się nie zmienił. Dlaczego, i co naprawdę go obniży?

### Rozwiązanie

Ukrycie myślenia zmienia tylko to, co widać. Model myśli tak samo długo, a tokeny myślenia są płatne jak wyjściowe. Rachunek obniży niższy poziom wysiłku dla łatwych pytań. Przed taką zmianą trzeba sprawdzić na zestawie testowym, że jakość się utrzymuje.

## Na koniec rozdziału

Zapamiętaj z tego rozdziału jedno zdanie: model wie tylko to, co mu wyślesz, a ty płacisz za wszystko, co przeczyta i napisze. Warto więc dobrze zaplanować każde żądanie. W następnym rozdziale zobaczymy, jak ono wygląda i co może pójść nie tak po jego wysłaniu.
