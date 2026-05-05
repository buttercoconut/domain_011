import React, { useEffect, useState } from 'react';
import axios from 'axios';

interface Customer {
  id: number;
  name: string;
  contact_info: string;
}

const CustomerList: React.FC = () => {
  const [customers, setCustomers] = useState<Customer[]>([]);

  useEffect(() => {
    axios.get('/customers/')
      .then(res => setCustomers(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div>
      <h2 className="text-xl font-bold">Customers</h2>
      <ul>
        {customers.map(c => (
          <li key={c.id}>{c.name} - {c.contact_info}</li>
        ))}
      </ul>
    </div>
  );
};

export default CustomerList;
