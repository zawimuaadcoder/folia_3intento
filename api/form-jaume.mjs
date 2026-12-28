// Respuestas del formulario de /form-jaume/. Se guardan en HubSpot como
// contacto (cargo "Formulario Jaume") asignado al propietario, igual que
// las candidaturas de closer, para que llegue el aviso.
const json = (status, body) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
  });

const clean = (v, max = 500) => String(v ?? '').trim().slice(0, max);

async function hubspot(path, options = {}) {
  const res = await fetch(`https://api.hubapi.com${path}`, {
    ...options,
    headers: {
      Authorization: `Bearer ${process.env.HUBSPOT_SERVICE_KEY}`,
      'Content-Type': 'application/json',
    },
    signal: AbortSignal.timeout(10000),
  });
  const data = await res.json().catch(() => null);
  if (!res.ok) throw new Error(`HubSpot ${res.status}`);
  return data;
}

const JOB = 'Formulario Jaume';

export default {
  async fetch(request) {
    if (request.method !== 'POST') return json(405, { message: 'Método no permitido.' });
    let b;
    try { b = await request.json(); } catch { return json(400, { message: 'Solicitud no válida.' }); }
    if (b.website) return json(400, { message: 'No hemos podido validar la solicitud.' });

    const answers = Array.isArray(b.answers) ? b.answers.slice(0, 40) : [];
    if (answers.length < 5) return json(400, { message: 'Faltan respuestas.' });

    const message = [
      'FORMULARIO JAUME (@ramosjaumeroig)',
      ...answers.map((a, i) => `${i + 1}. ${clean(a?.q, 160)}\n${clean(a?.a, 1200) || '(sin respuesta)'}`),
    ].join('\n\n');
    console.log(message);

    const properties = {
      firstname: 'Jaume',
      jobtitle: JOB,
      message: message.slice(0, 60000),
      hubspot_owner_id: process.env.HUBSPOT_OWNER_ID || '99940934',
    };

    try {
      const found = await hubspot('/crm/v3/objects/contacts/search', {
        method: 'POST',
        body: JSON.stringify({ filterGroups: [{ filters: [{ propertyName: 'jobtitle', operator: 'EQ', value: JOB }] }], limit: 1 }),
      });
      const id = found?.results?.[0]?.id;
      if (id) {
        await hubspot(`/crm/v3/objects/contacts/${id}`, { method: 'PATCH', body: JSON.stringify({ properties }) });
      } else {
        await hubspot('/crm/v3/objects/contacts', { method: 'POST', body: JSON.stringify({ properties }) });
      }
      return json(200, { ok: true });
    } catch (err) {
      console.error('Formulario Jaume:', err);
      return json(500, { message: 'No se ha podido enviar. Prueba otra vez en un momento.' });
    }
  },
};
