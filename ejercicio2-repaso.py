import requests

url = "https://pokeapi.co/api/v2/pokemon/"
    
response = requests.get(url)    
        # Si la respuesta es 200 (OK)
if response.status_code == 200:
            datos = response.json()
            
            print("Lista de los primeros 20 Pokémon de Kanto:\n")

            for i, pokemon in enumerate(datos["results"], start=1):
                print(f"{i}. {pokemon['name'].capitalize()}")
else:
    print(f"Error al obtener los datos:{response.status_code}")
            


