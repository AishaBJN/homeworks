// src/App.jsx
import React from "react"
import { useState } from "react"
import './App.css'
import { BrowserRouter, Routes, Route } from 'react-router'
import NavBar from './components/NavBar'
import MailboxForm from "./components/MailboxForm"
import MailboxDetails from "./components/MailboxDetails"
import MailboxList from "./components/MailboxList"






const App = () => {


   
  const [mailboxes , setMailboxes] = useState([])
  const addBox = (formData) => {
    const newBox = {
      _id: mailboxes.length + 1,
      boxHolder: formData.boxHolder,
      boxSize: formData.boxSize
    };
    setMailboxes([...mailboxes, newBox]);
  };

  return (
    <BrowserRouter>
   <NavBar />
   
   <Routes>
   
    <Route path="/home" element={<main><h1>Post Office</h1></main>}></Route>
    <Route path="/new-mailbox" element={<MailboxForm addBox={addBox}/>}></Route>
    <Route path="/mailboxes/:mailboxId" element={<MailboxDetails mailboxes={mailboxes} />}></Route>
    <Route path="/mailbox-list" element={<MailboxList mailboxes={mailboxes} />}></Route>
  
   
   </Routes>
  
   </BrowserRouter>




  )
};

export default App;