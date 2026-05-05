import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import CustomerList from './components/CustomerList';
import ConsultantList from './components/ConsultantList';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/customers" element={<CustomerList />} />
        <Route path="/consultants" element={<ConsultantList />} />
      </Routes>
    </Router>
  );
}

export default App;
