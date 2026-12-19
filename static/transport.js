export const startupMessage = 'Connecting to Python…';
export const startupError = 'Could not load your farm. Keep python3 run.py running, then reload this page.';

export async function requestGame(path, payload, signal) {
  const response = await fetch(`/api/${path}`, payload === undefined ? { signal } : {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload), signal,
  });
  return [response.status, await response.json()];
}
