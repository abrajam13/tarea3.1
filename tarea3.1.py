import streamlit as st
from collections import deque

def encontrar_ruta_bfs(grafo, inicio, objetivo):
    cola = deque([[inicio]])
    visitados = set([inicio])

    while cola:
        camino = cola.popleft()
        nodo_actual = camino[-1]

        if nodo_actual == objetivo:
            return camino

        for vecino in grafo.get(nodo_actual, []):
            if vecino not in visitados:
                visitados.add(vecino)
                nuevo_camino = list(camino)
                nuevo_camino.append(vecino)
                cola.append(nuevo_camino)
    return None

# Configuración de la interfaz en Streamlit
st.title("Buscador de Conexiones en Red Social")
st.write("Encuentra la ruta más corta entre dos personas usando el algoritmo BFS.")

# Grafo de la red social
red_social = {
    'Tú': ['Ana', 'Beto'],
    'Ana': ['Tú', 'Carlos', 'Diana'],
    'Beto': ['Tú', 'Elena'],
    'Carlos': ['Ana'],
    'Diana': ['Ana', 'Facundo'],
    'Elena': ['Beto'],
    'Facundo': ['Diana']
}

# Selección de usuarios
nodos = list(red_social.keys())
inicio = st.selectbox("Selecciona el punto de partida:", nodos, index=0)
objetivo = st.selectbox("Selecciona el objetivo:", nodos, index=6)

if st.button("Buscar Ruta"):
    ruta = encontrar_ruta_bfs(red_social, inicio, objetivo)
    
    if ruta:
        st.success(f"Ruta encontrada: {' ➔ '.join(ruta)}")
        st.info(f"Número de saltos: {len(ruta) - 1}")
    else:
        st.error("No se encontró una ruta entre estos dos usuarios.")

# Mostrar el grafo actual como referencia
with st.expander("Ver conexiones de la red"):
    st.json(red_social)