
const maxOfTwoNumbers = (x, y) => {
    if (x >= y) {
      return x;
    } else {
      return y;
    }
  }
  
  console.log('Exercise 1 Result:', maxOfTwoNumbers(3, 9));
  
  //Exercise 2 
  function isAdult(age){

    if (age >= 18){
        return (" Adult ");
    }
    else{
        return (" Minor ");
    }
  }
  
  console.log('Exercise 2 Result:', isAdult(21) )

//Exercise 3
function isCharAVowel(y){
    if ( y === "a") {
        
        return (" true ");

    } else if ( y === "o"){
        return (" true ");
    } else if ( y === "e"){
        return (" true ");
    } else if ( y === "i"){
        return (" true ");
    }
    else if ( y === "u"){
        return (" true ");
    }

    else {
       return (" false ");
    }
} 
console.log('Exercise 3 Result:', isCharAVowel("a"));

//Exercise 4
function generateEmail(name , domain){
 
    return (name + "@" + domain )
} 
console.log('Exercise 4 Result:', generateEmail("johnsmith", "example.com"));

//Exercise 5

function greetUser(name , tod) {
    if( tod == "morning" ){
        return( " Good "+ tod + ", " + name )
    } else if(tod == "afternoon"){
        return( " Good "+ tod + ", " + name )
    }else if(tod == "evening"){
        return( " Good "+ tod + ", " + name )
    } else {
        return("value is wrong")
    }

}
console.log('Exercise 5 Result:', greetUser("sam", "morning"));

//Exercise 6 
function maxOfThree(x , y , z){
    return Math.max(x , y , z )
    

} console.log('Exercise 6 Result:', maxOfThree(5 , 6, 7));

//Exercise 7

function calculateTip(bill , tip){

return (bill * (tip/100))
} console.log('Exercise 7 Result:', calculateTip(50, 20));

//Exercise 8 
const scale = String.scale
function convertTemperature(temperature , scale){
    if(scale == "C" ){
        return ((temperature * 9/5) + 32)
    } else if(scale == "F") {
        return ( (temperature - 32) * 5/9)
    }
    else {
        return("error")
    }

}console.log('Exercise 8 Result:', convertTemperature(32, "C"));