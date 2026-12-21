# Rozdział pierwszy. Jak działa model i jak go wybrać

Ten rozdział odpowiada na dwa pytania. Jak zachowuje się model językowy i co z tego wynika dla programisty? Oraz jak dobrać model i ilość rozumowania do zadania? Podstawy modeli, podstawy techniczne, wybór modelu i zarządzanie tokenami to razem prawie siedemnaście procent egzaminu.

## Część pierwsza. Wykład

### Tokeny

Model nie czyta liter ani słów. Czyta i pisze tokeny, czyli kawałki tekstu. W języku angielskim jeden token to średnio trzy lub cztery znaki. Polski tekst, kod i dane w formacie JSON zużywają więcej tokenów na słowo niż zwykła angielska proza.

Tokeny są ważne, bo liczy się w nich niemal wszystko: cenę, limity szybkości, rozmiar okna kontekstu i w dużej mierze czas odpowiedzi. Budżet policzony na podstawie liczby angielskich słów będzie za niski, jeśli prawdziwy ruch jest po polsku i zawiera JSON.

Jak policzyć tokeny? Nie przez dzielenie liczby znaków przez cztery i nie tokenizerem innego dostawcy. Służy do tego osobny punkt końcowy API, który nazywa się count tokens. Podajesz mu ten sam model i całe żądanie, czyli prompt systemowy, narzędzia, wiadomości i obrazy. Dostajesz liczbę tokenów wejściowych, zanim wyślesz właściwe zapytanie.

### Okno kontekstu

Context window, czyli okno kontekstu, to stały budżet na jedno żądanie. Mieści się w nim wszystko: prompt systemowy, definicje narzędzi, cała historia rozmowy, dokumenty, obrazy, a także odpowiedź modelu i jego myślenie. Obecne modele mają okno o wielkości miliona tokenów.

Milion to dużo, ale duże okno nie jest zaproszeniem, żeby wrzucać wszystko. Każdy dodatkowy token kosztuje i wydłuża odpowiedź. Co ważniejsze, nieistotna treść rozprasza model. To zjawisko nazywa się context rot, czyli psucie się kontekstu. Dlatego kontekst się dobiera, a nie gromadzi.

### Bezstanowość

Messages API, czyli podstawowe API do rozmowy z modelem, jest bezstanowe. Model nie pamięta poprzedniego żądania. Wrażenie rozmowy bierze się stąd, że aplikacja za każdym razem odsyła całą dotychczasową historię. Jeśli na egzaminie asystent zapomina, co użytkownik powiedział minutę wcześniej, przyczyną jest zwykle to, że aplikacja nie odesłała historii.

Z bezstanowości wynika też koszt. W długiej rozmowie każda tura wysyła ponownie wszystko, co było wcześniej. Dlatego późniejsze tury są coraz droższe i dlatego tak przydatne jest buforowanie promptu, o którym powiem w następnym rozdziale.

### Niedeterministyczność i halucynacje

Model generuje tekst token po tokenie. Dwa identyczne żądania mogą dać dwie różne odpowiedzi. Nie projektuje się więc systemów, które wymagają odpowiedzi identycznej co do znaku. Niezawodność bierze się z jasnego promptu, wymuszonej struktury odpowiedzi, walidacji i ewaluacji.

Kiedyś losowością sterowały parametry temperature, top p i top k. W obecnych modelach i wersjach API zostały usunięte. Żądanie, które je zawiera, kończy się błędem czterysta. Zachowaniem modelu sterujesz teraz przez prompt i poziom wysiłku. Odpowiedź w rodzaju ustaw temperaturę na zero, żeby uzyskać determinizm, jest więc na egzaminie zła.

Halucynacja to zdanie płynne, pewne i nieprawdziwe. Ogranicza się ją na kilka sposobów. Dajesz modelowi dokumenty źródłowe i każesz odpowiadać na ich podstawie. Wyraźnie pozwalasz powiedzieć nie wiem. Prosisz o cytaty albo włączasz funkcję Citations, która wiąże zdania z miejscem w dokumencie. Ważne wyniki sprawdzasz niezależnie. Pewny ton odpowiedzi nie jest dowodem jej poprawności.

### Rodzina modeli

Modele tworzą cztery poziomy. Haiku jest najszybszy i najtańszy. Nadaje się do prostych zadań w dużej liczbie, takich jak klasyfikacja, prosta ekstrakcja czy praca pomocniczych agentów. Sonnet równoważy szybkość, cenę i inteligencję. Nadaje się do codziennej pracy z kodem i agentami. Opus to najlepszy punkt startowy dla złożonej pracy. Fable jest najbardziej zaawansowany i droższy od Opusa. Służy do najtrudniejszych, długich zadań.

