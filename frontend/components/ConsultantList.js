import React, { useEffect, useState } from 'react';
import axios from 'axios';

function ConsultantList() {
  const [consultants, setConsultants] = useState([]);

  useEffect(() => {
    axios.get('/consultants/')
      .then(res => setConsultants(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div>
      <h2>Consultants</h2>
      <ul>
        {consultants.map(c => (
          <li key={c.id}>{c.name} - {c.expertise}</li>
        ))}
      </ul>
    </div>
  );
}

export default ConsultantList;
