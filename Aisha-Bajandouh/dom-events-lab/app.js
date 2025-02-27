function init(){
const display = document.querySelector(".display");
const buttons = document.querySelectorAll(".button");

let num1 = "";
let num2 = "";
let operator = "";

buttons.forEach(button => {
  button.addEventListener('click', (event) => {
  const value = event.target.textContent;

    if (!isNaN(value)) {
     num1 = num1 + value
      
     if (num2 !== '' && operator !== '') {
      display.textContent = num2 + operator + num1   
    } else{

        display.textContent = num1;
    }}
    
    if (['+', '-', '*', '/'].includes(value)) {
        operator = value 
        num2 = num1
        num1 = ""
        display.textContent = num2 + operator;

       }

       
        if (value === '=') {
            
            if (num2 !== '' && num1 !== '') {
              const result = calculate(num2, operator, num1);
              display.textContent = num2 + operator + num1 + " = " + result; 
              num1 = result;
              num2 = '';
              operator = '';
            }
    }

    if (value === "C") {
      num1 = "";
      num2 = "";
      operator = "";
      display.textContent = "";
    }
  });
});

function calculate(x ,operator, y) {
    x = Number(x);
    y = Number(y);

  switch (operator) {
    case '+':
      return x + y;
    case '-':
      return x - y;
    case '*':
      return x * y;
    case '/':
      if (y === 0) {
        return 'Error: Division by zero';
      }
      return x / y;
    default:
      return '';
  }
}} 
document.addEventListener('DOMContentLoaded', init)
