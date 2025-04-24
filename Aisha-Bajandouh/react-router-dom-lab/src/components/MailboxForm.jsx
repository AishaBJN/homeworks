import React, { useState } from 'react'

import { useNavigate } from 'react-router'

function MailboxForm({ addBox }) {
  const [data , setData] = useState({
    boxHolder: '',
    boxSize: ''
  })

  {/*open ai */}
  const navigate = useNavigate();

  function handleInputChange(event){
   setData({...data, [event.target.name]: event.target.value})
  }
  
  
  {/*fixed byopen ai */}
  function handleSubmit(event){
     event.preventDefault()
     addBox(data)
     navigate('/mailbox-list')
    }


  return (

    <>
    <h1>New Mailbox</h1>
       
       <form onSubmit={handleSubmit} >
        <div>
            <div className='container-newmailbox'>
          <label htmlFor="boxholder">Enter a Boxholder:</label>
          <input type="text" id="boxHolder" name="boxHolder"  value={data.boxHolder} onChange={handleInputChange}/>


          <label htmlFor="size">Select a Box Size:</label>
          <select id='size' name='boxSize'  value={data.boxSize} onChange={handleInputChange}>
           
           <option value="">--Select a size--</option>
            <option value="Small">Small</option>
            <option value="Medium">Medium</option>
            <option value="Large">Large</option>
          </select>       
            
        </div>


          <button type="submit" className='btn'>Submit</button>


        </div>
        </form>



    
    
    
    </>
  )
}

export default MailboxForm