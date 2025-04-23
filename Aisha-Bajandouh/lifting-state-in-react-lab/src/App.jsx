// src/App.jsx

import './App.css';
import IngredientList from './components/IngredientList/IngredientList';
import BurgerStack from './components/BurgerStack/BurgerStack';
import { useState } from 'react';



const App = () => {
  const availableIngredients = [
    { name: 'Kaiser Bun', color: 'saddlebrown' },
    { name: 'Sesame Bun', color: 'sandybrown' },
    { name: 'Gluten Free Bun', color: 'peru' },
    { name: 'Lettuce Wrap', color: 'olivedrab' },
    { name: 'Beef Patty', color: '#3F250B' },
    { name: 'Soy Patty', color: '#3F250B' },
    { name: 'Black Bean Patty', color: '#3F250B' },
    { name: 'Chicken Patty', color: 'burlywood' },
    { name: 'Lettuce', color: 'lawngreen' },
    { name: 'Tomato', color: 'tomato' },
    { name: 'Bacon', color: 'maroon' },
    { name: 'Onion', color: 'lightyellow' },
    { name: 'Cheddar Cheese', color: '#FDE18B' },
    { name: 'Swiss Cheese', color: '#F1E1A8' },
  ];

  const [stack, setStack] = useState([])
  
  
 function addIngredient (ingredient){
  if(availableIngredients.length === 0){

  }
  setStack((prevStack) => [ingredient,...prevStack]);
 }

   
 function removeIngredient (ingredient){
  const updateIngredient = stack.filter((i) => i !== ingredient);
  setStack(updateIngredient);
 }
 

  return (
    <main >
      
      <h1>Burger Stacker</h1>
      <section>

        {availableIngredients.length === 0 ? (
         <p>No Ingredients</p>
         ):(
          <IngredientList ingredients={availableIngredients} addIngredient={addIngredient} />
         )}

         <div>

        <BurgerStack stack={stack} removeIngredient={removeIngredient}/>
        </div>

      </section>

    </main>
    
  );
};

export default App;