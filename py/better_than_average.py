class_points = [50]
your_points = 50
# average = sum(class_points) / len(class_points)



def better_than_average(class_points, your_points):
    average = sum(class_points) / len(class_points)
    if (average >= your_points): return False
    if (average < your_points): return True


print(better_than_average(class_points, your_points))
# print(average)


# ARGOMENTI: funzioni, liste, sum, len, if, booleani, scope
# IN PAROLE MIE: la media è sum(lista) / len(lista); un confronto restituisce già True o False
# ERRORE CHE HO FATTO: parentesi attorno alla condizione dell'if, abitudine da JavaScript
# Il secondo if è il contrario del primo, quindi basterebbe un else
