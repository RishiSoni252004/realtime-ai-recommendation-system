import React, { useState, useEffect } from 'react';
import { useAppContext } from '../context/AppContext';
import ProductCard from '../components/ProductCard';

const Home = () => {
  const { items, currentUser, API_URL } = useAppContext();
  const [recs, setRecs] = useState([]);
  const [activeTab, setActiveTab] = useState('All');
  
  // Extract unique categories
  const categories = ['All', ...new Set(items.map(i => i.category))].sort();
  
  // Filter items based on active tab
  const displayItems = activeTab === 'All' 
    ? items 
    : items.filter(i => i.category === activeTab);

  // Fetch recommendations when user changes
  useEffect(() => {
    if (!currentUser) return;
    
    const fetchRecs = async () => {
      try {
        const res = await fetch(`${API_URL}/recommendations/${currentUser.user_id}`);
        const data = await res.json();
        const recommendedItems = data.recommendations || [];
        // Map from API's short objects to full item data
        const fullRecs = recommendedItems
          .map(r => items.find(i => i.item_id === r.item_id))
          .filter(Boolean); // remove undefined
          
        setRecs(fullRecs);
      } catch (err) {
        console.error("Failed to fetch recs", err);
      }
    };
    
    fetchRecs();
    // Refresh recommendations every 5 seconds to show real-time changes
    const interval = setInterval(fetchRecs, 5000);
    return () => clearInterval(interval);
  }, [currentUser, items, API_URL]);

  return (
    <div className="page-home">
      <div className="hero">
        <span className="hero-tag">✨ Personalized for you</span>
        <h1>Welcome back, <span>{currentUser?.name.split(' ')[0]}</span>!</h1>
        <p>Our AI analyzes your behavior in real-time to recommend exactly what you're looking for. Browse items below to see suggestions change instantly.</p>
      </div>
      
      {recs.length > 0 && (
        <section className="section">
          <div className="sec-header">
            <div className="sec-icon">⚡</div>
            <div>
              <h2 className="sec-title">Recommended For You</h2>
              <p className="sec-subtitle">Curated by our Real-Time AI engine</p>
            </div>
          </div>
          <div className="product-grid">
            {recs.slice(0, 5).map(item => (
              <ProductCard key={`rec-${item.item_id}`} product={item} />
            ))}
          </div>
        </section>
      )}

      <section className="section">
        <div className="sec-header">
          <div className="sec-icon">📁</div>
          <div>
            <h2 className="sec-title">Shop our Catalog</h2>
            <p className="sec-subtitle">Hundreds of items to explore</p>
          </div>
        </div>
        
        <div className="cat-tabs">
          {categories.map(cat => (
            <button 
              key={cat}
              className={`cat-tab ${activeTab === cat ? 'active' : ''}`}
              onClick={() => setActiveTab(cat)}
            >
              {cat}
            </button>
          ))}
        </div>
        
        <div className="product-grid">
          {displayItems.slice(0, 15).map(item => (
            <ProductCard key={`cat-${item.item_id}`} product={item} />
          ))}
        </div>
      </section>
    </div>
  );
};

export default Home;
