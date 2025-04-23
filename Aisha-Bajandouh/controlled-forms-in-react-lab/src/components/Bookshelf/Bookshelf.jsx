import { useState } from 'react';

const BookShelf = () => {
    const [books, setBooks] = useState([])
    const [newBook, setNewBook] = useState({
    title: '',
    author: '',
})
 function handleInputChange(event){
    const currentData = { ...newBook}
    currentData[event.target.name] = event.target.value
    setNewBook(currentData)
    console.log(newBook)
  } 

  function handleSubmit(event){
    {/*fixed by openai */}
     event.preventDefault()
     ;const currentList = {...newBook}
     setBooks((prevBooks) => [...prevBooks, currentList]) // add to array
  }
  

  return (

 <div className="bookshelfDiv">
  <div className="formDiv" >
    <h3>Add a Book</h3>
    <form onSubmit={handleSubmit}>
 
    <label htmlFor='title'>Title</label>
    <input id="title" name='title' type='text' value={newBook.title} onChange={handleInputChange}></input>

    <label htmlFor='author'>Author</label>
    <input id="author" name='author' type='text' value={newBook.author} onChange={handleInputChange}></input>
    <br />
    <button type='submit'>Submit</button>
    </form>

 
  </div>

  <div className="bookCardsDiv">
    {books.map((book, index) =>
    <dev className="card" key={index}>
      <h3>{book.title}</h3>
      <p> by {book.author}</p>
      </dev>
    )}
    
    </div>
 
 </div>

 )
}



export default BookShelf

