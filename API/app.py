import os
from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel

# Inicializa la aplicación web con FastAPI
app = FastAPI()

# Endpoint GET en "/familia": se usa para obtener la lista de integrantes de la familia
@app.get("/familia")
def get_familia():
    rows = ["Amin", "Marce", "Miranda"]
    return rows

# Endpoint GET en "/superheroesDC": se usa para obtener la lista de superhéroes de DC Comics
@app.get("/superheroesDC")
def get_superheroes():
    rows = ["Superman", "Batman", "Flash", "Linterna Verde", "Mujer maravilla", "Aquaman", "Shazam", "Cyborg"]
    return rows

# Endpoint GET en "/superheroesMarvel": se usa para obtener la lista de superhéroes de Marvel
@app.get("/superheroesMarvel")
def get_superheroes_marvel():
    rows = ["Spider-Man", "Iron Man", "Thor", "Hulk", "Black Widow", "Doctor Strange", "Black Panther", "Captain America"]
    return rows

# Endpoint GET en "/LOTRWarriors": se usa para obtener la lista de personajes y elementos de El Señor de los Anillos
@app.get("/LOTRWarriors")
def get_lotr_warriors():
    rows = ["Frodo", "Sam", "Gandalf", "Aragorn", "Legolas", "Gimli", "Boromir", "Gollum", "El anillo"]
    return rows

# Endpoint GET en "/starwarsWarriors": se usa para obtener la lista de personajes de Star Wars
@app.get("/starwarsWarriors")
def get_starwars_warriors():
    rows = ['Obiwan', 'el pelón del sable morado', 'Darth Vader', 'El de la colita de caballo', 'Yoda']
    return rows

# Endpoint GET en "/warriorsGOT": se usa para obtener la lista de personajes de Game of Thrones
@app.get("/warriorsGOT")
def get_warriors_got():
    rows = ["Jon Snow", "Daenerys Targaryen", "Arya Stark", "Tyrion Lannister", "Cersei Lannister", "Jaime Lannister", "Bran Stark", "Sansa Stark"]
    return rows