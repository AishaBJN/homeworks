// src/components/BurgerStack/BurgerStack.jsx

const BurgerStack = (props) => {
    return <ul>
    {props.stack.map((ingredient, index) => (
      <li key={index} style={{ backgroundColor: ingredient.color }} >
        <h4>{ingredient.name}</h4>
        <button onClick={() => props.removeIngredient(ingredient)}>x</button>
      </li>
    ))}
  </ul>

  };
  
  export default BurgerStack;