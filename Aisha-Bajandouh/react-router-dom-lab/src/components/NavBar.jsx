import React from 'react'
import { Link } from 'react-router'

function NavBar() {
  return (
    <nav className='navbar'>
    <Link to='/home'>Home </Link>
    <Link to='/new-mailbox'> New Mailbox </Link>
    <Link to='/mailbox-list'>Mailbox List</Link>

</nav>
  )
}

export default NavBar