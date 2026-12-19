export const startupMessage = 'Loading browser Python…';
export const startupError = 'Could not load browser Python. Check your connection and reload Sprout in a current browser.';

let worker;
let nextId = 0;
const pending = new Map();

function getWorker() {
  if (worker) return worker;
  const current = new Worker(new URL('./python-worker.js', import.meta.url));
  function fail(message) {
    current.terminate();
    worker = undefined;
    for (const request of pending.values()) request.reject(new TypeError(message));
  }
  current.addEventListener('message', ({ data }) => {
    if (data.fatal) {
      fail(data.fatal);
      return;
    }
    const request = pending.get(data.id);
    if (!request) return;
    if (data.error) request.reject(new TypeError(data.error));
    else request.resolve(data.result);
  });
  current.addEventListener('error', () => fail('The browser Python worker could not start.'));
  current.addEventListener('messageerror', () => fail('The browser could not read the Python response.'));
  worker = current;
  return worker;
}

export async function requestGame(path, payload, signal) {
  signal?.throwIfAborted();
  const current = getWorker();
  const id = ++nextId;
  const body = payload === undefined ? null : JSON.stringify(payload);
  let abort;
  try {
    return await new Promise((resolve, reject) => {
      abort = () => reject(signal.reason);
      pending.set(id, { resolve, reject });
      signal?.addEventListener('abort', abort, { once: true });
      current.postMessage({ id, path: `/api/${path}`, body });
    });
  } finally {
    pending.delete(id);
    signal?.removeEventListener('abort', abort);
  }
}
