import './App.css';
import React from 'react';
import recipes from './data/recipes';

//ref(https://www.w3schools.com/react/react_getstarted.asp)
const App = () => {
    return (
      
      <div>
      <h1>Welcome To My Recipes</h1>

        {recipes.map((recipe) => (
          <div className="card" key={recipe.id}>
            <img src={recipe.imageUrl} alt={recipe.name} className="recipe-image" />
            <h2 className='recipeTitle'>{recipe.title}</h2>
            <p className='recipeDescription'>{recipe.description}</p>
            <h3 className='cookTime'>- Cook Time -</h3>
            <p >{recipe.cookTime}</p>

            <h3 className='ingredientsTitle'>- Ingredients -</h3>
            {/*ref (ref(https://stackoverflow.com/questions/39817170/render-array-of-object-into-a-li-in-react-js)      
)*/}  
          <div className='ingredientsContainer'>
            <ul>
              {recipe.ingredients.map((ingredient,index) => (
              <li className='ingredients' key={index}> {ingredient} </li>
            ))}
            </ul>
          </div>


       

          </div>

        ))}
      </div>
    );
  }


export default App;
