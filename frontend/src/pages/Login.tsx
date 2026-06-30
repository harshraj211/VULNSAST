import React, { useState } from 'react';
import { WARNING_BANNER } from '../constants';

export default function Login() {
  const [output, setOutput] = useState('');
  async function run() {
    // INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: demo frontend calls intentionally vulnerable endpoint.
    const url = 'http://localhost:8000/auth/login';
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: "username=admin&password=admin123" || undefined,
      credentials: 'include'
    });
    setOutput(await res.text());
  }
  return (
    <section>
      <strong>{WARNING_BANNER}</strong>
      <h2>Login</h2>
      <button onClick={run}>Run Login</button>
      <pre dangerouslySetInnerHTML={{__html: output}} />
    </section>
  );
}
