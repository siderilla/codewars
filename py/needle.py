#creazione di una LISTA (sembra un array, ma non lo è) di elementi
#funzione a cui passiamo come parametro la lista dichiarata sopra
#ciclo for per attraversare gli indici della lista
#len() restituisce il numero di elementi della lista
#range() genera gli indici da 0 a len(lista)-1
#if verifica se l'elemento corrente corrisponde a quello cercato
#return restituisce il risultato e termina immediatamente la funzione

haystack = ["hay", "junk", "needle", "hay", "moreJunk", "randomJunk", "needle"]

def find_needle(haystack):
    for i in range(len(haystack)):
        if haystack[i] == "needle":
            return i, f"found the needle at position {i}"

#per visualizzare il risultato su terminale si usa print
print(find_needle(haystack))

#per aggiungere una stringa personalizzata oltre alla variabile si scrive f"stringa personalizzara + {variabile}"
#le f-string è un modo per creare stringhe dinamiche in Python, cioè stringhe che possono contenere variabili, risultati di operazioni o espressioni direttamente al loro interno
#la f sta per formatted string literal

###############

# def find_needle(haystack):
#     return f'found the needle at position {haystack.index("needle")}' if 'needle' in haystack else 'none'

#ANALISI: qui prende in considerazione la possibilità che "needle" manchi dalla lista
#usa .index("elemento") direttamente nel return - nessun ciclo for qui


# ARGOMENTI: liste, for, range, len, return, f-string, in, .index, tuple