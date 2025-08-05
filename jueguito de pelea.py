class characters:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

class movements(characters):
    def __init__(self, name, age, gender, attack=0, defend=0, PH=100, SM=None):
        super().__init__(name, age, gender)
        self.attack = attack
        self.defend = defend
        self.PH = PH
        self.SM = SM

    def show_stats(self):
        return {
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "ataque": self.attack, 
            "defend": self.defend,
            "Point heal": self.PH,
            "special move": self.SM
        }

class Bruiser(movements):

    def __init__(self, name, age, gender, attack=110, defend=70, PH=1500, SM=None):
        super().__init__(name, age, gender, attack, defend, PH, SM)

bruiser_character_data = {
    "Briar": {
        "age": 19,
        "gender": "female",
        "attack": 120,  
        "defend": 60,  
        "PH": 1600,     
        "SM": "Frenesí Vampírico"
    },
    "Kayn (Rhaast)": {
        "age": 3496,
        "gender": "male",
        "attack": 150,  
        "defend": 75,   
        "PH": 1900,     
        "SM": "Furia Daarkin"
    },
    "Warwick": {
        "age": 47,
        "gender": "male",
        "attack": 100,  
        "defend": 85,   
        "PH": 2300,     
        "SM": "Sangre Derramaste"
    }
}


characters_bruiser = {}

for name, stats in bruiser_character_data.items(): 
    character = Bruiser(
        name,
        stats["age"],
        stats["gender"],
        stats["attack"],
        stats["defend"],
        stats["PH"],
        stats["SM"]
    )
    characters_bruiser[name] = character


class Assasins(movements):
    def __init__(self, name, age, gender, attack=170, defend=35, PH=800, SM=None):
        super().__init__(name, age, gender, attack, defend, PH, SM)

assasins_character_data = {
    "Akali": {
        "age": 20,
        "gender": "female",
        "attack": 280,  
        "defend": 30,   
        "PH": 700,      
        "SM": "Kama? o kunai?"
    },
    "Kayn (Sombra)": {
        "age": 21,
        "gender": "male",
        "attack": 350,  
        "defend": 20,   
        "PH": 650,     
        "SM": "De adentro a fuera"
    },
    "Ekko": {
        "age": 20,
        "gender": "male",
        "attack": 230,  
        "defend": 35,   
        "PH": 750,      
        "SM": "Pulzar Z"
    }
}


characters_assasins = {}

for name, stats in assasins_character_data.items(): 
    character = Assasins(
        name,
        stats["age"],
        stats["gender"],
        stats["attack"],
        stats["defend"],
        stats["PH"],
        stats["SM"]
    )
    characters_assasins[name] = character


class Thrower(movements):
    def __init__(self, name, age, gender, attack = 260 , defend=20, PH=500, SM=None):
        super().__init__(name, age, gender, attack, defend, PH, SM)

thrower_character_data = {
    "Jinx": {
        "age": 17,
        "gender": "female",
        "attack": 300,  
        "defend": 25,   
        "PH": 600,      
        "SM": "¡Por los aires!"
    },
    "Heimerdinger": {
        "age": 21,
        "gender": "male",
        "attack": 250,  
        "defend": 30,   
        "PH": 700,     
        "SM": "Mejora!"
    },
    "Teemo": { 
        "age": 20,
        "gender": "male",
        "attack": 200,  
        "defend": 20,
        "PH": 550,      
        "SM": "¡Trampas Nocivas!"
    }
}
characters_Thrower = {}

for name, stats in thrower_character_data.items(): 
    character = Thrower(
        name,
        stats["age"],
        stats["gender"],
        stats["attack"],
        stats["defend"],
        stats["PH"],
        stats["SM"]
    )
    characters_Thrower[name] = character


class Fight:
    def __init__(self, available_characters):
        self.available_characters = available_characters
        self.player1 = None
        self.player2 = None
    def select_character(self, player_number):
        print(f" jugador {player_number} selecciona tu personaje! ")
        character_names = list(self.available_characters.keys())
        for i, name in enumerate(character_names):
            char_obj = self.available_characters[name]
            print(f"{i + 1}. {name} (Ataque: {char_obj.attack}, Defensa: {char_obj.defend}, PH: {char_obj.PH})")
            
characters_bruiser_obj = {}
for name, stats in bruiser_character_data.items():
    characters_bruiser_obj[name] = Bruiser(name, **stats)

characters_assasins_obj = {}
for name, stats in assasins_character_data.items():
    characters_assasins_obj[name] = Assasins(name, **stats)

characters_thrower_obj = {}
for name, stats in thrower_character_data.items():
    characters_thrower_obj[name] = Thrower(name, **stats)

all_instantiated_characters = {}
all_instantiated_characters.update(characters_bruiser_obj)
all_instantiated_characters.update(characters_assasins_obj)
all_instantiated_characters.update(characters_thrower_obj)

characters_by_class = {
    "Bruiser": characters_bruiser_obj,
    "Asesino": characters_assasins_obj,
    "Thrower": characters_thrower_obj
}

