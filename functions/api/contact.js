const MAX_NAME = 80;
const MAX_EMAIL = 254;
const MAX_COMMENT = 5000;

export async function onRequestPost({ request, env }) {
  if (!env.RESEND_API_KEY || !env.CONTACT_TO || !env.CONTACT_FROM) {
    return new Response('Contact service is not configured.', { status: 503 });
  }

  let form;
  try {
    form = await request.formData();
  } catch {
    return new Response('Invalid form submission.', { status: 400 });
  }

  // Quietly accept honeypot submissions without forwarding them.
  if (String(form.get('website') || '').trim()) return new Response(null, { status: 204 });

  const name = String(form.get('name') || '').trim();
  const email = String(form.get('email') || '').trim();
  const comment = String(form.get('comment') || '').trim();
  if (!name || name.length > MAX_NAME || !email || email.length > MAX_EMAIL ||
      !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || !comment || comment.length > MAX_COMMENT) {
    return new Response('Please check the form fields.', { status: 400 });
  }

  const result = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${env.RESEND_API_KEY}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      from: env.CONTACT_FROM,
      to: [env.CONTACT_TO],
      reply_to: email,
      subject: `Website contact from ${name}`,
      text: `Name: ${name}\nEmail: ${email}\n\nMessage:\n${comment}`,
    }),
  });

  if (!result.ok) return new Response('Unable to send message.', { status: 502 });
  return new Response(null, { status: 204 });
}
