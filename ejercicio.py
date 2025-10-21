import random
import time
import tracemalloc
from collections import defaultdict, deque
import heapq

# =======================================================
# FUNCIÓN GENERAL PARA MEDIR RENDIMIENTO
# =======================================================

def medir_rendimiento(func, data):
    tracemalloc.start()
    inicio = time.perf_counter()
    comparaciones, intercambios = func(data)
    fin = time.perf_counter()
    memoria_actual, memoria_pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "tiempo_ms": (fin - inicio) * 1000,
        "comparaciones": comparaciones,
        "intercambios": intercambios,
        "memoria_usada_kb": memoria_pico / 1024
    }

# =======================================================
# ALGORITMOS DE ORDENAMIENTO
# =======================================================

def insertion_sort(arr):
    arr = arr.copy()
    comparaciones = intercambios = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            comparaciones += 1
            arr[j + 1] = arr[j]
            intercambios += 1
            j -= 1
        comparaciones += 1 if j >= 0 else 0
        arr[j + 1] = key
    return comparaciones, intercambios

def selection_sort(arr):
    arr = arr.copy()
    comparaciones = intercambios = 0
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparaciones += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            intercambios += 1
    return comparaciones, intercambios

def bubble_sort(arr):
    arr = arr.copy()
    comparaciones = intercambios = 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            comparaciones += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                intercambios += 1
    return comparaciones, intercambios

def merge_sort(arr):
    arr = arr.copy()
    comparaciones = intercambios = 0

    def merge(left, right):
        nonlocal comparaciones, intercambios
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparaciones += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                intercambios += 1
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def merge_sort_rec(array):
        if len(array) <= 1:
            return array
        mid = len(array) // 2
        left = merge_sort_rec(array[:mid])
        right = merge_sort_rec(array[mid:])
        return merge(left, right)

    merge_sort_rec(arr)
    return comparaciones, intercambios

def quick_sort(arr):
    arr = arr.copy()
    comparaciones = intercambios = 0

    def partition(low, high):
        nonlocal comparaciones, intercambios
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            comparaciones += 1
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                intercambios += 1
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        intercambios += 1
        return i + 1

    def quick_sort_rec(low, high):
        if low < high:
            pi = partition(low, high)
            quick_sort_rec(low, pi - 1)
            quick_sort_rec(pi + 1, high)

    quick_sort_rec(0, len(arr) - 1)
    return comparaciones, intercambios

def heap_sort(arr):
    arr = arr.copy()
    comparaciones = intercambios = 0
    n = len(arr)

    def heapify(n, i):
        nonlocal comparaciones, intercambios
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2

        if l < n:
            comparaciones += 1
            if arr[l] > arr[largest]:
                largest = l
        if r < n:
            comparaciones += 1
            if arr[r] > arr[largest]:
                largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            intercambios += 1
            heapify(n, largest)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        intercambios += 1
        heapify(i, 0)

    return comparaciones, intercambios

# =======================================================
# ALGORITMOS DE GRAFOS
# =======================================================

def generar_grafo_aleatorio(n):
    grafo = defaultdict(list)
    for _ in range(n * 2):  # cantidad moderada de aristas
        u = random.randint(0, n - 1)
        v = random.randint(0, n - 1)
        if u != v:
            peso = random.randint(1, 10)
            grafo[u].append((v, peso))
    # Asegurar que todos los nodos existan como claves
    for i in range(n):
        _ = grafo[i]
    return grafo

def bfs(data):
    grafo = data
    inicio = 0
    visitado = set()
    cola = deque([inicio])
    comparaciones = intercambios = 0
    while cola:
        nodo = cola.popleft()
        if nodo not in visitado:
            visitado.add(nodo)
            for vecino, _ in grafo[nodo]:
                comparaciones += 1
                if vecino not in visitado:
                    cola.append(vecino)
                    intercambios += 1
    return comparaciones, intercambios

def dijkstra(data):
    grafo = data
    inicio = 0
    dist = {v: float("inf") for v in grafo}
    dist[inicio] = 0
    pq = [(0, inicio)]
    comparaciones = intercambios = 0
    while pq:
        d, u = heapq.heappop(pq)
        for v, peso in grafo[u]:
            comparaciones += 1
            if dist[v] > d + peso:
                dist[v] = d + peso
                heapq.heappush(pq, (dist[v], v))
                intercambios += 1
    return comparaciones, intercambios

def bellman_ford(data):
    # Crear lista de aristas
    grafo = [(u, v, w) for u in data for v, w in data[u]]
    n = len(data)
    dist = {v: float("inf") for v in data}
    dist[0] = 0
    comparaciones = intercambios = 0

    # Recorre V-1 veces todas las aristas
    for _ in range(n - 1):
        for u, v, w in grafo:
            comparaciones += 1
            # Si alguno no existe en dist, inicialízalo
            if v not in dist:
                dist[v] = float("inf")
            if u not in dist:
                dist[u] = float("inf")
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                intercambios += 1
    return comparaciones, intercambios


def dag(data):
    grafo = data
    visitado = set()
    pila = []
    comparaciones = intercambios = 0

    def dfs(v):
        nonlocal comparaciones, intercambios
        visitado.add(v)
        for vecino, _ in grafo[v]:
            comparaciones += 1
            if vecino not in visitado:
                intercambios += 1
                dfs(vecino)
        pila.append(v)

    for nodo in grafo:
        if nodo not in visitado:
            dfs(nodo)
    return comparaciones, intercambios

# =======================================================
# EJECUCIÓN GENERAL
# =======================================================

if __name__ == "__main__":
    tamanos = [100, 500, 1000]
    algoritmos = {
        "InsertionSort": insertion_sort,
        "SelectionSort": selection_sort,
        "MergeSort": merge_sort,
        "QuickSort": quick_sort,
        "BubbleSort": bubble_sort,
        "HeapSort": heap_sort,
        "BFS": bfs,
        "Dijkstra": dijkstra,
        "Bellman-Ford": bellman_ford,
        "DAG": dag
    }

    for n in tamanos:
        print(f"\n========== RESULTADOS PARA N = {n} ==========")
        array = [random.randint(0, 10000) for _ in range(n)]
        grafo = generar_grafo_aleatorio(n)

        for nombre, funcion in algoritmos.items():
            if nombre in ["BFS", "Dijkstra", "Bellman-Ford", "DAG"]:
                datos = grafo
            else:
                datos = array
            resultados = medir_rendimiento(funcion, datos)
            print(f"{nombre:15s} | Tiempo: {resultados['tiempo_ms']:8.3f} ms | "
                  f"Comparaciones: {resultados['comparaciones']:7d} | "
                  f"Intercambios: {resultados['intercambios']:7d} | "
                  f"Memoria: {resultados['memoria_usada_kb']:8.2f} KB")
