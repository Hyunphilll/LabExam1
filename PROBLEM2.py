def tower_of_hanoi(n, from_rod, to_rod, aux_rod):
    if n == 1:
        print(f"Move disk 1 from {from_rod} to {to_rod}")
        return
    tower_of_hanoi(n-1, from_rod, aux_rod, to_rod)
    print(f"Move disk {n} from {from_rod} to {to_rod}")
    tower_of_hanoi(n-1, aux_rod, to_rod, from_rod)

def bubble_sort(arr):
    n = len(arr)
    iteration = 0
    for i in range(n):
        swapped = False
        print(f"Iteration #{iteration + 1} {arr}")
        for j in range(0, n-i-1):
            print(f"Items compared: {arr[j], arr[j+1]} ➔ ", end="")
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                print(f"swapped {arr[j], arr[j+1]}")
                swapped = True
            else:
                print("not swapped")
        iteration += 1
        if not swapped:
            break
    return arr

