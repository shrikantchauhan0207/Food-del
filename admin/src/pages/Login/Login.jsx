import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import './Login.css';
import { assets } from '../../assets/assets';

const ADMIN_ID = 'admin';
const ADMIN_PASSWORD = 'admin123';

const Login = ({ onLogin }) => {
  const [adminId, setAdminId] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleSubmit = (event) => {
    event.preventDefault();
    if (adminId === ADMIN_ID && password === ADMIN_PASSWORD) {
      localStorage.setItem('adminLoggedIn', 'true');
      onLogin();
      navigate('/list');
    } else {
      setError('Invalid admin ID or password');
    }
  };

  return (
    <div className="admin-login-page">
      <div className="admin-login-card">
        <div className="admin-login-brand">
          <img className="admin-login-logo" src={assets.logo} alt="Admin logo" />
          <div>
            <h2>Admin Portal</h2>
            <p>Secure access to manage items, orders, and listings.</p>
          </div>
        </div>

        <form onSubmit={handleSubmit} className="admin-login-form">
          <div className="admin-input-group">
            <label htmlFor="adminId">Admin ID</label>
            <input
              id="adminId"
              type="text"
              value={adminId}
              onChange={(e) => setAdminId(e.target.value)}
              placeholder="admin"
              required
            />
          </div>

          <div className="admin-input-group">
            <label htmlFor="password">Password</label>
            <input
              id="password"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              required
            />
          </div>

          {error && <p className="admin-login-error">{error}</p>}

          <button type="submit" className="admin-login-button">
            Sign In
          </button>
        </form>
      </div>
    </div>
  );
};

export default Login;
