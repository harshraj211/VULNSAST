import React, { useState } from 'react';
import { WARNING_BANNER } from '../constants';

export default function Blog() {
  const [output, setOutput] = useState('');
  async function run() {
    // INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: demo frontend calls intentionally vulnerable endpoint.
    const url = 'http://localhost:8000/blog/comments';
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: "user_id=1&post_id=1&body=<img src=x onerror=alert(1)>" || undefined,
      credentials: 'include'
    });
    setOutput(await res.text());
  }
  return (
    <section>
      <strong>{WARNING_BANNER}</strong>
      <h2>Blog</h2>
      <button onClick={run}>Run Blog</button>
      <pre dangerouslySetInnerHTML={{__html: output}} />
    </section>
  );
}