Orientacyjne ceny za milion tokenów pokazują proporcje. Haiku kosztuje dziesięć centów za wejście i pięćdziesiąt za wyjście. Sonnet dwa dolary i dziesięć dolarów. Opus cztery dolary i dwadzieścia dolarów. Fable osiem i czterdzieści. Zapamiętaj regułę, a nie liczby: tokeny wyjściowe są pięć razy droższe od wejściowych.

### Jak wybrać model

Kolejność jest taka. Zaczynasz od mocnego modelu, żeby sprawdzić, czy zadanie w ogóle da się dobrze wykonać. Mierzysz jakość na zestawie testowym i ustalasz poprzeczkę. Potem sprawdzasz, czy tańszy model albo niższy wysiłek tę poprzeczkę utrzymuje. Zostawiasz najtańszą konfigurację, która przechodzi.

Porównujesz koszt ukończonego zadania, a nie koszt jednego żądania. Model dwa razy tańszy za żądanie, który potrzebuje trzy razy więcej kroków i częściej zawodzi, wcale nie jest tańszy.

Liczy się też opóźnienie. Prosty czat na stronie sklepu potrzebuje szybkiej odpowiedzi. Nocna analiza umów może trwać dłużej, za to musi być dokładna.

W konfiguracji podajesz dokładny identyfikator modelu i trzymasz go w jednym miejscu. O możliwości modelu, na przykład rozmiar okna i maksymalną długość odpowiedzi, pytasz Models API, zamiast wpisywać je na sztywno.

### Myślenie

Model może rozumować, zanim odpowie. Nazywa się to extended thinking, czyli rozszerzone myślenie. W obecnych modelach działa ono adaptacyjnie: model sam decyduje, ile myśleć w danym przypadku. Parametr thinking ustawia się na typ adaptive. Dawny sposób, czyli stały budżet tokenów na myślenie, pole budget tokens, jest usunięty w nowych modelach i zwraca błąd czterysta.

Myślenie pomaga w matematyce, planowaniu wielu kroków i trudnym kodzie. Przy prostym pytaniu o godziny otwarcia sklepu tylko wydłuża czekanie.

Tokeny myślenia są płatne jak tokeny wyjściowe. Domyślnie treść myślenia jest pomijana w odpowiedzi, a na życzenie można dostać streszczenie. To ustawienie zmienia tylko to, co widzisz. Nie zmienia tego, za co płacisz.

### Poziom wysiłku

Effort, czyli poziom wysiłku, to główne pokrętło nowych modeli. Ma pięć poziomów: niski, średni, wysoki, bardzo wysoki i maksymalny. Wyższy oznacza dokładniejszą pracę, więcej tokenów i dłuższy czas. Niższy oznacza szybciej i taniej.

Niski pasuje do klasyfikacji, prostego czatu i zadań pomocniczych. Wysoki i bardzo wysoki pasują do trudnego kodu i długiej pracy agenta. Na Opusie pięć i pięć domyślny poziom to średni, a myślenia nie da się tam wyłączyć, więc wysiłek jest jedyną kontrolą.

Ustawienia nie kopiuje się z jednej aplikacji do drugiej. Agent do przeglądu kodu i asystent odpowiadający na częste pytania potrzebują różnych poziomów, a właściwy znajdujesz pomiarem.

### Odmowy

Klasyfikator bezpieczeństwa może zatrzymać odpowiedź. API zwraca wtedy status dwieście, czyli formalnie sukces, ale powód zakończenia to refusal, czyli odmowa. Kod, który od razu czyta pierwszy blok tekstu, pokaże pusty wynik albo zakończy się wyjątkiem. Dlatego zawsze najpierw sprawdzasz powód zakończenia. Dla odmów możesz przygotować model zapasowy albo uprzejmy komunikat.

## Część druga. Pułapki

Pierwsza pułapka: liczenie słów albo znaków zamiast tokenów.

Druga pułapka: przekonanie, że skoro okno ma milion tokenów, warto wysyłać całą bazę wiedzy przy każdym pytaniu.

Trzecia pułapka: temperatura jako sposób na determinizm, jakość albo bezpieczeństwo. Tego parametru w obecnych modelach nie ma, a z bezpieczeństwem nigdy nie miał związku.

