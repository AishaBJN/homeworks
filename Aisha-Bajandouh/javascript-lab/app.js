const game = {
    party: [],
    gyms: [
      { location: "Pewter City", completed: false, difficulty: 1 },
      { location: "Cerulean City", completed: false, difficulty: 2 },
      { location: "Vermilion City", completed: false, difficulty: 3 },
      { location: "Celadon City", completed: false, difficulty: 4 },
      { location: "Fuchsia City", completed: false, difficulty: 5 },
      { location: "Saffron City", completed: false, difficulty: 6 },
      { location: "Cinnabar Island", completed: false, difficulty: 7 },
      { location: "Viridian City", completed: false, difficulty: 8 },
    ],
    items: [
      { name: "potion", quantity: 4 },
      { name: "pokeball", quantity: 8 },
      { name: "rare candy", quantity: 99 },
    ],
    difficulty:[],
  }
  console.dir(pokemon, { maxArrayLength: null })
  console.log(game)

  console.log(pokemon[59].name)
   game.difficulty = ["Easy" ,"Med" , "Hard"]



for(let i = 0 ; i < pokemon.length ; i++ ){
    if(pokemon[i].starter == true){
        game.party.push(pokemon[i]);

    }

}   
console.log(Object.values(game))


const i = pokemon.filter(pokemon => pokemon.hp >= 95).slice(0, 3);
game.party.push(i);
console.log(Object.values(game))


for(let i = 0 ; i < game.gyms.length ; i++ ){
    if(game.gyms[i].difficulty < 3 ){
        game.gyms[i].completed = true

    }

}   
console.log(Object.values(game))

