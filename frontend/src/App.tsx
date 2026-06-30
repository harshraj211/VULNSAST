import React from 'react';
import { WARNING_BANNER } from './constants';
import Login from './pages/Login';
import Register from './pages/Register';
import Products from './pages/Products';
import Cart from './pages/Cart';
import Profile from './pages/Profile';
import Admin from './pages/Admin';
import Contact from './pages/Contact';
import Upload from './pages/Upload';
import Search from './pages/Search';
import Blog from './pages/Blog';

export default function App() {
  return (
    <main>
      <div className="warning">{WARNING_BANNER}</div>
      <h1>VulnShop</h1>
      <Login />
      <Register />
      <Products />
      <Cart />
      <Profile />
      <Admin />
      <Contact />
      <Upload />
      <Search />
      <Blog />
    </main>
  );
}
