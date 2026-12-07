## 🎯 Moduł 2 — najważniejsze tematy na egzamin

**Powiązane domeny:** Agents and Workflows (14,7%) · Prompt and Context Engineering (11,0%) · Tool Implementation (4,4%) · Claude API Mechanics (6,8%: narzędzia, streaming, vision, batch).

Moduł 2 obejmuje łącznie ok. **30% egzaminu**.

### Bardzo wysokie prawdopodobieństwo

1. **Workflow czy agent.** Agent ma sens, gdy zadanie jest otwarte, wartościowe, wykonalne, a błędy są odwracalne. W pozostałych przypadkach lepsze jest pojedyncze wywołanie albo workflow (chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer).
2. **Sub-agenci i hierarchie.** Manager/supervisor deleguje pracę, a sub-agent ma czysty kontekst (izolacja kontekstu) i zwraca skrót. Delegacja wymaga jasnego celu, granic i formatu wyniku.
3. **Pętla narzędzi.** `tool_use`, potem `tool_result` z pasującym `tool_use_id`. Wszystkie wyniki idą w jednej wiadomości `user`, wyniki na początku treści. Błędy zgłasza się przez `is_error: true`.
4. **Pisanie opisów narzędzi.** Co narzędzie robi, kiedy go używać, kiedy nie, co oznaczają parametry. Mało, dobrze zakresowanych narzędzi z przestrzeniami nazw. Zwięzłe wyniki z paginacją.
5. **Zarządzanie kontekstem.** Zapobieganie dryfowi i rozrostowi kontekstu: przycinanie wyników narzędzi (context editing), compaction, izolacja przez sub-agentów, retrieval just-in-time.
6. **Inżynieria promptu.** Jasność instrukcji, przykłady few-shot (spójne z instrukcjami), co umieścić w prompcie systemowym, a co w turze użytkownika, ograniczenia formatu, iteracyjne poprawki, **sanityzacja wejścia** (tagi XML na dane).

### Wysokie prawdopodobieństwo

7. **Narzędzia klienckie i serwerowe.** Web search, web fetch i code execution działają u Anthropic. `pause_turn`. Web fetch pobiera tylko adresy obecne w rozmowie.
8. **Wzorce zatwierdzania.** Człowiek akceptuje akcje nieodwracalne, a zgoda jest wymuszona w kodzie.
9. **Pamięć agenta.** Zewnętrzny magazyn i notatki postępu. Treść pamięci to dane, nie instrukcje. Pamięć izoluje się per tenant.
10. **Bloki myślenia w pętli** odsyła się bez zmian.
11. **Obsługa wyjścia.** Structured outputs, walidacja, defensywne parsowanie, odrzucanie ucięć `max_tokens`.
12. **Multimodalność i batch.** Etykiety przy wielu obrazach, limity PDF, Files API (`file_id`), wyniki batcha łączone po `custom_id`.

### Typowe pułapki

- Rozbijanie wyników równoległych narzędzi na kilka wiadomości.
- Wymuszone `tool_choice` (`any`/`tool`) jest odrzucane w najnowszych modelach. Zamiast tego użyj `auto` z dobrym opisem albo structured outputs.
- Przy compaction odsyła się pełne `response.content`, nie sam tekst.
- Zbyt sztywny prompt z setkami reguł. Lepsze są zasady i kilka kanonicznych przykładów.
- Frameworki agentowe (Strands, LangGraph, PydanticAI) są w planie egzaminu. Warto wiedzieć, że to warstwy abstrakcji do budowy agentów i workflow.
