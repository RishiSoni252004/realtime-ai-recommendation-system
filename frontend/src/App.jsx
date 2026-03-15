import React from 'react';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import { ShoppingCart } from 'lucide-react';
import { AppProvider, useAppContext } from './context/AppContext';
import Home from './pages/Home';
import ProductDetail from './pages/ProductDetail';

const Navbar = () => {
  const { currentUser, users, setCurrentUser } = useAppContext();
  
  return (
    <nav className="navbar">
      <Link to="/" className="nav-brand">
        <ShoppingCart size={28} color="#a29bfe" />
        ShopSmart
      </Link>
      
      <div className="nav-right">
        <div className="nav-badge">
          ⚡ AI Powered
        </div>
        
        {users.length > 0 && currentUser && (
          <select 
            className="nav-user"
            value={currentUser.user_id}
            onChange={(e) => setCurrentUser(users.find(u => u.user_id === e.target.value))}
            style={{ appearance: 'none', WebkitAppearance: 'none', background: 'rgba(108, 92, 231, 0.1)', cursor: 'pointer', outline: 'none', border: '1px solid rgba(108, 92, 231, 0.25)' }}
          >
            {users.map(u => (
              <option key={u.user_id} value={u.user_id} style={{ background: '#12121a' }}>
                {u.avatar || '👤'} {u.name}
              </option>
            ))}
          </select>
        )}
      </div>
    </nav>
  );
};

const Footer = () => (
  <footer className="site-footer">
    <div className="footer-brand">🛒 ShopSmart</div>
    <p className="footer-text">Real-Time AI-Powered Recommendation System</p>
    <div className="tech-badges">
      <span className="tech-badge">React & Vite</span>
      <span class="tech-badge">FastAPI</span>
      <span class="tech-badge">Apache Kafka</span>
      <span class="tech-badge">Redis</span>
    </div>
    <p className="footer-text" style={{ marginTop: '2rem', opacity: 0.4 }}>
      © 2026 ShopSmart · Premium UI Engineering
    </p>
  </footer>
);

const ToastContainer = () => {
  const { toasts } = useAppContext();
  return (
    <div className="toast-container">
      {toasts.map(t => (
        <div key={t.id} className="toast">
          <span>{t.msg}</span>
        </div>
      ))}
    </div>
  );
};

function App() {
  return (
    <AppProvider>
      <BrowserRouter>
        <div className="app-container">
          <Navbar />
          <main className="main-content">
            <AppContent />
          </main>
          <Footer />
          <ToastContainer />
        </div>
      </BrowserRouter>
    </AppProvider>
  );
}

const AppContent = () => {
  const { loading } = useAppContext();
  
  if (loading) {
    return (
      <div className="loader-container">
        <div className="loader"></div>
        <h2>Initializing Backend Services...</h2>
        <p style={{ color: "var(--text-muted)" }}>Connecting to Kafka, Redis, & MongoDB</p>
      </div>
    );
  }
  
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/product/:id" element={<ProductDetail />} />
    </Routes>
  );
};

export default App;
