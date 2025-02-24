let numberone = prompt(" enter the first number ");
let numbertow = prompt(" enter the second  number ");
const x = Number(numberone) 
const y = Number(numbertow)
const operator = prompt(" choose ( + , - , * , / ) ")

function calculate(x , y){
    
        if  (isNaN(x) || isNaN(y)){
          
            alert("Invalid input. Please enter valid numbers.");
            
           return;
         }
           
    if (operator == "+"){

        return( x + y );
    }
    else if (operator == "-"){
        return( x - y);

    }
    else if (operator == "*"){
        return( x * y );
    }
    else if (operator == "/" && x !== 0){
        return( x / y );


    }else if (operator == "/" && x === 0){
        return(" cannot divide by zero ");
    }else
            {
        return (" wrong input ")
    }


 } alert(" the result is " + calculate(x , y));