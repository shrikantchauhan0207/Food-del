import React from 'react'
import './Navbar.css'
import { assets } from './../../assets/assets';

const Navbar = ({ onLogout }) => {
  return (
    <div className='navbar'>
        <img className='logo' src={assets.logo} alt="" />
        <div className='navbar-right'>
          <img src={assets.profile_image} alt="" className="profile" />
          <button className='logout-button' onClick={onLogout}>Logout</button>
        </div>
    </div>
  )
}

export default Navbar