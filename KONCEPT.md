# Fem sinnen

**Mål (en sak):** barnet kopplar en vardaglig händelse till rätt sinne och rätt kroppsdel.
**Målgrupp:** biologi åk 1–3 (6–9 år), förskoleklass–åk 2 kan spela nivå 1.
**Kärnmekanik:** en scen ritas överst (regnbåge, klocka, citron, isbit …), barnet trycker på
kortet med ögat, örat, näsan, tungan eller handen. Rätt kort blir grönt och en kort förklaring
läses upp och skrivs ut. Fel kostar ingen stjärna; efter två fel pulserar rätt kort.
**Svårighet:** nivå 1 tre kort, nivå 2 fyra, nivå 3 alla fem – fler val, inte kortare tid.
**5-minuterssession:** tolv uppgifter i tre nivåer, stjärna per uppgift utan fel.
**Belöning barnet kan berätta om:** "Jag kan alla fem sinnena – ögat ser, örat hör, näsan luktar,
tungan smakar och huden känner."
**Lgr22:** BI.1-3.2.2 – "Människans upplevelser av ljus, ljud, värme, smak och doft med hjälp av olika sinnen."
**iPad:** allt ritas i kod (SVG), inga bildfiler, inget nät efter första besöket, fungerar utan ljud.

## Testplan (mätbar)
- Spelbar med bara fingrar: hela sessionen med `Input.dispatchTouchEvent`, 12/12 rundor.
- Allt ryms: scrollHeight−innerHeight = 0 och scrollWidth−innerWidth = 0 vid 1024×768, 768×1024, 390×844, 1440×900.
- Träffytor: minst 91 px på alla kort (mätt i alla fyra storlekar).
- Svensk text i barnets nivå, "du", inga lånord.
- Återkoppling + nytt försök: fel ger skakning, andra felet puls på rätt kort.
- Ingen inloggning, reklam, länk ut, ingen talsyntes (mp3 med rösten omni).
- Korrekt fakta: sinnena och huden som känner värme/kyla/beröring enligt grundläggande läroboksstoff.
- Kottens hörn (80×80 uppe till vänster) tomt i start, spel och slut.
