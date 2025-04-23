// src/components/IngredientList/IngredientList.jsx

const IngredientList = (props) => {
   

    return (
      <ul>
        {props.ingredients.map((ingredient, index) => (
          <li key={index} style={{ backgroundColor: ingredient.color }} >
            <h4>{ingredient.name}</h4>

            <button  onClick={() => props.addIngredient(ingredient)}>+</button>
          </li>
        ))}
      </ul>
    );
  };
  
  export default IngredientList;
  