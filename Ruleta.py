import random

lista1 = ['manzana','pera','uva','mango','piña']
lista2 = ['manzana','pera','uva','mango','piña']
lista3 = ['manzana','pera','uva','mango','piña']

random_lista1 = random.choice(lista1)
random_lista2 = random.choice(lista2)
random_lista3 = random.choice(lista3)
print(random_lista1, random_lista2, random_lista3)
if random_lista1 == random_lista2 == random_lista3:
    print('Ganaste!')
else:
    print('Perdiste')
