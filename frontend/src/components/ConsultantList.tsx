import React, { useEffect, useState } from 'react';
import axios from 'axios';

interface Consultant {
  id: number;
  name: string;
  contact_info: string;
}

const ConsultantList: React.FC = () => {
  const [consultants, setConsultants] = useState<Consultant[]>([]);

  useEffect(() => {
    axios.get('/consultants/')
      .then(res => setConsultants(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div>
      <h2 className="text-xl font-bold">Consultants</h2>
      <ul>
        {consultants.map(c => (
          <li key={c.id}>{c.name} - {c.contact_info}</li>
        ))}
      </ul>
    </div>
  );
};

export default ConsultantList;
