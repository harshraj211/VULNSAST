import React, { useState } from 'react';
import { WARNING_BANNER } from '../constants';

export default function Cart() {
  const [output, setOutput] = useState('');
  async function run() {
    // INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: demo frontend calls intentionally vulnerable endpoint.
    const url = 'http://localhost:8000/cart/add';
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: "user_id=1&product_id=1&quantity=1" || undefined,
      credentials: 'include'
    });
    setOutput(await res.text());
  }
  return (
    <section>
      <strong>{WARNING_BANNER}</strong>
      <h2>Cart</h2>
      <button onClick={run}>Run Cart</button>
      <pre dangerouslySetInnerHTML={{__html: output}} />
    </section>
  );
}
