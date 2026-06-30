import React, { useState } from 'react';
import { WARNING_BANNER } from '../constants';

export default function Search() {
  const [output, setOutput] = useState('');
  async function run() {
    // INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: demo frontend calls intentionally vulnerable endpoint.
    const url = 'http://localhost:8000/search/?q=laptop';
    const res = await fetch(url, {
      method: 'GET',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: "" || undefined,
      credentials: 'include'
    });
    setOutput(await res.text());
  }
  return (
    <section>
      <strong>{WARNING_BANNER}</strong>
      <h2>Search</h2>
      <button onClick={run}>Run Search</button>
      <pre dangerouslySetInnerHTML={{__html: output}} />
    </section>
  );
}