Czwarta pułapka: ukrycie myślenia jako sposób na niższy rachunek. Rachunek obniża niższy wysiłek.

Piąta pułapka: najmniejszy model na start, bo jest najtańszy. Bez poprzeczki jakości nie wiesz, co tracisz.

Szósta pułapka: porównywanie ceny za żądanie, gdy modele różnią się liczbą kroków i skutecznością.

Siódma pułapka: zdanie, że model zapamiętał coś z poprzedniego wywołania.

Ósma pułapka: mylenie limitu odpowiedzi, czyli max tokens, z rozmiarem okna kontekstu. To dwie różne rzeczy.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Budżet, który nie wytrzymał polskiego

Polska firma handlowa planuje asystenta do pisania opisów produktów. Menedżer produktu policzył słowa w dwustu angielskich przykładach i założył jeden token na słowo. W pilotażu siedemdziesiąt procent ruchu było po polsku, a żądania zawierały specyfikacje w formacie JSON. Wydatki okazały się o sześćdziesiąt procent wyższe, chociaż cennik i liczba żądań zgadzały się z planem.

Wyjaśnienie: rozliczenie jest w tokenach, a polski tekst i JSON potrzebują więcej tokenów na słowo. Nie ma ukrytej opłaty za żądanie i nie jest prawdą, że płaci się tylko za wyjście. Budżet trzeba policzyć ponownie na prawdziwych próbkach, narzędziem do liczenia tokenów.

### Scenariusz drugi. Cała baza wiedzy w każdym pytaniu

Zespół ubezpieczeniowy chciał, żeby asystent niczego nie przeoczył. Dołączył więc całą bazę wiedzy, pięćset tysięcy tokenów, do każdego pytania, nawet o jedną kwotę udziału własnego. Koszt wzrósł pięciokrotnie, opóźnienie trzykrotnie, a trafność spadła z dziewięćdziesięciu dwóch do osiemdziesięciu pięciu procent.

Właściwa zasada: kontekst się dobiera. Zbędne tokeny kosztują, spowalniają i odciągają uwagę modelu od tego, co istotne. Poprawny projekt wyszukuje potrzebny fragment polisy i wysyła tylko jego. Większe okno ani mocniejszy model nie naprawią przyczyny.

### Scenariusz trzeci. Tańszy model, który nie był tańszy

Zespół porównuje dwa modele w agencie do raportów wydatków. Pierwszy kosztuje o połowę mniej za żądanie, ale potrzebuje średnio trzy razy więcej kroków, dwa razy częściej ponawia i kończy poprawnie osiemdziesiąt dwa procent zadań. Drugi kończy dziewięćdziesiąt pięć procent. Dział finansów uznaje pierwszy za tańszy.

Właściwe porównanie to koszt jednego zadania ukończonego z sukcesem, razem z dodatkowymi krokami, ponowieniami i obsługą porażek. Połowa ceny przy trzykrotnie większej liczbie kroków to już półtora raza drożej, a porażki dokładają jeszcze więcej.

### Scenariusz czwarty. Ukryte myślenie i ten sam rachunek

W asystencie badawczym większość rachunku to tokeny wyjściowe. Zespół ukrył treść myślenia, żeby oszczędzić. Po miesiącu rachunek się nie zmienił.

Powód: ustawienie wyświetlania dotyczy widoczności. Model myśli tak samo i te tokeny są płatne. Właściwy ruch to obniżyć wysiłek dla łatwych pytań i potwierdzić na ewaluacji, że jakość się trzyma.

## Część czwarta. Powtórka

Wszystko liczy się w tokenach: koszt, limity i okno kontekstu. Do liczenia służy count tokens.

API jest bezstanowe. Historię odsyła aplikacja.

Kontekst ma być mały i trafny. Nadmiar kosztuje i obniża jakość.

Odpowiedzi nie są deterministyczne, a parametry próbkowania zniknęły. Niezawodność dają struktura, walidacja i ewaluacje.

Haiku do prostych i masowych zadań, Sonnet do codziennej pracy, Opus do złożonej, Fable do najtrudniejszej.

Zaczynasz od mocnego modelu i ewaluacji, a potem schodzisz z kosztem. Liczysz koszt ukończonego zadania.

Myślenie jest adaptacyjne i płatne jak wyjście, nawet ukryte. Steruje nim wysiłek.

Zanim przeczytasz odpowiedź, sprawdzasz powód zakończenia.