class Fight:
    def __init__(self, characters_by_class_data):
        self.characters_by_class_data = characters_by_class_data
        self.player1_char = None
        self.player2_char = None
        self.original_ph_data_sources = {
            "Bruiser": bruiser_character_data,
            "Asesino": assasins_character_data,
            "Thrower": thrower_character_data
        }

    def _select_character_by_class(self, player_number, excluded_char_name=None):
        print(f"\n--- Jugador {player_number}, ¿qué tipo de personaje quieres seleccionar? ---")
        available_classes = list(self.characters_by_class_data.keys())

        for i, class_name in enumerate(available_classes):
            print(f"{i + 1}. {class_name}")

        selected_class_name = None
        while selected_class_name is None:
            try:
                class_choice = int(input(f"Elige el número del tipo de personaje (Jugador {player_number}): "))
                if 1 <= class_choice <= len(available_classes):
                    selected_class_name = available_classes[class_choice - 1]
                    print(f"Has elegido la clase: {selected_class_name}")
                else:
                    print("Número de clase inválido. Por favor, elige un número de la lista.")
            except ValueError:
                print("Entrada inválida. Por favor, ingresa un número.")

        current_class_characters = self.characters_by_class_data[selected_class_name]
        
        filtered_characters_for_selection = {
            name: char_obj for name, char_obj in current_class_characters.items()
            if name != excluded_char_name
        }

        if not filtered_characters_for_selection:
            print(f"No quedan personajes disponibles en la clase {selected_class_name}.")
            return self._select_character_by_class(player_number, excluded_char_name)

        print(f"\n--- Selecciona tu {selected_class_name} ---")
        character_names_in_class = list(filtered_characters_for_selection.keys())

        for i, name in enumerate(character_names_in_class):
            char_obj = filtered_characters_for_selection[name]
            print(f"{i + 1}. {name} (Ataque: {char_obj.attack}, Defensa: {char_obj.defend}, PH: {char_obj.PH})")

        while True:
            try:
                char_choice = int(input(f"Elige el número de tu personaje (Jugador {player_number}): "))
                if 1 <= char_choice <= len(character_names_in_class):
                    selected_char_name = character_names_in_class[char_choice - 1]
                    print(f"Jugador {player_number} ha seleccionado a: {selected_char_name}")

                    original_char = filtered_characters_for_selection[selected_char_name]
                    
                    original_ph_value = self.original_ph_data_sources[selected_class_name][selected_char_name]["PH"]

                    return type(original_char)(
                        original_char.name,
                        original_char.age,
                        original_char.gender,
                        original_char.attack,
                        original_char.defend,
                        original_ph_value,
                        original_char.SM
                    )
                else:
                    print("Número de personaje inválido. Por favor, elige un número de la lista.")
            except ValueError:
                print("Entrada inválida. Por favor, ingresa un número.")

    def select_characters(self):
        print("\n--- ¡Bienvenido al Campo de Batalla! ---")
        self.player1_char = self._select_character_by_class(1)

        print("\n--- ¡Ahora, Jugador 2, es tu turno de seleccionar! ---")
        self.player2_char = self._select_character_by_class(2, excluded_char_name=self.player1_char.name)

        print("\n--- ¡Personajes Seleccionados! ---")
        print(f"\nJugador 1 ({self.player1_char.name}):")
        for key, value in self.player1_char.show_stats().items():
            print(f"  {key}: {value}")

        print(f"\nJugador 2 ({self.player2_char.name}):")
        for key, value in self.player2_char.show_stats().items():
            print(f"  {key}: {value}")

    def start_battle(self):
        if not self.player1_char or not self.player2_char:
            print("Error: Primero debes seleccionar los personajes para la pelea.")
            return

        p1 = self.player1_char
        p2 = self.player2_char

        print(f"\n--- ¡COMIENZA LA PELEA! ---")
        print(f"{p1.name} (PH: {p1.PH}) vs {p2.name} (PH: {p2.PH})")

        turn = 1
        while p1.PH > 0 and p2.PH > 0:
            print(f"\n--- Turno {turn} ---")

            damage_to_p2 = max(1, p1.attack - p2.defend)
            p2.PH -= damage_to_p2
            print(f"{p1.name} ataca a {p2.name} y le inflige {damage_to_p2} de daño.")
            print(f"{p2.name} le quedan {max(0, p2.PH)} Puntos de Salud.")

            if p2.PH <= 0:
                print(f"\n¡{p1.name} ha derrotado a {p2.name}!")
                break

            damage_to_p1 = max(1, p2.attack - p1.defend)
            p1.PH -= damage_to_p1
            print(f"{p2.name} ataca a {p1.name} y le inflige {damage_to_p1} de daño.")
            print(f"{p1.name} le quedan {max(0, p1.PH)} Puntos de Salud.")

            if p1.PH <= 0:
                print(f"\n¡{p2.name} ha derrotado a {p1.name}!")
                break

            turn += 1

        print("\n--- FIN DE LA PELEA ---")
        if p1.PH > 0:
            print(f"¡El ganador es {p1.name}!")
        elif p2.PH > 0:
            print(f"¡El ganador es {p2.name}!")
        else:
            print("¡Ambos personajes cayeron al mismo tiempo! Empate técnico.")

if __name__ == "__main__":
    game_fight = Fight(characters_by_class)
    game_fight.select_characters()
    game_fight.start_battle()



