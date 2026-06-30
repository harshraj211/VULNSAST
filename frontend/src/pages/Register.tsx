import React, { useState } from 'react';
import { WARNING_BANNER } from '../constants';

export default function Register() {
  const [output, setOutput] = useState('');
  async function run() {
    // INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: demo frontend calls intentionally vulnerable endpoint.
    const url = 'http://localhost:8000/auth/register';
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: "username=bob&email=bob@example.local&password=password" || undefined,
      credentials: 'include'
    });
    setOutput(await res.text());
  }
  return (
    <section>
      <strong>{WARNING_BANNER}</strong>
      <h2>Register</h2>
      <button onClick={run}>Run Register</button>
      <pre dangerouslySetInnerHTML={{__html: output}} />
    </section>
  );
}
