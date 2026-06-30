import React, { useState } from 'react';
import { WARNING_BANNER } from '../constants';

export default function Contact() {
  const [output, setOutput] = useState('');
  async function run() {
    // INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: demo frontend calls intentionally vulnerable endpoint.
    const url = 'http://localhost:8000/contact/';
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: "email=test@example.local&message=<script>alert(1)</script>" || undefined,
      credentials: 'include'
    });
    setOutput(await res.text());
  }
  return (
    <section>
      <strong>{WARNING_BANNER}</strong>
      <h2>Contact</h2>
      <button onClick={run}>Run Contact</button>
      <pre dangerouslySetInnerHTML={{__html: output}} />
    </section>
  );
}
