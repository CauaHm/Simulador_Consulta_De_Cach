from collections import deque
import time


list_l1 =  deque([], maxlen=5)
list_l2 = deque([], maxlen=10)
memoriaRam = deque([], maxlen=1000)

consultas = [10, 20, 30, 40, 50, 60, 70, 10, 30, 80, 90, 100, 110, 120, 60, 130, 140, 150, 160, 170, 50, 180, 130, 190, 200]

def list_1_add_item(item):
    if len(list_l1) >= 5:
        last_item = list_l1[-1]
        list_l2.appendleft(last_item)
    list_l1.appendleft(item)

def find_number(number):
    if number in list_l1:
        print("buscando no cache 1...")
        text = f"O item encontrado na lista 1 sem atrasos\n"
        return text
    elif number in list_l2:
        print("buscando no cache 2...")
        time.sleep(.5)
        list_l2.remove(number)
        list_1_add_item(number)
        text = f"O item encontrado no chache 2 com um atraso de 0.5\n"
        return text
    else:
        print("Buscando na memoria RAM...")
        time.sleep(1.5)
        list_1_add_item(number)
        text = f"O número {number} foi encontrado na memória principal com atraso de 1.5\n"
        return text 

#consultas = [10, 20, 30, 40, 50, 60, 70, 10, 30, 80, 90, 100, 110, 120, 60, 130, 140, 150, 160, 170, 50, 180, 130, 190, 200]

for num in consultas:
    print(f"--- Consultando número: {num} ---")
    resultado = find_number(num)
    print(resultado)
    print(f"L1: {list(list_l1)}")
    print(f"L2: {list(list_l2)}")
    print("\n")

print("===== RESULTADO FINAL =====")
print(f"L1 Final: {list(list_l1)}")
print(f"L2 Final: {list(list_l2)}")