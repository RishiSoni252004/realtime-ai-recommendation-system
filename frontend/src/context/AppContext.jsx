import React, { createContext, useContext, useState, useEffect } from 'react';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const AppContext = createContext();

export const useAppContext = () => useContext(AppContext);

export const AppProvider = ({ children }) => {
  const [users, setUsers] = useState([]);
  const [items, setItems] = useState([]);
  const [currentUser, setCurrentUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [toasts, setToasts] = useState([]);
  
  useEffect(() => {
    const initData = async () => {
      try {
        const [usersRes, itemsRes] = await Promise.all([
          fetch(`${API_URL}/users`),
          fetch(`${API_URL}/items`)
        ]);
        
        const usersData = await usersRes.json();
        const itemsData = await itemsRes.json();
        
        setUsers(usersData.users || []);
        setItems(itemsData.items || []);
        
        if (usersData.users && usersData.users.length > 0) {
          setCurrentUser(usersData.users[0]);
        }
      } catch (err) {
        console.error("Failed to load initial data", err);
      } finally {
        setLoading(false);
      }
    };
    initData();
  }, []);

  const fireEvent = async (itemId, actionType) => {
    if (!currentUser) return;
    try {
      await fetch(`${API_URL}/event`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: currentUser.user_id,
          item_id: itemId,
          action_type: actionType
        })
      });
      // Show toast
      const id = Date.now();
      const icons = { view: '👁️', click: '❤️', purchase: '🛒' };
      const msg = `${icons[actionType] || ''} ${actionType.charAt(0).toUpperCase() + actionType.slice(1)} recorded!`;
      
      setToasts(prev => [...prev, { id, msg }]);
      setTimeout(() => {
        setToasts(prev => prev.filter(t => t.id !== id));
      }, 3000);
      
    } catch (err) {
      console.error("Failed to fire event", err);
    }
  };

  return (
    <AppContext.Provider value={{ 
      users, items, currentUser, setCurrentUser, 
      loading, fireEvent, API_URL, toasts 
    }}>
      {children}
    </AppContext.Provider>
  );
};
