import React, { useState } from 'react'
import Navbar from './components/Navbar/Navbar'
import Sidebar from './components/Sidebar/Sidebar'
import { Routes, Route, Navigate } from 'react-router-dom';
import Add from './pages/Add/Add';
import List from './pages/List/List';
import Orders from './pages/Orders/Orders';
import Login from './pages/Login/Login';
import { ToastContainer} from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';

const App = () => {

  const url = 'http://localhost:4000';
  const [isAdmin, setIsAdmin] = useState(
    localStorage.getItem('adminLoggedIn') === 'true'
  );

  const handleLogout = () => {
    localStorage.removeItem('adminLoggedIn');
    setIsAdmin(false);
  };

  return (
    <div>
      <ToastContainer/>
      {isAdmin && <Navbar onLogout={handleLogout} />}
      {isAdmin && <hr/>}
      <div className="app-content">
        {isAdmin && <Sidebar/>}
        <Routes>
          <Route
            path='/login'
            element={
              isAdmin ? <Navigate to='/list' replace /> : <Login onLogin={() => setIsAdmin(true)} />
            }
          />
          <Route
            path='/add'
            element={isAdmin ? <Add url={url} /> : <Navigate to='/login' replace />}
          />
          <Route
            path='/list'
            element={isAdmin ? <List url={url}/> : <Navigate to='/login' replace />}
          />
          <Route
            path='/orders'
            element={isAdmin ? <Orders url={url}/> : <Navigate to='/login' replace />}
          />
          <Route
            path='/'
            element={isAdmin ? <Navigate to='/list' replace /> : <Navigate to='/login' replace />}
          />
          <Route
            path='*'
            element={isAdmin ? <Navigate to='/list' replace /> : <Navigate to='/login' replace />}
          />
        </Routes>
      </div>
    </div>
  )
}

export default App