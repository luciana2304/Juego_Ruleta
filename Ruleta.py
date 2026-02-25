import random
import time

while True:
    lista1 = ['manzana','pera','uva','mango','piña']
    lista2 = ['manzana','pera','uva','mango','piña']
    lista3 = ['manzana','pera','uva','mango','piña']

    random_lista1 = random.choice(lista1)
    random_lista2 = random.choice(lista2)
    random_lista3 = random.choice(lista3)
    print(random_lista1, random_lista2, random_lista3)
    inicio = time.time()
    if random_lista1 == random_lista2 == random_lista3:
        print('Ganaste!')
        final = time.time()
        diferencia = final-inicio
        print(f'te demoraste {diferencia} segundos')
        if diferencia > 60:
            print(diferencia / 60)
        break

    else:
        print('Perdiste \n')
        time.sleep(1)



    
        

    

