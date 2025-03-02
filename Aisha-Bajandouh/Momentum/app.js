
function init(){
    const imgElement = document.querySelector("#mimg")
    const imgLink = document.querySelector("#imglink")
    const time = document.querySelector("#time")
    const temp = document.querySelector("#temp")
    const city = document.querySelector("#city")
    const qoute = document.querySelector("#qoute")
   
    
    
    async function getQuote(){
        const apikeyq = 'FnbVXDiSRS4GGs5x5s+RhA==AQ6B2l1Mpcd086SF' 
        const options = {
            method: 'GET',
            headers: { 'X-Api-Key': apikeyq},
            
        }
       const qoutUrl = "https://api.api-ninjas.com/v1/quotes"
       const response = await fetch(qoutUrl, options)
       const data = await response.json()

       return  qoute.innerHTML = data[0].quote 



    }
    
    getQuote()


   async function getImage(){
    
    const apikey = 'G62TsQLlaKAr2rPCEAftetHMKL08j3ldNSB85nNgbK8' 
    const endpoint = `https://api.unsplash.com/photos/random/?client_id=${apikey}`

     fetch(endpoint)
        .then(function(response){
        return response.json()
        })
        .then(function (jsonData){
            imgElement.src = jsonData.urls.regular;
            imgLink.setAttribute("href", jsonData.links.html)
        })
        .catch(function (error){
            console.log(error);
        })
    }
 
    getImage()
   
    function showTime(){
        let today = new Date()
        let hour = today.getHours()
        let Min = today.getMinutes()
        let Sec = today.getSeconds(); 
        const status = hour >= 12 ? "Pm" : "Am";
        hour = hour % 12 || 12;
        
        time.innerHTML = `${hour}<h1>:</h1>${addZero(Min)}<h1>:</h1>${addZero(Sec)} ${status}`
        setTimeout(showTime, 1000)

    }

    function addZero(n){
        return (parseInt(n, 10) < 10 ? "0" : "") + n; 
    }
      showTime()
      
    

   async function getWeather(){}


   const apikeyw = 'a1b37cea291cf58c11b6c43fdea65335' 
   const endpoint2 = `https://api.openweathermap.org/data/2.5/weather?q=Dhahran&appid=${apikeyw}&units=metric`
    
   fetch(endpoint2)
       .then(function(response){
       return response.json()
       
       })
       .then(function (jsonData){
        temp.innerHTML = jsonData.main.temp + "°C";
        city.innerHTML = jsonData.name ;
       

          
       })
       .catch(function (error){
           console.log(error);
       })
       getWeather() 
   }
   
    




  

document.addEventListener('DOMContentLoaded', init)