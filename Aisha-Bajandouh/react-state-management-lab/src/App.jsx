// src/App.jsx
import { useState } from "react";
import "./App.css";

const App = () => {
  const [Team, setTeam] = useState([]);
  const [Money, setMoney] = useState(100);  
  {/* ref openai */}
  const [msg, setMsg] = useState("");
  const [zombieFighters, setZombieFighters] = useState([
    {
      id: 1,
      name: "Survivor",
      price: 12,
      strength: 6,
      agility: 4,
      img: "https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/0c2d6b.png",
    },
    {
      id: 2,
      name: "Scavenger",
      price: 10,
      strength: 5,
      agility: 5,
      img: "https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/033a16.png",
    },
    {
      id: 3,
      name: "Shadow",
      price: 18,
      strength: 7,
      agility: 8,
      img: "https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/262c36.png",
    },
    {
      id: 4,
      name: 'Tracker',
      price: 14,
      strength: 7,
      agility: 6,
      img: 'https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/3c1e70.png',
    },
    {
      id: 5,
      name: 'Sharpshooter',
      price: 20,
      strength: 6,
      agility: 8,
      img: 'https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/4b2900.png',
    },
    {
      id: 6,
      name: 'Medic',
      price: 15,
      strength: 5,
      agility: 7,
      img: 'https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/5a1e02.png',
    },
    {
      id: 7,
      name: 'Engineer',
      price: 16,
      strength: 6,
      agility: 5,
      img: 'https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/5e103e.png',
    },
    {
      id: 8,
      name: 'Brawler',
      price: 11,
      strength: 8,
      agility: 3,
      img: 'https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/67060c.png',
    },
    {
      id: 9,
      name: 'Infiltrator',
      price: 17,
      strength: 5,
      agility: 9,
      img: 'https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/ac3220.png',
    },
    {
      id: 10,
      name: 'Leader',
      price: 22,
      strength: 7,
      agility: 6,
      img: 'https://pages.git.generalassemb.ly/modular-curriculum-all-courses/react-state-management-lab/assets/e41f26.png',
    },
  ]
   );

   {/* fixed by openai */}

  const calculateTotalStrength = (team) => {
    let totalStrength = 0;
    team.forEach((fighter) => {
      totalStrength += fighter.strength; 
    });
    return totalStrength;
  };

  
  const calculateTotalAgility = (team) => {
    let totalAgility = 0;
    team.forEach((fighter) => {
      totalAgility+= fighter.agility; 
    });
    return totalAgility;
  };




  const handleAddFighter = (fighter) => {
    if(Money >= fighter.price){
    {/*fixed by openai */}
    const newTeam = [...Team, fighter];
    setTeam(newTeam);

    const newPrice = Money - fighter.price;
    setMoney(newPrice)
    {/*fixed by openai */}
    const updatedFighters = zombieFighters.filter((f) => f.id !== fighter.id);
    setZombieFighters(updatedFighters);
    }else{

      {/* ref openai */}
      setMsg("Not enough money");
    }

  };



 {/*ref https://www.robinwieruch.de/react-remove-item-from-list/ */}
 {/*Fixed by openai */}
  const handleRemoveFighter = (fighter) => {
    const updatedTeam = Team.filter((f) => f.id !== fighter.id);
    setTeam(updatedTeam);

  };

  const totalStrength = calculateTotalStrength(Team);
  const totalAgility = calculateTotalAgility(Team);







  return (
    <>
      <h1>Zombie Fighters</h1>
      <h3>Money: </h3>
      <p>{Money}</p>
      {msg && <p>{msg}</p>}

      

      <h3>Team Agility</h3>
      <p>{totalAgility}</p>

      <h3>Team Strength</h3>
      <p>{totalStrength}</p>

      
      <h3>Team:</h3>
      
      {Team.length ===0 ? (<p>Pick some team members!</p>): 
      (
      <ul>
        {Team.map((fighter, index) => (
          <div key={index}>
            <li>{fighter.name}</li>
            <button className="removeBtn" onClick={() => handleRemoveFighter(fighter)}>
              Remove
            </button>
          </div>
        ))}
      </ul>
      )}
      

      <h2>Fighters</h2>
      <div className="card-container">
        {zombieFighters.map((fighter) => (
          <div className="card" key={fighter.id}>
            <ul>
              <li>
                <img src={fighter.img} alt={fighter.name} className="fighter-image" />
                <h4 className="name">{fighter.name}</h4>
                <p className="price">Price: {fighter.price}</p>
                <p className="strength">Strength: {fighter.strength}</p>
                <p className="agility">Agility: {fighter.agility}</p>
                <button onClick={() => handleAddFighter(fighter)}>Add</button>
              </li>
            </ul>
          </div>
        ))}
      </div>
    </>
  );
};

export default App;
