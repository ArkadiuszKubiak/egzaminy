## 🎯 Moduł 5 — najważniejsze tematy na egzamin

**Powiązane domeny:** Applications and Integration (33,1%: Understanding Requirements 3,4%, Systems Life Cycle 2,8%, Configuration Management 4,1%, Software Engineering Foundations 7,4%, Claude Application Design 8,6%) · Agent Construction (5,3%: modele wdrożenia) · Guardrails and Safe Deployment (2,3%).

Moduł 5 obejmuje łącznie ok. **15–20% egzaminu**, bo to on najbardziej odpowiada największej domenie.

### Bardzo wysokie prawdopodobieństwo

1. **Wymagania.** Wymagania funkcjonalne i infrastrukturalne wyprowadza się z wymagań biznesowych i architektury. Muszą być mierzalne (dokładność, p90, koszt). Ograniczenia to m.in. rezydencja danych, zgodność i budżet. Trzeba też ocenić, czy LLM to w ogóle właściwe narzędzie.
2. **Cykl życia systemu i SDLC.** Discovery, prototyp, iteracje sterowane ewaluacją, pilot, produkcja, monitoring, wycofanie. Kontrola wersji, code review, refaktoryzacja.
3. **Zarządzanie konfiguracją.** **Przypinanie wersji modelu** (zmiany tylko po ewaluacji), **wersjonowanie promptów**, zależności pluginów, konfiguracja warstwowa z walidacją.
4. **Zmiany łamiące między wydaniami modeli.** Migracja to ewaluacje, dostrojenie `effort`, oczyszczenie promptów, wdrożenie etapowe i rollback.
5. **Modele wdrożenia agentów.** Self-hosted (Agent SDK, Tool Runner, własna pętla) albo hostowany przez Anthropic (Managed Agents). Wybór zależy od wymagań, np. ZDR i obciążenia operacyjnego.

### Wysokie prawdopodobieństwo

6. **Platformy zewnętrzne.** Bedrock, Vertex AI i Foundry działają w ramach istniejących umów chmurowych. Różnią się dostępnością funkcji, klientami i ID modeli.
7. **Wdrażanie.** Canary, A/B, shadow traffic, feature flagi, szybki rollback, osobne środowiska i klucze.
8. **Granice zaufania.** Wejście z zewnątrz to dane. Wyjście modelu jest niezaufane, dopóki nie przejdzie walidacji. Na każdej granicy obowiązują najmniejsze uprawnienia.
9. **Pakowanie i ponowne użycie.** Skill, plugin, serwer MCP. Wersjonowanie semantyczne (zmiana schematu wyjścia to wersja główna). Ewaluacje w CI.
10. **IP i licencje.** Potwierdzenie praw z umowy, licencje zależności, sekrety w historii gita (rotacja klucza, czysta historia).

### Typowe pułapki

- Zmiana pola w schemacie wyjścia wydana jako „patch”.
- Usunięcie sekretu tylko z ostatniego commita.
- „Treść wewnętrzna” nie oznacza „zaufanej”, jeśli wielu użytkowników może ją edytować.
- Decyzje regulowane (np. kredytowe) podejmuje człowiek, a model je wspiera.
